"""Rebuild one size of the Magnet Pen Bambu project as a four-plate Snapmaker U1 project.

Meshes and part transforms are copied unchanged. Printer and filament settings come from a
U1 project already in this workshop. Usage, from the repository root:

    python3 -I workspace/projects/gridfinity/magnet-pen/build_u1.py SOURCE.3mf OUTPUT.3mf --size 6x2
"""
import argparse
import json
from pathlib import Path
import re
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[4]
BASE = ROOT / "workspace/projects/gridfinity/Books/Wago/1-book-base.3mf"
CORE = "{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}"
PROD = "{http://schemas.microsoft.com/3dmanufacturing/production/2015/06}"
CENTRE, STRIDE = (135.5, 136.0), 270 * 1.2   # U1 plate centre, slicer spacing between plates
# Filaments loaded on 28 December 2026, all Generic PLA: magenta, cream, dark blue, black
COLOURS = ["#D81B60", "#FEE5A5", "#003776", "#000000"]
# Author's filament -> U1 toolhead: black 4, white 2 (cream), red 1 (magenta), blue 3
TOOL = {"1": "4", "2": "2", "3": "1", "4": "3"}
PLATES = [("pens", "Body & Shuttle"), ("magenta knob", "Red Knob"),
          ("blue knob", "Blue Knob"), ("case", "Bin")]
# Settings the author changed or relied on. Print order stays "by layer".
AUTHOR = ["initial_layer_line_width", "initial_layer_print_height", "min_bead_width",
          "reduce_crossing_wall", "sparse_infill_pattern", "wall_generator", "wall_loops",
          "wall_sequence", "top_surface_pattern", "bottom_surface_pattern", "layer_height",
          "sparse_infill_density", "top_shell_layers", "bottom_shell_layers", "enable_support"]


def meta(element):
    return {m.get("key"): m.get("value") for m in element.findall("metadata") if m.get("key")}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    parser.add_argument("--size", default="6x2")
    args = parser.parse_args()
    src = zipfile.ZipFile(args.source)
    text = src.read("3D/3dmodel.model").decode()
    tree = ET.fromstring(text)
    config = ET.fromstring(src.read("Metadata/model_settings.config"))
    objects = {o.get("id"): o for o in config.findall("object")}
    plate = next(p for p in config.findall("plate") if meta(p).get("plater_name") == args.size)
    ids = [meta(i)["object_id"] for i in plate.findall("model_instance")]
    by_name = {meta(objects[i])["name"]: i for i in ids}
    if set(by_name) != {n for _, n in PLATES}:
        raise SystemExit(f"Unexpected parts on plate {args.size}: {sorted(by_name)}")

    meshes = {}

    def vertices(path, oid):
        if path not in meshes:
            meshes[path] = {o.get("id"): [tuple(float(v.get(a)) for a in "xyz") for v in o.iter(CORE + "vertex")]
                            for o in ET.fromstring(src.read(path.lstrip("/"))).iter(CORE + "object")}
        return meshes[path][oid]

    settings, resources, items, paths = ET.Element("config"), [], [], []
    plates = []
    for n, (label, name) in enumerate(PLATES):
        oid = by_name[name]
        # Bounds of the whole object, before the build transform
        points = []
        for c in next(o for o in tree.iter(CORE + "object") if o.get("id") == oid).iter(CORE + "component"):
            path, m = c.get(PROD + "path"), [float(x) for x in c.get("transform").split()]
            if path not in paths:
                paths.append(path)
            points += [tuple(sum(v[i] * m[3 * i + j] for i in range(3)) + m[9 + j] for j in range(3))
                       for v in vertices(path, c.get("objectid"))]
        low = [min(p[i] for p in points) for i in range(3)]
        high = [max(p[i] for p in points) for i in range(3)]
        x = CENTRE[0] + STRIDE * (n % 2) - (low[0] + high[0]) / 2
        y = CENTRE[1] - STRIDE * (n // 2) - (low[1] + high[1]) / 2
        print(f"plate {n + 1} {label}: {' x '.join(f'{high[i] - low[i]:.2f}' for i in range(3))} mm")
        resources.append(re.search(rf'<object id="{oid}" .*?</object>', text, re.S).group(0))
        items.append(f'<item objectid="{oid}" transform="1 0 0 0 1 0 0 0 1 {x:.6f} {y:.6f} {-low[2]:.6f}" printable="1"/>')
        entry = objects[oid]
        for m in entry.iter("metadata"):
            if m.get("key") == "extruder":
                m.set("value", TOOL[m.get("value")])
            if m.get("value") == "Red Knob":
                m.set("value", "Magenta Knob")
        settings.append(entry)
        element = ET.Element("plate")
        for key, value in (("plater_id", n + 1), ("plater_name", f"{args.size} {label}"), ("locked", "false")):
            ET.SubElement(element, "metadata", key=key, value=str(value))
        instance = ET.SubElement(element, "model_instance")
        for key, value in (("object_id", oid), ("instance_id", 0), ("identify_id", 100 + n)):
            ET.SubElement(instance, "metadata", key=key, value=str(value))
        plates.append(element)
    settings.extend(plates)

    author = json.loads(src.read("Metadata/project_settings.config"))
    with zipfile.ZipFile(BASE) as base:
        project = json.loads(base.read("Metadata/project_settings.config"))
        types, rels = base.read("[Content_Types].xml"), base.read("_rels/.rels").decode()
    changed = set(project["different_settings_to_system"][0].split(";"))
    for key in AUTHOR:
        project[key] = author[key]
        changed.add(key)
    # The base project has another PLA in toolhead 4. Give it the Generic PLA from toolhead 1.
    for key, value in project.items():
        if (isinstance(value, list) and len(value) in (4, 8) and key != "printable_area"
                and not key.endswith("extruder_id") and key != "filament_self_index"):
            n = len(value) // 4
            value[3 * n:] = value[:n]
    project["filament_colour"] = list(COLOURS)
    project["filament_multi_colour"] = list(COLOURS)
    # Tall parts on small feet
    project["brim_type"], project["print_sequence"] = "outer_only", "by layer"
    changed.add("brim_type")
    project["different_settings_to_system"] = [";".join(sorted(changed - {""}))] + [""] * 5
    project["printer_settings_id"] = "Snapmaker U1 (0.4 nozzle)"
    project["inherits_group"] = [""] * 6
    project["wipe_tower_x"], project["wipe_tower_y"] = ["165"] * 4, ["225.13"] * 4

    # Drop the author's account id, images and slice records
    head = text[:text.index("<resources>")]
    head = re.sub(r'(<metadata name="DesignerUserId">)[^<]*', r"\1", head)
    head = re.sub(r' *<metadata name="Thumbnail[^\n]*\n', "", head)
    rels = re.sub(r"\s*<Relationship [^>]*\.png[^>]*/>", "", rels)
    model = (head + "<resources>\n" + "\n".join(resources) + "\n </resources>\n <build>\n"
             + "\n".join(items) + "\n </build>\n</model>\n")
    links = "".join(f'<Relationship Target="{p}" Id="rel-{i}" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>'
                    for i, p in enumerate(paths, 1))
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(args.output, "w", zipfile.ZIP_DEFLATED) as out:
        out.writestr("[Content_Types].xml", types)
        out.writestr("_rels/.rels", rels)
        out.writestr("3D/3dmodel.model", model)
        out.writestr("3D/_rels/3dmodel.model.rels", '<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns='
                     f'"http://schemas.openxmlformats.org/package/2006/relationships">{links}</Relationships>')
        for p in paths:
            out.writestr(p.lstrip("/"), src.read(p.lstrip("/")))
        out.writestr("Metadata/model_settings.config", '<?xml version="1.0" encoding="UTF-8"?>\n'
                     + ET.tostring(settings, encoding="unicode"))
        out.writestr("Metadata/project_settings.config", json.dumps(project, indent=1))
    print("Wrote", args.output)


if __name__ == "__main__":
    main()
