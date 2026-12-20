"""Offline single-plate estimate using the installed Snapmaker Orca Flatpak presets."""

import argparse
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import xml.etree.ElementTree as ET
import zipfile

APP = "io.github.Snapmaker.Snapmaker_Orca"


def resolve(folder, name, chain=()):
    if name in chain or Path(name).name != name:
        raise ValueError(f"Invalid preset ancestry: {chain} -> {name}")
    data = json.loads((folder / (name + ".json")).read_text(encoding="utf-8-sig"))
    parent = data.pop("inherits", None)
    return (resolve(folder, parent, chain + (name,)) if parent else {}) | data


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path)
    parser.add_argument("--printer", default="Snapmaker U1 (0.4 nozzle)")
    parser.add_argument("--allow-newer-file", action="store_true",
                        help="Try newer slicer projects for estimates. Check for dropped settings.")
    args = parser.parse_args()
    ext = args.model.suffix.lower()
    if ext not in {".stl", ".3mf"} or args.model.name.lower().endswith(".gcode.3mf"):
        parser.error("Expected an unsliced STL or 3MF")
    project = False
    if ext == ".3mf":
        with zipfile.ZipFile(args.model) as archive:
            if any(name.lower().endswith(".gcode") for name in archive.namelist()):
                parser.error("This archive contains sliced G-code")
            project = "Metadata/model_settings.config" in archive.namelist()
            if project:
                settings = ET.fromstring(archive.read("Metadata/model_settings.config"))
                plates = len(settings.findall("plate"))
                if plates > 1:
                    print(f"Review: checking plate 1 only of {plates}", flush=True)
    app = subprocess.check_output(["flatpak", "info", "--show-location", APP], text=True).strip()
    root = Path(app) / "files/share/Snapmaker_Orca/profiles/Snapmaker"
    machine = resolve(root / "machine", args.printer)
    process = resolve(root / "process", machine["default_print_profile"])
    materials = machine["default_filament_profile"]
    filaments = [resolve(root / "filament", materials[min(i, len(materials)-1)])
                 for i in range(len(machine["nozzle_diameter"]))]
    scratch = Path(__file__).resolve().parents[4] / "workspace/scratch"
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
               "--slice", "1", source]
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
    beds = {}
    temperatures = set()
    with (job / "plate_1.gcode").open(errors="replace") as gcode:
        for line in gcode:
            if line.startswith(("; total filament used [g]", "; estimated printing time", "; printer_settings_id",
                                "; print_settings_id", "; filament_settings_id")):
                print(line.rstrip())
            if line.startswith(("; curr_bed_type =", "; default_bed_type =")):
                key, value = line[2:].strip().split("=", 1)
                beds[key.strip()] = value.strip()
            if line.startswith(("M140 ", "M190 ")):
                temperatures.add(line.partition(";")[0].strip())
    print("G-code bed:", beds.get("curr_bed_type", "unknown"),
          "| Default:", beds.get("default_bed_type", "unknown"),
          "| Commands:", ", ".join(sorted(temperatures)) or "unknown")
    if not beds.get("curr_bed_type") or beds.get("curr_bed_type") != beds.get("default_bed_type"):
        print("Review: bed type missing or different from default. Check surface and re-slice.")
    for line in (job / "slicer.log").read_text(errors="replace").splitlines():
        if "[error]" in line or "[warning]" in line:
            print("Review:", line[:250])


if __name__ == "__main__":
    main()
