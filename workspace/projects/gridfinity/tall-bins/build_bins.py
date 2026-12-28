"""Build the tall open bins, then reopen and check the exports.

Run from the checkout root:
  .local/cq/bin/python workspace/projects/gridfinity/tall-bins/build_bins.py
"""
from collections import Counter
from pathlib import Path

import cadquery as cq
from cadquery import exporters, importers
from cqgridfinity import GridfinityBox

OUT = Path(__file__).resolve().parent
LIMIT = 75.0      # mm, overall height including the stacking lip
BED = 270.0       # mm, Snapmaker U1
HEIGHT_U = 10     # 7 mm units. 11 units would be 80.8 mm
WALL = 1.2        # mm
# grid x, grid y, rotation of the print mesh about Z
BINS = [(7, 1, 45), (6, 1, 0), (5, 3, 0)]


def read_stl(path):
    """Return triangles from an ASCII or binary STL, vertices rounded to 0.1 um."""
    import struct
    data = path.read_bytes()
    n = struct.unpack_from("<I", data, 80)[0]
    if len(data) == 84 + 50 * n:
        raw = [struct.unpack_from("<9f", data, 84 + 50 * i + 12) for i in range(n)]
    else:
        v = [tuple(map(float, l.split()[1:])) for l in data.decode().splitlines()
             if l.strip().startswith("vertex")]
        raw = [v[i] + v[i + 1] + v[i + 2] for i in range(0, len(v), 3)]
    return [[tuple(round(c, 4) for c in t[k:k + 3]) for k in (0, 3, 6)] for t in raw]


for x, y, turn in BINS:
    name = f"bin_{min(x, y)}x{max(x, y)}x{HEIGHT_U}"
    bin_ = GridfinityBox(x, y, HEIGHT_U, wall_th=WALL).render()
    exporters.export(bin_, str(OUT / f"{name}.step"))
    placed = bin_.rotate((0, 0, 0), (0, 0, 1), turn)
    exporters.export(placed, str(OUT / f"{name}.stl"), tolerance=0.02, angularTolerance=0.15)

    solid = importers.importStep(str(OUT / f"{name}.step"))
    b = solid.val().BoundingBox()
    print(f"{name}: {b.xlen:.2f} x {b.ylen:.2f} x {b.zlen:.2f} mm, z from {b.zmin:.2f}, "
          f"{solid.solids().size()} solid, valid {solid.val().isValid()}, "
          f"{solid.val().Volume() / 1000:.0f} cm3")
    assert solid.solids().size() == 1 and solid.val().isValid()
    assert b.zlen <= LIMIT and abs(b.zmin) < 1e-3
    # cavity size at mid height, and floor height at the middle
    mid = solid.intersect(cq.Workplane("XY", origin=(0, 0, 40)).box(400, 400, 0.1))
    ring = mid.faces(">Z").val().innerWires()[0].BoundingBox()
    probe = solid.intersect(cq.Workplane("XY").box(1, 1, 200))
    print(f"  inside {ring.xlen:.2f} x {ring.ylen:.2f} mm, floor at "
          f"{probe.val().BoundingBox().zmax:.2f} mm")
    # narrowest opening through the lip
    narrow = min((solid.intersect(cq.Workplane("XY", origin=(0, 0, z)).box(400, 400, 0.02))
                  .faces(">Z").val().innerWires()[0].BoundingBox() for z in (69.0, 69.5, 70.0, 70.5)),
                 key=lambda q: q.ylen)
    print(f"  narrowest opening {narrow.xlen:.2f} x {narrow.ylen:.2f} mm")

    tris = read_stl(OUT / f"{name}.stl")
    edges = Counter()
    for t in tris:
        for i in range(3):
            edges[(t[i], t[(i + 1) % 3])] += 1
    bad = sum(1 for (a, c), k in edges.items() if k != 1 or edges.get((c, a)) != 1)
    size = [max(v[i] for t in tris for v in t) - min(v[i] for t in tris for v in t) for i in range(3)]
    print(f"  mesh {len(tris)} triangles, {bad} bad edges, footprint "
          f"{size[0]:.1f} x {size[1]:.1f} x {size[2]:.2f} mm")
    assert bad == 0 and max(size[:2]) < BED and size[2] <= LIMIT
