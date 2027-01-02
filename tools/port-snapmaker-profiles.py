"""Convert the installed Snapmaker Orca U1 process and filament presets for OrcaSlicer.

Writes standalone OrcaSlicer user presets named "SM ...". The printer preset is not
converted. OrcaSlicer has its own for the U1, and it rejects Snapmaker Orca's start G-code.
"""

import argparse
import json
from pathlib import Path
import subprocess

SOURCE = "io.github.Snapmaker.Snapmaker_Orca"
TARGET = "com.orcaslicer.OrcaSlicer"
VARIANTS = ["Direct Drive Standard", "Direct Drive High Flow"]
HEADS = 4

# OrcaSlicer 2.5.5 rejects, ignores or has no equivalent for these.
BOOKKEEPING = {"setting_id", "instantiation", "renamed_from", "description", "type", "filament_id",
               "include", "version", "url", "is_custom_defined"}
DROP_PROCESS = {"adaptive_layer_height", "internal_bridge_support_thickness", "overhang_totally_speed",
                "process_flow_support", "smooth_coefficient", "wall_infill_order"}
DROP_FILAMENT = {"bed_type", "chamber_temperatures", "filament_flow_support", "filament_is_high_temperature",
                 "filament_load_time", "filament_unload_time", "filament_scarf_gap", "filament_scarf_height",
                 "filament_scarf_length", "filament_scarf_seam_type", "graphic_effect_plate_temp",
                 "graphic_effect_plate_temp_initial_layer", "filament_velocity_adaptation_factor", "impact_strength_z",
                 "no_slow_down_for_cooling_on_outwalls", "circle_compensation_speed", "diameter_limit",
                 "counter_coef_1", "counter_coef_2", "counter_coef_3", "counter_limit_min", "counter_limit_max",
                 "hole_coef_1", "hole_coef_2", "hole_coef_3", "hole_limit_min", "hole_limit_max",
                 "filament_long_retractions_when_ec", "filament_retraction_distances_when_ec"}
# Snapmaker Orca's built-in values where OrcaSlicer's built-in value differs.
BUILT_IN = {"internal_solid_infill_pattern": "monotonicline", "max_bridge_length": "0",
            "independent_support_layer_height": "0"}
WALL_ORDER = {"inner wall/outer wall/infill": ("inner wall/outer wall", "0"),
              "outer wall/inner wall/infill": ("outer wall/inner wall", "0"),
              "infill/inner wall/outer wall": ("inner wall/outer wall", "1"),
              "infill/outer wall/inner wall": ("outer wall/inner wall", "1"),
              "inner-outer-inner wall/infill": ("inner-outer-inner wall", "0")}
# Process settings OrcaSlicer stores once per toolhead and nozzle type.
PER_NOZZLE = set("""
    initial_layer_speed initial_layer_infill_speed outer_wall_speed inner_wall_speed small_perimeter_speed
    small_perimeter_threshold sparse_infill_speed internal_solid_infill_speed top_surface_speed
    enable_overhang_speed overhang_1_4_speed overhang_2_4_speed overhang_3_4_speed overhang_4_4_speed
    slowdown_for_curled_perimeters bridge_speed internal_bridge_speed gap_infill_speed support_speed
    support_interface_speed travel_speed travel_speed_z default_acceleration initial_layer_acceleration
    outer_wall_acceleration inner_wall_acceleration top_surface_acceleration travel_acceleration
    bridge_acceleration sparse_infill_acceleration internal_solid_infill_acceleration default_jerk
    outer_wall_jerk inner_wall_jerk infill_jerk top_surface_jerk initial_layer_jerk travel_jerk
    default_junction_deviation top_solid_infill_flow_ratio initial_layer_travel_speed""".split())

# The same for filament settings, stored once per nozzle type.
PER_NOZZLE_FILAMENT = set("""
    filament_flow_ratio filament_max_volumetric_speed filament_retraction_length filament_z_hop
    filament_z_hop_types filament_retract_lift_above filament_retract_lift_below filament_retract_lift_enforce
    filament_retract_restart_extra filament_retract_length_toolchange filament_retract_restart_extra_toolchange
    filament_retraction_speed filament_deretraction_speed filament_retraction_minimum_travel
    filament_retract_when_changing_layer filament_wipe filament_wipe_distance filament_retract_before_wipe
    nozzle_temperature_initial_layer nozzle_temperature nozzle_temperature_range_low nozzle_temperature_range_high
    enable_pressure_advance pressure_advance adaptive_pressure_advance adaptive_pressure_advance_model
    adaptive_pressure_advance_overhangs adaptive_pressure_advance_bridges fan_min_speed fan_max_speed
    additional_cooling_fan_speed filament_minimal_purge_on_wipe_tower filament_multitool_ramming
    filament_multitool_ramming_volume filament_multitool_ramming_flow volumetric_speed_coefficients
    activate_air_filtration during_print_exhaust_fan_speed complete_print_exhaust_fan_speed
    filament_ramming_volumetric_speed filament_pre_cooling_temperature filament_ramming_travel_time
    filament_ramming_volumetric_speed_nc filament_pre_cooling_temperature_nc filament_ramming_travel_time_nc
    filament_retract_length_nc filament_preheat_temperature_delta filament_retract_after_wipe
    filament_long_retractions_when_cut filament_retraction_distances_when_cut long_retractions_when_ec
    retraction_distances_when_ec filament_flush_volumetric_speed filament_flush_temp
    filament_cooling_before_tower filament_adaptive_volumetric_speed filament_ironing_flow
    filament_ironing_spacing filament_ironing_inset filament_ironing_speed activate_air_filtration_during_print
    activate_air_filtration_on_completion""".split())


class Presets:
    """Preset files of one kind. A vendor's base presets hide library presets of the same name."""

    def __init__(self, profiles, kind):
        self.own = self.load(profiles / "Snapmaker" / kind)
        self.library = self.load(profiles / "OrcaFilamentLibrary" / kind)

    @staticmethod
    def load(folder):
        found = {}
        for path in sorted(folder.rglob("*.json")):
            data = json.loads(path.read_text(encoding="utf-8-sig"))
            found[data.get("name", path.stem)] = data
        return found

    def resolve(self, name, library=False):
        library = library or name not in self.own
        data = dict((self.library if library else self.own)[name])
        merged = {}
        for parent in [data.pop("inherits", None), *data.pop("include", [])]:
            if parent:
                merged |= self.resolve(parent, library)
        return merged | data

    def for_printer(self, printer):
        for name, data in sorted(self.own.items()):
            if data.get("instantiation") == "true":
                full = self.resolve(name)
                if printer in full.get("compatible_printers", []):
                    yield name, full


def pair(key, value):
    """Return [standard, high flow], repeating a value given once."""
    values = value if isinstance(value, list) else [value]
    if len(values) not in (1, 2):
        raise SystemExit(f"{key} has {len(values)} values. Expected one, or standard and high flow")
    return values if len(values) == 2 else values * 2


def convert(kind, name, data, printer, version):
    title = "SM " + name.split(" @")[0].removeprefix("Snapmaker ")
    drop = BOOKKEEPING | (DROP_PROCESS if kind == "process" else DROP_FILAMENT)
    out = {k: v for k, v in data.items() if k not in drop}
    per_nozzle = PER_NOZZLE if kind == "process" else PER_NOZZLE_FILAMENT
    for key, value in out.items():
        if isinstance(value, list) and len(value) > 1 and key not in per_nozzle and "compatible" not in key:
            raise SystemExit(f"{name}: {key} has several values but is not listed per nozzle")
    if kind == "process":
        order = data.get("wall_infill_order")
        if order:
            if order not in WALL_ORDER:
                raise SystemExit(f"{name}: unknown wall order {order!r}")
            out["wall_sequence"], out["is_infill_first"] = WALL_ORDER[order]
        out = BUILT_IN | out
        for key in PER_NOZZLE & out.keys():
            out[key] = pair(key, out[key]) * HEADS
        out["print_extruder_id"] = [str(i) for i in range(1, HEADS + 1) for _ in VARIANTS]
        out["print_extruder_variant"] = VARIANTS * HEADS
        out["print_settings_id"] = title
    else:
        for key in PER_NOZZLE_FILAMENT & out.keys():
            out[key] = pair(key, out[key])
        out["filament_extruder_variant"] = VARIANTS
        out["filament_settings_id"] = [title]
    return title, out | {"name": title, "version": version, "from": "User", "inherits": "",
                         "compatible_printers": [printer]}


def installed(app):
    path = subprocess.check_output(["flatpak", "info", "--show-location", app], text=True).strip()
    return Path(path)


def running(app):
    listing = subprocess.check_output(["flatpak", "ps", "--columns=application"], text=True)
    return app in listing.split()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--printer", default="Snapmaker U1 (0.4 nozzle)")
    parser.add_argument("--materials", default="PLA,PETG", help="Filament types to convert. Default PLA,PETG")
    parser.add_argument("--output", type=Path,
                        default=Path(__file__).resolve().parents[1] / "workspace/scratch/orcaslicer-presets")
    parser.add_argument("--install", action="store_true", help="Also copy into OrcaSlicer's user presets")
    parser.add_argument("--replace", action="store_true", help="With --install, replace earlier SM presets")
    args = parser.parse_args()

    profiles = installed(SOURCE) / "files/share/Snapmaker_Orca/profiles"
    version = json.loads((profiles / "Snapmaker.json").read_text(encoding="utf-8-sig"))["version"]
    materials = set(args.materials.split(","))
    made = {}
    for kind in ("process", "filament"):
        for name, data in Presets(profiles, kind).for_printer(args.printer):
            if kind == "filament" and not materials & set(data.get("filament_type", [])):
                continue
            title, preset = convert(kind, name, data, args.printer, version)
            path = Path(kind) / (title + ".json")
            if path in made:
                raise SystemExit(f"Two presets would be named {title}")
            made[path] = json.dumps(preset, indent=4, ensure_ascii=False) + "\n"
    if not made:
        raise SystemExit(f"No presets found for {args.printer}")

    targets = [args.output]
    if args.install:
        if running(TARGET):
            raise SystemExit("Close OrcaSlicer first. It rewrites its presets while open")
        user = Path.home() / f".var/app/{TARGET}/config/OrcaSlicer/user/default"
        if not user.is_dir():
            raise SystemExit(f"No OrcaSlicer user presets at {user}. Start OrcaSlicer once first")
        present = [str(p) for p in made if (user / p).exists()]
        if present and not args.replace:
            raise SystemExit("Already installed. Add --replace to overwrite, losing edits to: " + ", ".join(present))
        targets.append(user)
    for target in targets:
        for path, text in made.items():
            (target / path).parent.mkdir(parents=True, exist_ok=True)
            (target / path).write_text(text, encoding="utf-8")
        print(f"{len(made)} presets in {target}")
    for path in made:
        print(" ", path)


if __name__ == "__main__":
    main()
