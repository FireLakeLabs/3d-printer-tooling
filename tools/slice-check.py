"""Offline estimate of one plate using the installed Snapmaker Orca Flatpak presets."""

import argparse
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
import zipfile

import meshes

APP = "io.github.Snapmaker.Snapmaker_Orca"


def resolve(folder, name, chain=()):
    if name in chain or Path(name).name != name:
        raise ValueError(f"Invalid preset ancestry: {chain} -> {name}")
    data = json.loads((folder / (name + ".json")).read_text(encoding="utf-8-sig"))
    parent = data.pop("inherits", None)
    return (resolve(folder, parent, chain + (name,)) if parent else {}) | data

BEDS = ["Cool Plate", "Engineering Plate", "High Temp Plate", "Textured PEI Plate"]
# Settings that decide whether the preview can be trusted, in the slicer's own names.
REPORT = ["layer_height", "initial_layer_print_height", "wall_generator", "detect_thin_wall", "wall_loops",
          "sparse_infill_density", "enable_support", "support_type", "support_threshold_angle", "brim_type",
          "elefant_foot_compensation", "xy_hole_compensation", "xy_contour_compensation",
          "counterbore_hole_bridging", "ironing_type"]


def read_gcode(path):
    """Return the settings block, the tallest printed layer, feature names and bed commands."""
    settings, features, beds, tallest, inside = {}, set(), set(), None, False
    with path.open(errors="replace") as gcode:
        for line in gcode:
            if "CONFIG_BLOCK_START" in line:
                inside = True
            elif inside and " = " in line:
                key, value = line[2:].rstrip("\n").split(" = ", 1)
                settings[key] = value
            elif line.startswith("; max_z_height:"):
                tallest = float(line.split(":")[1])
            elif line.startswith(";TYPE:"):
                features.add(line[6:].strip())
            elif line.startswith(("; total filament used [g]", "; estimated printing time")):
                print(line.rstrip())
            elif line.startswith(("M140 ", "M190 ")):
                beds.add(line.partition(";")[0].strip())
    return settings, tallest, features, beds


def object_settings(root):
    """Settings a project applies to single objects or parts."""
    known = {"name", "extruder", "matrix", "source_file", "source_object_id", "source_volume_id",
             "source_offset_x", "source_offset_y", "source_offset_z", "module", "from_cut"}
    return sorted({f"{m.get('key')}={m.get('value')}" for item in root.findall("object")
                   for m in item.iter("metadata") if m.get("key") and m.get("key") not in known
                   and not m.get("key").startswith("source_")})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    parser.add_argument("--printer", default="Snapmaker U1 (0.4 nozzle)")
    parser.add_argument("--plate", type=int, default=1, help="Plate of a slicer project to check. Default 1")
    parser.add_argument("--bed", choices=BEDS, help="Build surface. Default from the printer preset")
    parser.add_argument("--allow-newer-file", action="store_true",
                        help="Try newer slicer projects for estimates. Check for dropped settings.")
    args = parser.parse_args()
    ext = args.model.suffix.lower()
    if ext not in {".stl", ".3mf"} or args.model.name.lower().endswith(".gcode.3mf"):
        parser.error("Expected an unsliced STL or 3MF")
    project, plates, overrides = False, 1, []
    if ext == ".3mf":
        with zipfile.ZipFile(args.model) as archive:
            if any(name.lower().endswith(".gcode") for name in archive.namelist()):
                parser.error("This archive contains sliced G-code")
            project = "Metadata/model_settings.config" in archive.namelist()
            if project:
                settings = ET.fromstring(archive.read("Metadata/model_settings.config"))
                plates = len(settings.findall("plate")) or 1
                overrides = object_settings(settings)
    if not 1 <= args.plate <= plates:
        parser.error(f"Plate {args.plate} does not exist. The file has {plates}")
    app = subprocess.check_output(["flatpak", "info", "--show-location", APP], text=True).strip()
    root = Path(app) / "files/share/Snapmaker_Orca/profiles/Snapmaker"
    machine = resolve(root / "machine", args.printer)
    process = resolve(root / "process", machine["default_print_profile"])
    materials = machine["default_filament_profile"]
    filaments = [resolve(root / "filament", materials[min(i, len(materials)-1)])
                 for i in range(len(machine["nozzle_diameter"]))]
    bed = args.bed or machine.get("default_bed_type")
    scratch = Path(__file__).resolve().parents[1] / "workspace/scratch"
    scratch.mkdir(parents=True, exist_ok=True)
    job = Path(tempfile.mkdtemp(prefix="slice-", dir=scratch))
    print("Diagnostics:", job, flush=True)
    source = "model" + ext
    shutil.copyfile(args.model, job / source)
    presets = []
    for i, data in enumerate([machine, process, *filaments]):
        filename = f"preset-{i}.json"
        (job / filename).write_text(json.dumps(data))
        presets.append(filename)
        print(filename, data["name"], flush=True)
    command = ["flatpak", "run", "--unshare=network", "--filesystem=" + str(job),
               "--command=snapmaker-orca", APP, "--datadir", str(job / "data"),
               "--load-settings", ";".join(presets[:2]), "--load-filaments", ";".join(presets[2:]),
               "--outputdir", str(job), "--orient", "0", "--arrange", "0" if project else "1",
               "--slice", str(args.plate), source]
    if bed:
        command[-1:-1] = ["--curr-bed-type", bed]
    if args.allow_newer_file:
        print("Review: newer project settings may be unsupported. Estimate only.", flush=True)
        command[-1:-1] = ["--allow-newer-file"]
    with (job / "slicer.log").open("w") as log:
        result = subprocess.run(command, cwd=job, stdout=log, stderr=subprocess.STDOUT, timeout=300)
    if not (job / "result.json").is_file():
        raise SystemExit(f"No report (exit {result.returncode}). Check slicer.log")
    report = json.loads((job / "result.json").read_text(encoding="utf-8-sig"))
    print(json.dumps(report, indent=2))
    if result.returncode or report.get("return_code") != 0 or not report.get("sliced_plates"):
        raise SystemExit("Slice failed. Check slicer.log")
    used, tallest, features, commands = read_gcode(job / f"plate_{args.plate}.gcode")
    print("Settings used")
    for key in ["printer_settings_id", "print_settings_id", "filament_settings_id", "curr_bed_type", *REPORT]:
        print(f"  {key}: {used.get(key, 'not reported')}")
    print("  bed commands:", ", ".join(sorted(commands)) or "none found")
    print("  features:", ", ".join(sorted(features)) or "none found")
    if not bed or used.get("curr_bed_type") != bed:
        print(f"Review: sliced for bed {used.get('curr_bed_type', 'unknown')}, expected {bed or 'unknown'}")
    if overrides:
        print("Review: the file sets these on single objects or parts:", ", ".join(overrides[:12]))
    on_plate = meshes.plates(args.model).get(args.plate)
    heights = [o.bounds()[2] for o in meshes.read(args.model) if not on_plate or o.id in on_plate]
    drawn = max(high - low for low, high in heights)
    if tallest is None:
        print("Review: printed height not reported")
    else:
        print(f"Height: drawn {drawn:.2f} mm, sliced {tallest:.2f} mm, difference {tallest - drawn:+.2f} mm")
        if abs(tallest - drawn) > float(used.get("layer_height", 0.2)) / 2 + 0.01:
            print("Review: sliced height is more than half a layer from the drawn height")
    for line in (job / "slicer.log").read_text(errors="replace").splitlines():
        if "[error]" in line or "[warning]" in line:
            print("Review:", line[:250])
    missed = [str(n) for n in range(1, plates + 1) if n != args.plate]
    print(f"Plates: checked {args.plate} of {plates}." + (f" NOT CHECKED: {', '.join(missed)}" if missed else ""))
    print("This shows the file slices. Inspect undersides, bridges, thin features and holes in the preview.")


if __name__ == "__main__":
    main()
