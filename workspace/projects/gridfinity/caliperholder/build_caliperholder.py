"""Gridfinity 6x1 holder for a Clockwise Tools 6 inch digital caliper.

The caliper stands on edge with the beam horizontal and the long (outside)
jaws pointing down into a slot.

Run headless:
    flatpak run --command=FreeCADCmd org.freecad.FreeCAD build_caliperholder.py

Axes: X = along the beam (6 units), Y = front-to-back (1 unit), Z = up.
The display faces the front (-Y) and the jaws are at the left (low X).

Caliper coordinates used below: u runs along the beam from the jaw end,
v is the distance below the beam's lower edge (negative above it), and
t is front-to-back from the middle of the beam's thickness.
"""

import math
import os

import FreeCAD as App
import MeshPart
import Part
from FreeCAD import Vector as V

OUT = os.path.dirname(os.path.abspath(__file__))
NAME = "caliper_holder_6x1"

# ---------------------------------------------------------------- Gridfinity
PITCH = 42.0
CLEARANCE = 0.25
UNITS_X, UNITS_Y = 6, 1
W = UNITS_X * PITCH - 2 * CLEARANCE  # 251.5
D = UNITS_Y * PITCH - 2 * CLEARANCE  # 41.5
FOOT_H = 4.75
BASE_TOP = 7.0
CORNER_R = 3.75
MAX_HEIGHT = 95.0
Z_LOW = FOOT_H + 0.15  # blocks start inside the base plate so the fuse is clean

# ------------------------------------------- caliper, measured from the photo
LENGTH = 239.0  # jaw end to beam end
BEAM_H = 16.2  # beam width, vertical when stored
LONG_JAW = [(0, 0), (7.4, 36.1), (14.7, 41.8), (19.6, 37.1), (27.4, 6.8), (27.4, 0)]  # (u, v), jaws closed
SHORT_JAW = [(0.5, -16.2), (7.0, -36.2), (10.0, -36.2), (12.5, -20.0), (12.5, -16.2)]
HOUSING_U = (13.5, 75.3)
HOUSING_BELOW = 7.0  # how far the display housing hangs below the beam edge
HOUSING_ABOVE = 6.1  # and how far it stands above the beam's upper edge
BUTTON_WING = [(50.8, 7.0), (56.8, 12.2), (68.8, 12.2), (75.3, 7.0)]
ROLLER = (80.1, 5.9, 11.4)  # thumb roller: u, v of its centre, diameter
LOCK_SCREW = (45.5, 5.5, 7.6)  # u, head diameter, height above the housing

# Thicknesses are estimated from the edge-on photo, not measured.
STEEL_T = 3.5  # beam and jaws
HOUSING_FRONT = 12.0  # housing face in front of the beam's mid-plane
HOUSING_BACK = 4.0  # housing back behind it
ROLLER_T = 8.5

# -------------------------------------------------------------------- holder
SLOT_W = 5.5  # jaw and beam slots
POCKET_FRONT = 13.5  # housing pocket, measured from the beam's mid-plane
POCKET_BACK = 6.0
WALL = 2.5
LEAD_IN = 1.0  # flare at the top of every slot
TIP_CLEAR = 1.2  # air under the long jaw tips
GRIP = 6.5  # how far the block rises above the beam's lower edge
PLINTH_Z = 11.0

X0 = (W - LENGTH) / 2  # caliper is centred along the holder
ZB = BASE_TOP + TIP_CLEAR + max(v for _, v in LONG_JAW)  # beam's lower edge
TOP = ZB + GRIP
# The block is centred front-to-back, which puts the beam behind centre.
YB = D / 2 + (POCKET_FRONT - POCKET_BACK) / 2
Y_FRONT, Y_BACK = YB - POCKET_FRONT - WALL, YB + POCKET_BACK + WALL

HEAD_U = (-4.5, 91.5)
POCKET_U = (12.5, 88.5)
RELIEF_U = 49.0  # pocket drops here to clear the button wing and thumb roller
RELIEF_V = 14.0
TAIL_U = (205.0, 233.0)


def rounded_rect(x0, y0, x1, y1, r, z):
    p = [
        V(x0 + r, y0, z), V(x1 - r, y0, z),
        V(x1, y0 + r, z), V(x1, y1 - r, z),
        V(x1 - r, y1, z), V(x0 + r, y1, z),
        V(x0, y1 - r, z), V(x0, y0 + r, z),
    ]
    k = r * (1 - math.sqrt(0.5))
    mids = [
        V(x1 - k, y0 + k, z), V(x1 - k, y1 - k, z),
        V(x0 + k, y1 - k, z), V(x0 + k, y0 + k, z),
    ]
    edges = []
    for i in range(4):
        a, b = p[2 * i], p[2 * i + 1]
        c = p[(2 * i + 2) % 8]
        edges.append(Part.makeLine(a, b))
        edges.append(Part.Arc(b, mids[i], c).toShape())
    return Part.Wire(edges)


def foot(cx, cy):
    def ring(size, r, z):
        h = size / 2
        return rounded_rect(cx - h, cy - h, cx + h, cy + h, r, z)

    return Part.makeLoft(
        [ring(35.6, 0.8, 0), ring(37.2, 1.6, 0.8), ring(37.2, 1.6, 2.6), ring(41.5, 3.75, FOOT_H)],
        True, True,
    )


def along_x(u0, u1, yz):
    """Extrude a Y-Z outline along the beam between two u positions."""
    pts = [V(X0 + u0, y, z) for y, z in yz]
    face = Part.Face(Part.makePolygon(pts + [pts[0]]))
    return face.extrude(V(u1 - u0, 0, 0))


def slot(u0, u1, y0, y1, floor):
    """Open-topped cut with a lead-in flare at the top."""
    f, top = LEAD_IN, TOP + 1
    return along_x(u0, u1, [
        (y0, floor), (y1, floor), (y1, TOP - f), (y1 + f + 1, top), (y0 - f - 1, top), (y0, TOP - f),
    ])


def caliper_prism(uv, t0, t1):
    pts = [V(X0 + u, YB + t0, ZB - v) for u, v in uv]
    face = Part.Face(Part.makePolygon(pts + [pts[0]]))
    return face.extrude(V(0, t1 - t0, 0))


# ------------------------------------------------------------------ solid
feet = [
    foot(PITCH * i + PITCH / 2 - CLEARANCE, PITCH * j + PITCH / 2 - CLEARANCE)
    for i in range(UNITS_X)
    for j in range(UNITS_Y)
]
plate = Part.Face(rounded_rect(0, 0, W, D, CORNER_R, FOOT_H)).extrude(V(0, 0, BASE_TOP - FOOT_H))

box = lambda z: [(Y_FRONT, Z_LOW), (Y_BACK, Z_LOW), (Y_BACK, z), (Y_FRONT, z)]
plinth = along_x(1.5 - X0, W - 1.5 - X0, box(PLINTH_Z))
head = along_x(*HEAD_U, box(TOP))
tail_half = SLOT_W / 2 + 3.5
tail = along_x(*TAIL_U, [
    (Y_FRONT, Z_LOW), (Y_FRONT, PLINTH_Z), (YB - tail_half, 40), (YB - tail_half, TOP),
    (YB + tail_half, TOP), (YB + tail_half, 40), (Y_BACK, PLINTH_Z), (Y_BACK, Z_LOW),
])
body = plate.fuse(feet + [plinth, head, tail])

half = SLOT_W / 2
ledge_z = ZB - HOUSING_BELOW
cuts = [
    slot(-1.5, 29.0, YB - half, YB + half, BASE_TOP),  # long jaws
    slot(POCKET_U[0], POCKET_U[1], YB - POCKET_FRONT, YB + POCKET_BACK, ledge_z),  # housing rests here
    slot(RELIEF_U, POCKET_U[1], YB - POCKET_FRONT, YB + POCKET_BACK, ZB - RELIEF_V),
    slot(POCKET_U[1] - 1, HEAD_U[1] + 1, YB - half, YB + half, ZB - 1.0),  # beam leaves the block
    slot(TAIL_U[0] - 1, TAIL_U[1] + 1, YB - half, YB + half, ZB),  # beam rests here
]
body = body.cut(cuts).removeSplitter()

# -------------------------------------------------- reference caliper (not printed)
s = STEEL_T / 2
steel = Part.makeCompound([
    caliper_prism([(0, 0), (LENGTH, 0), (LENGTH, -BEAM_H), (0, -BEAM_H)], -s, s),
    caliper_prism(LONG_JAW, -s, s),
    caliper_prism(SHORT_JAW, -s, s),
])
hu0, hu1 = HOUSING_U
housing = caliper_prism(
    [(hu0, HOUSING_BELOW), (hu1, HOUSING_BELOW), (hu1, -BEAM_H - HOUSING_ABOVE), (hu0, -BEAM_H - HOUSING_ABOVE)],
    -HOUSING_FRONT, HOUSING_BACK,
).fuse(caliper_prism(BUTTON_WING, -HOUSING_FRONT, HOUSING_BACK))
ru, rv, rd = ROLLER
lu, ld, lh = LOCK_SCREW
screw_z = ZB + BEAM_H + HOUSING_ABOVE
knobs = Part.makeCompound([
    Part.makeCylinder(rd / 2, ROLLER_T, V(X0 + ru, YB - ROLLER_T / 2, ZB - rv), V(0, 1, 0)),
    Part.makeCylinder(ld / 2, lh, V(X0 + lu, YB, screw_z), V(0, 0, 1)),
])

# ----------------------------------------------------------------- checks
assert body.isValid(), "body is not a valid shape"
assert len(body.Solids) == 1, f"expected one solid, got {len(body.Solids)}"
tools = Part.makeCompound([steel, housing, knobs])
bb, tb = body.BoundBox, tools.BoundBox
clash = body.common(tools).Volume
print(f"body bbox  X {bb.XMin:.2f}..{bb.XMax:.2f}  Y {bb.YMin:.2f}..{bb.YMax:.2f}  Z {bb.ZMin:.2f}..{bb.ZMax:.2f}")
print(f"caliper    X {tb.XMin:.2f}..{tb.XMax:.2f}  Y {tb.YMin:.2f}..{tb.YMax:.2f}  Z {tb.ZMin:.2f}..{tb.ZMax:.2f}")
print(f"body volume {body.Volume / 1000:.1f} cm3, caliper/body interference {clash:.3f} mm3")
print(f"beam lower edge Z {ZB:.1f}, block top Z {TOP:.1f}, housing ledge Z {ledge_z:.1f}, beam mid-plane Y {YB:.2f}")
print(f"block Y {Y_FRONT:.2f}..{Y_BACK:.2f} ({Y_BACK - Y_FRONT:.1f} wide), caliper starts at X {X0:.2f}")
assert max(bb.ZMax, tb.ZMax) <= MAX_HEIGHT, "over the drawer clearance"
assert tb.XMin >= 0 and tb.XMax <= W and tb.YMin >= 0 and tb.YMax <= D, "caliper leaves the footprint"
assert clash < 0.01, "reference caliper intersects the holder"

# ----------------------------------------------------------------- output
doc = App.newDocument("CaliperHolder")
for label, shape in (("CaliperHolder", body), ("Ref_Steel", steel), ("Ref_Housing", housing), ("Ref_Knobs", knobs)):
    o = doc.addObject("Part::Feature", label)
    o.Shape = shape
doc.recompute()
doc.saveAs(os.path.join(OUT, NAME + ".FCStd"))

mesh = MeshPart.meshFromShape(Shape=body, LinearDeflection=0.02, AngularDeflection=0.2, Relative=False)
print(f"mesh: {mesh.CountFacets} facets, solid={mesh.isSolid()}, non-manifold={mesh.hasNonManifolds()}, "
      f"self-intersecting={mesh.hasSelfIntersections()}")
assert mesh.isSolid() and not mesh.hasNonManifolds()
mesh.write(os.path.join(OUT, NAME + ".3mf"))
print("saved")
