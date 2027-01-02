"""Pen holder, stacking tray and flat-bottomed top bin for two pairs of magnet pens, with fit checks.

Run from the checkout root:
  .local/cq/bin/python workspace/projects/gridfinity/magnet-pen/case/build_case.py
"""
from collections import Counter
import math
from pathlib import Path
import struct

import cadquery as cq
from cadquery import exporters, importers
from cqgridfinity import GridfinityBox

OUT = Path(__file__).resolve().parent
X, Y = 2, 3                       # grid units
HOLDER_U, TRAY_U, TOP_U = 4, 6, 3  # 4 + 6 = the 10 units of ../../tall-bins
HEIGHT_LIMIT = 73.8 + 25          # room above the tall bins
WALL = 1.2
FONT = "/usr/share/fonts/google-droid-sans-fonts/DroidSans-Bold.ttf"  # any bold TTF will do
# Assembled pen, from the source meshes: 82 mm body and 13 mm knob
BODY_R, KNOB_R, KNOB_L, PEN_L = 7.5, 8.15, 13.0, 95.0
PITCH = 19.5
AXIS_Z = 18.5                     # pen axis at rest
CRADLE_R, KNOB_POCKET_R = 8.0, 9.0
CRADLE_Z = AXIS_Z - BODY_R + CRADLE_R
BLOCK_TOP = 20.0
FLOOR = 7.0
KNOB_END = 57.5                   # y of the knob face, 4 mm from the back wall
TIP = KNOB_END - PEN_L
PIVOT = TIP + 26.0                # front edge of the cradles, tip hangs over a well
XS = [(i - 1.5) * PITCH for i in range(4)]


def rod(x, z, r, y0, y1):
    return cq.Workplane("XZ", origin=(x, y1, z)).circle(r).extrude(y1 - y0)


def slot(x, r, y0, y1):
    """Round-bottomed channel, open upward."""
    return rod(x, CRADLE_Z, r, y0, y1).union(
        cq.Workplane("XY", origin=(x, (y0 + y1) / 2, CRADLE_Z)).box(2 * r, y1 - y0, 30, centered=(True, True, False)))


def pen(x):
    return rod(x, AXIS_Z, BODY_R, TIP, KNOB_END - KNOB_L).union(
        rod(x, AXIS_Z, KNOB_R, KNOB_END - KNOB_L, KNOB_END))


def holder():
    if not Path(FONT).is_file():
        raise SystemExit(f"Set FONT to an installed font file: {FONT}")
    shell = GridfinityBox(X, Y, HOLDER_U, wall_th=WALL).render()
    half_x, half_y = X * 21 - 0.25 - WALL / 2, Y * 21 - 0.25 - WALL / 2
    block = cq.Workplane("XY", origin=(0, (PIVOT + half_y) / 2, FLOOR - 0.5)).box(
        2 * half_x, half_y - PIVOT, BLOCK_TOP - FLOOR + 0.5, centered=(True, True, False))
    block = block.edges("|Z and >Y").fillet(3.0)
    for x in XS:
        block = block.cut(slot(x, CRADLE_R, PIVOT - 1, KNOB_END - KNOB_L))
        block = block.cut(slot(x, KNOB_POCKET_R, KNOB_END - KNOB_L - 1, KNOB_END + 1.5))
    body = shell.union(block)
    for x, label in ((-PITCH, "6x2"), (PITCH, "6x3")):
        body = body.cut(cq.Workplane("XY", origin=(x, (TIP - 61.5) / 2, FLOOR - 0.6)).text(
            label, 12, 2, fontPath=FONT, combine=False))
    return body


def tray():
    return GridfinityBox(X, Y, TRAY_U, wall_th=WALL, width_div=1, scoops=True).render()


def top_bin():
    """Open bin on one flat foot, so it closes the tray below like a lid."""
    def step(z, inset, h, taper=0):
        w = cq.Workplane("XY", origin=(0, 0, z)).sketch().rect(X * 42 - 0.5 - 2 * inset, Y * 42 - 0.5 - 2 * inset)
        w = w.vertices().fillet(3.75 - inset).finalize()
        return w.extrude(h, taper=taper)
    join = 10.0                   # generator shell above this height, own base below
    outer = (step(0, 2.95, 0.8, -45).union(step(0.8, 2.15, 1.8)).union(step(2.6, 2.15, 2.15, -45))
             .union(step(4.75, 0, join - 4.75)))
    turn = 2.6 + WALL * math.tan(math.radians(22.5))   # keeps the sloped wall as thick as the rest
    cavity = (step(WALL, 2.15 + WALL, turn - WALL).union(step(turn, 2.15 + WALL, 2.15, -45))
              .union(step(turn + 2.15, WALL, join)))
    shell = GridfinityBox(X, Y, TOP_U, wall_th=WALL).render()
    rim = shell.intersect(cq.Workplane("XY", origin=(0, 0, join)).box(200, 200, 100, centered=(True, True, False)))
    return outer.cut(cavity).union(rim)


def volume(shape):
    return sum(s.Volume() for s in shape.solids().vals())


def check_mesh(path):
    data = path.read_bytes()
    n = struct.unpack_from("<I", data, 80)[0]
    if len(data) == 84 + 50 * n:
        raw = [struct.unpack_from("<9f", data, 84 + 50 * i + 12) for i in range(n)]
    else:
        v = [tuple(map(float, l.split()[1:])) for l in data.decode().splitlines() if l.strip().startswith("vertex")]
        raw = [v[i] + v[i + 1] + v[i + 2] for i in range(0, len(v), 3)]
    edges = Counter()
    for t in raw:
        p = [tuple(round(c, 4) for c in t[k:k + 3]) for k in (0, 3, 6)]
        if len(set(p)) < 3:
            continue  # sliver that collapses at 0.1 um
        for i in range(3):
            edges[(p[i], p[(i + 1) % 3])] += 1
    return len(raw), sum(1 for (a, b), k in edges.items() if k != 1 or edges.get((b, a)) != 1)


def main():
    parts = {}
    for name, shape in ((f"pen_holder_2x3x{HOLDER_U}", holder()), (f"tray_2x3x{TRAY_U}", tray()),
                        (f"top_flat_2x3x{TOP_U}", top_bin())):
        exporters.export(shape, str(OUT / f"{name}.step"))
        exporters.export(shape, str(OUT / f"{name}.stl"), tolerance=0.02, angularTolerance=0.15)
        s = importers.importStep(str(OUT / f"{name}.step"))
        b = s.val().BoundingBox()
        tris, bad = check_mesh(OUT / f"{name}.stl")
        print(f"{name}: {b.xlen:.2f} x {b.ylen:.2f} x {b.zlen:.2f}, {s.solids().size()} solid, valid "
              f"{s.val().isValid()}, {volume(s) / 1000:.0f} cm3, mesh {tris} triangles, {bad} bad edges")
        assert s.solids().size() == 1 and s.val().isValid() and bad == 0 and abs(b.zmin) < 1e-3
        parts[name] = s
    base, top, cover = parts.values()
    raised = top.translate((0, 0, 7 * HOLDER_U))
    print(f"stack height {raised.val().BoundingBox().zmax:.2f} mm (tall bins 73.8)")
    assert abs(raised.val().BoundingBox().zmax - 73.8) < 0.05
    for lift in (0, 1, 3, 8, 16):
        assert volume(cover.translate((0, 0, 7 * TRAY_U + lift)).intersect(top)) < 0.01, lift
    seated = cover.translate((0, 0, 7 * (HOLDER_U + TRAY_U)))
    full = seated.val().BoundingBox().zmax
    print(f"with top bin {full:.2f} mm of {HEIGHT_LIMIT:.1f} available, lifts straight out")
    assert full <= HEIGHT_LIMIT
    # The flat base meets the tray divider, and a standard bin still stacks on the new rim
    probe = cover.intersect(cq.Workplane("XY").box(1, 1, 100)).val().BoundingBox()
    print(f"base {probe.zmin:.2f} to {probe.zmax:.2f} mm at the middle")
    mate = GridfinityBox(X, Y, 3).render().translate((0, 0, 7 * TOP_U))
    assert volume(mate.intersect(cover)) < 0.01
    for z in (2, 8, 15, 20):
        ring = cover.intersect(cq.Workplane("XY", origin=(0, 0, z)).box(200, 200, 0.02)).faces(">Z").val().innerWires()[0].BoundingBox()
        print(f"  inside at {z} mm: {ring.xlen:.2f} x {ring.ylen:.2f}")
    pens = [pen(x) for x in XS]
    print("overlap mm3: tray/holder %.3f" % volume(raised.intersect(base)),
          "| pens/holder", [round(volume(p.intersect(base)), 3) for p in pens],
          "| pens/tray", [round(volume(p.intersect(raised)), 3) for p in pens])
    assert volume(raised.intersect(base)) < 0.5
    assert all(volume(p.intersect(s)) < 0.01 for p in pens for s in (base, raised))
    print(f"gap above knobs {7 * HOLDER_U - AXIS_Z - KNOB_R:.2f} mm")
    # Press the tip down: the pen rocks on the front edge of its cradle
    full = math.degrees(math.asin((AXIS_Z - BODY_R - FLOOR) / (PIVOT - TIP)))
    for x in XS:
        for f in (0.25, 0.5, 0.75, 0.95):
            # A hair of lift keeps the resting line contact out of the overlap figure
            turned = pen(x).rotate((x, PIVOT, AXIS_Z - BODY_R), (x + 1, PIVOT, AXIS_Z - BODY_R), full * f).translate((0, 0, 0.05))
            hit = volume(turned.intersect(base))
            assert hit < 0.5, (x, f, hit)
    print(f"tips {full:.1f} deg freely, knob top reaches {turned.val().BoundingBox().zmax:.1f} mm "
          f"against a rim at {base.val().BoundingBox().zmax:.1f}")
    asm = cq.Compound.makeCompound([p.val() for p in pens])
    exporters.export(cq.Workplane(asm), "workspace/scratch/magnet-pen/pens.stl")


if __name__ == "__main__":
    main()
