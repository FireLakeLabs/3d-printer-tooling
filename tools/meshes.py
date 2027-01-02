"""Read placed objects from STL and 3MF files with the standard library only."""

from array import array
import math
from pathlib import Path
import struct
import xml.etree.ElementTree as ET
import zipfile

CORE = "{http://schemas.microsoft.com/3dmanufacturing/core/2015/02}"
PATH = "{http://schemas.microsoft.com/3dmanufacturing/production/2015/06}path"
UNITS = {"micron": 0.001, "millimeter": 1, "centimeter": 10, "inch": 25.4, "foot": 304.8, "meter": 1000}
SAME = (1, 0, 0, 0, 1, 0, 0, 0, 1, 0, 0, 0)


class Placed:
    """One object as placed: id, name, vertices in mm and triangles as index triples."""

    def __init__(self, number, name):
        self.id, self.name, self.vertices, self.triangles = number, name, [], []

    def add(self, vertices, triangles, m):
        start = len(self.vertices)
        self.vertices += [(x*m[0] + y*m[3] + z*m[6] + m[9], x*m[1] + y*m[4] + z*m[7] + m[10],
                           x*m[2] + y*m[5] + z*m[8] + m[11]) for x, y, z in vertices]
        flip = (m[0]*(m[4]*m[8]-m[5]*m[7]) - m[1]*(m[3]*m[8]-m[5]*m[6]) + m[2]*(m[3]*m[7]-m[4]*m[6])) < 0
        self.triangles += [(a+start, c+start, b+start) if flip else (a+start, b+start, c+start)
                           for a, b, c in triangles]

    def bounds(self):
        return [(min(v[i] for v in self.vertices), max(v[i] for v in self.vertices)) for i in range(3)]

    def volume(self):
        total = 0
        for t in self.triangles:
            a, b, c = (self.vertices[i] for i in t)
            total += a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])
        return total / 6


def matrix(text):
    return tuple(float(x) for x in text.split()) if text else SAME


def combine(a, b):
    """Apply a, then b."""
    rows = [[sum(a[3*r+k] * b[3*k+c] for k in range(3)) for c in range(3)] for r in range(4)]
    return tuple(v + (b[9+c] if r == 3 else 0) for r, row in enumerate(rows) for c, v in enumerate(row))


def read_stl(path):
    data = path.read_bytes()
    points, index, triangles = [], {}, []
    count = struct.unpack_from("<I", data, 80)[0] if len(data) >= 84 else -1
    if len(data) == 84 + 50*count:
        facets = [struct.unpack_from("<9f", data, 96 + 50*i) for i in range(count)]
    else:
        numbers = array("d")
        for line in data.decode("utf-8", "replace").splitlines():
            if line.strip().startswith("vertex"):
                numbers.extend(float(x) for x in line.split()[1:4])
        facets = [numbers[i:i+9] for i in range(0, len(numbers) - 8, 9)]
    if not facets:
        raise ValueError(f"No triangles in {path}")
    for facet in facets:
        corner = []
        for i in (0, 3, 6):
            point = tuple(facet[i:i+3])
            if point not in index:
                index[point] = len(points)
                points.append(point)
            corner.append(index[point])
        triangles.append(tuple(corner))
    placed = Placed("1", path.stem)
    placed.add(points, triangles, SAME)
    return [placed]


def plates(path):
    """Object ids on each plate of a slicer project. Empty for an STL or a plain 3MF."""
    if path.suffix.lower() != ".3mf":
        return {}
    with zipfile.ZipFile(path) as archive:
        if "Metadata/model_settings.config" not in archive.namelist():
            return {}
        root = ET.fromstring(archive.read("Metadata/model_settings.config"))
    found = {}
    for number, plate in enumerate(root.findall("plate"), 1):
        found[number] = {m.get("value") for m in plate.findall("model_instance/metadata")
                         if m.get("key") == "object_id"}
    return found


def read_3mf(path):
    with zipfile.ZipFile(path) as archive:
        names = {name.lower(): name for name in archive.namelist()}
        models, labels, helpers = {}, {}, set()

        def model(part):
            key = part.lstrip("/").lower()
            if key not in models:
                root = ET.fromstring(archive.read(names[key]))
                models[key] = (root, {o.get("id"): o for o in root.iter(CORE + "object")})
            return models[key]

        if "metadata/model_settings.config" in names:
            settings = ET.fromstring(archive.read(names["metadata/model_settings.config"]))
            for item in settings.findall("object"):
                for meta in item.findall("metadata"):
                    if meta.get("key") == "name":
                        labels[item.get("id")] = meta.get("value")
                # Modifiers, blockers and negative volumes are not printed as drawn.
                helpers |= {(item.get("id"), p.get("id")) for p in item.findall("part")
                            if p.get("subtype", "normal_part") != "normal_part"}
        main = next(n for n in names if n.endswith("3dmodel.model"))
        root, _ = model(main)
        scale = UNITS[root.get("unit", "millimeter")]

        def collect(placed, part, number, m):
            item = model(part)[1][number]
            mesh = item.find(CORE + "mesh")
            if mesh is not None:
                placed.add([tuple(float(v.get(k)) for k in "xyz") for v in mesh.iter(CORE + "vertex")],
                           [tuple(int(t.get(k)) for k in ("v1", "v2", "v3")) for t in mesh.iter(CORE + "triangle")],
                           tuple(v * scale for v in m))
            for child in item.iter(CORE + "component"):
                if (placed.id, child.get("objectid")) not in helpers:
                    collect(placed, child.get(PATH, part), child.get("objectid"),
                            combine(matrix(child.get("transform")), m))

        found = []
        for item in root.findall(f"{CORE}build/{CORE}item"):
            number = item.get("objectid")
            label = labels.get(number) or model(item.get(PATH, main))[1][number].get("name") or f"object {number}"
            placed = Placed(number, label)
            collect(placed, item.get(PATH, main), number, matrix(item.get("transform")))
            if placed.triangles:
                found.append(placed)
    if not found:
        raise ValueError(f"No placed meshes in {path}")
    return found


def read(path):
    path = Path(path)
    if path.suffix.lower() == ".stl":
        return read_stl(path)
    if path.suffix.lower() == ".3mf":
        return read_3mf(path)
    raise ValueError(f"Expected STL or 3MF: {path}")


def normal(a, b, c):
    """Unit normal and area of a triangle, or None when it has no area."""
    u, v = [b[i]-a[i] for i in range(3)], [c[i]-a[i] for i in range(3)]
    n = (u[1]*v[2]-u[2]*v[1], u[2]*v[0]-u[0]*v[2], u[0]*v[1]-u[1]*v[0])
    size = math.sqrt(sum(x*x for x in n))
    return ([x/size for x in n], size/2) if size > 1e-9 else None
