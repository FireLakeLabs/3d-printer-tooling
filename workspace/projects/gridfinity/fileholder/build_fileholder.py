"""Gridfinity 3x2 holder for a 7-piece needle file set (6 files + 1 handle).

Run headless:
    flatpak run --command=FreeCADCmd org.freecad.FreeCAD build_fileholder.py

Axes: X = across (2 units), Y = front-to-back (3 units), Z = up.
The low ends of the tools sit at the front (Y = 0); the tips lean back.
Files are on the left (low X), the handle is on the right.
"""

import math
import os

import FreeCAD as App
import MeshPart
import Part
from FreeCAD import Vector as V

OUT = os.path.dirname(os.path.abspath(__file__))
NAME = "needle_file_holder_3x2"

# ---------------------------------------------------------------- Gridfinity
PITCH = 42.0
CLEARANCE = 0.25  # per side, between the bin and its grid cell
UNITS_X, UNITS_Y = 2, 3
W = UNITS_X * PITCH - 2 * CLEARANCE  # 83.5
L = UNITS_Y * PITCH - 2 * CLEARANCE  # 125.5
FOOT_H = 4.75
BASE_TOP = 7.0
CORNER_R = 3.75
MAX_HEIGHT = 95.0  # drawer clearance, base of holder to top of everything

# --------------------------------------------------------------------- files
N_FILES = 6
FILE_LEN = 150.0
FILE_ANGLE = 35.5  # degrees above horizontal
TROUGH_W = 7.4  # files are 6 wide
TROUGH_DEPTH = 4.0  # perpendicular to the trough floor
DIVIDER = 2.0
LEFT_WALL = 3.0
FILE_FLOOR_Z = 5.3  # lowest point of the trough floor
EDGE_CHAMFER = 0.5

# -------------------------------------------------------------------- handle
HANDLE_LEN = 130.0  # "just less than 13 cm"
HANDLE_DIA = 20.0  # "less than 20 mm"
HANDLE_ANGLE = 30.0
CRADLE_R = 11.0
CRADLE_DEPTH = 8.0  # handle stands 12 mm proud so it is easy to grab
HANDLE_STOP_Y = 11.2
HANDLE_FLOOR_Z = BASE_TOP
SEPARATOR = 2.4  # wall between the last file trough and the handle cradle

# ---------------------------------------------------------------- front wall
# One wall across the whole front, shared by the files and the handle. Its top
# is level; behind it the top runs back flat until it meets each sloped land.
WALL_Z = HANDLE_FLOOR_Z + HANDLE_DIA * math.cos(math.radians(HANDLE_ANGLE))  # level with the top of the handle's low end
WALL_T = 1.2  # thickness in front of the file ends
STOP_SQUARE = 3.5  # the file stop is square to the trough floor up to here, vertical above

# Ramps end here; everything behind is unsupported tip. A third of the way into
# the back grid square, so the back row of feet is tied in by more than the plate.
BACK_Y = 2 * PITCH - CLEARANCE + PITCH / 3 + 0.25


def rounded_rect(x0, y0, x1, y1, r, z):
    """Closed wire, always started at the same corner so lofts do not twist."""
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


def footprint_prism(z0, z1):
    face = Part.Face(rounded_rect(0, 0, W, L, CORNER_R, z0))
    return face.extrude(V(0, 0, z1 - z0))


Z_LOW = FOOT_H + 0.15  # blocks start inside the base plate so the fuse is clean


def extrude_profile(x0, x1, yz):
    pts = [V(x0, y, z) for y, z in yz]
    face = Part.Face(Part.makePolygon(pts + [pts[0]]))
    return face.extrude(V(x1 - x0, 0, 0))


def ramp_block(x0, x1, land_y, land_z, angle_deg):
    """Wedge whose top passes through (land_y, land_z) at the given slope."""
    t = math.tan(math.radians(angle_deg))
    z_at = lambda y: land_z + (y - land_y) * t
    return extrude_profile(x0, x1, [(0, Z_LOW), (0, z_at(0)), (BACK_Y, z_at(BACK_Y)), (BACK_Y, Z_LOW)])


def wall_block(x0, x1, land_y, land_z, angle_deg):
    """Level-topped bar from the front back to where it meets the sloped land."""
    y_meet = land_y + (WALL_Z - land_z) / math.tan(math.radians(angle_deg))
    return extrude_profile(x0, x1, [(0, Z_LOW), (0, WALL_Z), (y_meet, WALL_Z), (y_meet, Z_LOW)])


def place_on_ramp(shape, angle_deg, y, z):
    """Local +Y becomes the ramp direction, local +Z the ramp normal."""
    shape.rotate(V(0, 0, 0), V(1, 0, 0), angle_deg)
    shape.translate(V(0, y, z))
    return shape


def trough_cut(x0, x1):
    c, h, top = EDGE_CHAMFER, TROUGH_DEPTH, 40.0
    pts = [
        V(x0 + c, 0, 0), V(x1 - c, 0, 0), V(x1, 0, c), V(x1, 0, h - c), V(x1 + c, 0, h),
        V(x1 + c, 0, top), V(x0 - c, 0, top), V(x0 - c, 0, h), V(x0, 0, h - c), V(x0, 0, c),
    ]
    face = Part.Face(Part.makePolygon(pts + [pts[0]]))
    return face.extrude(V(0, 220, 0))


fa, ha = math.radians(FILE_ANGLE), math.radians(HANDLE_ANGLE)

# Lowest point of the trough floor, where the file's end meets the stop.
file_stop_y = WALL_T + STOP_SQUARE * math.sin(fa)
file_land = (file_stop_y - TROUGH_DEPTH * math.sin(fa), FILE_FLOOR_Z + TROUGH_DEPTH * math.cos(fa))
handle_land = (
    HANDLE_STOP_Y - CRADLE_DEPTH * math.sin(ha),
    HANDLE_FLOOR_Z + CRADLE_DEPTH * math.cos(ha),
)

trough_x = [LEFT_WALL + i * (TROUGH_W + DIVIDER) for i in range(N_FILES)]
files_right = trough_x[-1] + TROUGH_W
cradle_cx = files_right + SEPARATOR - (CRADLE_R - math.sqrt(CRADLE_R**2 - (CRADLE_R - CRADLE_DEPTH) ** 2)) + CRADLE_R

# ------------------------------------------------------------------ solid
feet = [
    foot(PITCH * i + PITCH / 2 - CLEARANCE, PITCH * j + PITCH / 2 - CLEARANCE)
    for i in range(UNITS_X)
    for j in range(UNITS_Y)
]
plate = footprint_prism(FOOT_H, BASE_TOP)

files_x1, handle_x0 = files_right + SEPARATOR, files_right + EDGE_CHAMFER
clip = footprint_prism(0, 200)

ramps = ramp_block(0, files_x1, file_land[0], file_land[1], FILE_ANGLE).fuse(
    ramp_block(handle_x0, W, handle_land[0], handle_land[1], HANDLE_ANGLE)
).common(clip)

body = plate.fuse(feet + [ramps])

cuts = [place_on_ramp(trough_cut(x, x + TROUGH_W), FILE_ANGLE, file_stop_y, FILE_FLOOR_Z) for x in trough_x]
cradle = Part.makeCylinder(CRADLE_R, 220, V(cradle_cx, 0, CRADLE_R), V(0, 1, 0)).fuse(
    Part.makeBox(2 * CRADLE_R, 220, 60, V(cradle_cx - CRADLE_R, 0, CRADLE_R))
)
cuts.append(place_on_ramp(cradle, HANDLE_ANGLE, HANDLE_STOP_Y, HANDLE_FLOOR_Z))
body = body.cut(cuts)

# Front wall. The tool pockets are cut square-edged here so the dividers keep
# their full width where they rise into the wall. The file stops lean forward,
# so the last step restores the wall to full thickness above them.
wall = wall_block(0, files_x1, file_land[0], file_land[1], FILE_ANGLE).fuse(
    wall_block(handle_x0, W, handle_land[0], handle_land[1], HANDLE_ANGLE)
)
pockets = [
    place_on_ramp(Part.makeBox(TROUGH_W, 220, 40, V(x, 0, 0)), FILE_ANGLE, file_stop_y, FILE_FLOOR_Z)
    for x in trough_x
]
wall = wall.cut(pockets + [cuts[-1]]).fuse(Part.makeBox(files_x1, WALL_T, WALL_Z - Z_LOW, V(0, 0, Z_LOW)))
body = body.fuse(wall.common(clip)).removeSplitter()

# -------------------------------------------------- reference tools (not printed)
ref_files = []
for x in trough_x:
    cx = x + TROUGH_W / 2
    blade = Part.makeBox(5.5, 105, 3.0, V(cx - 2.75, 0, 0))
    shank = Part.makeCylinder(1.5, FILE_LEN - 105, V(cx, 105, 1.5), V(0, 1, 0))
    ref_files.append(place_on_ramp(blade.fuse(shank), FILE_ANGLE, file_stop_y, FILE_FLOOR_Z))
ref_files = Part.makeCompound(ref_files)

hr = HANDLE_DIA / 2
ref_handle = place_on_ramp(
    Part.makeCylinder(hr, HANDLE_LEN, V(cradle_cx, 0, hr), V(0, 1, 0)),
    HANDLE_ANGLE, HANDLE_STOP_Y, HANDLE_FLOOR_Z,
)

# ----------------------------------------------------------------- checks
assert body.isValid(), "body is not a valid shape"
assert len(body.Solids) == 1, f"expected one solid, got {len(body.Solids)}"
bb = body.BoundBox
tools = Part.makeCompound([ref_files, ref_handle])
tb = tools.BoundBox
clash = body.common(tools).Volume

print(f"body bbox  X {bb.XMin:.2f}..{bb.XMax:.2f}  Y {bb.YMin:.2f}..{bb.YMax:.2f}  Z {bb.ZMin:.2f}..{bb.ZMax:.2f}")
print(f"tools bbox X {tb.XMin:.2f}..{tb.XMax:.2f}  Y {tb.YMin:.2f}..{tb.YMax:.2f}  Z {tb.ZMin:.2f}..{tb.ZMax:.2f}")
print(f"body volume {body.Volume / 1000:.1f} cm3, tool/body interference {clash:.3f} mm3")
print(f"file trough X starts {[round(x, 2) for x in trough_x]}, cradle centre X {cradle_cx:.2f}")
print(f"right cradle wall at land level {W - (cradle_cx + math.sqrt(CRADLE_R**2 - (CRADLE_R - CRADLE_DEPTH) ** 2)):.2f}")
tip_y = file_stop_y + FILE_LEN * math.cos(fa)
h_stop = (WALL_Z - HANDLE_FLOOR_Z) / math.cos(ha)
print(f"front wall: top Z {WALL_Z:.2f}, {WALL_Z - FILE_FLOOR_Z:.1f} above the file troughs' low point, {WALL_T} thick there; "
      f"handle stop {h_stop:.1f} of {HANDLE_DIA:.0f} high, {HANDLE_STOP_Y - h_stop * math.sin(ha):.1f} thick at the top")
print(f"file: stop Y {file_stop_y:.2f}, tip Y {tip_y:.2f} (body edge {L}), supported {(BACK_Y - file_stop_y) / math.cos(fa):.1f} mm")
for t in (1.5, 3.0, 4.0):
    top = FILE_FLOOR_Z + FILE_LEN * math.sin(fa) + t * math.cos(fa)
    print(f"  top of a {FILE_LEN:.0f} mm file whose upper end is {t} mm thick: {top:.2f}")
h_top = HANDLE_FLOOR_Z + HANDLE_LEN * math.sin(ha) + HANDLE_DIA * math.cos(ha)
h_tip = HANDLE_STOP_Y + HANDLE_LEN * math.cos(ha)
print(f"handle: top {h_top:.2f}, tip Y {h_tip:.2f}, supported {(BACK_Y - HANDLE_STOP_Y) / math.cos(ha):.1f} mm")
assert max(bb.ZMax, tb.ZMax) <= MAX_HEIGHT, "over the drawer clearance"
assert tb.YMax <= L and tb.YMin >= 0 and tb.XMin >= 0 and tb.XMax <= W, "tools leave the footprint"
assert clash < 0.01, "reference tools intersect the holder"

# ----------------------------------------------------------------- output
doc = App.newDocument("NeedleFileHolder")
obj = doc.addObject("Part::Feature", "FileHolder")
obj.Shape = body
for label, shape in (("Ref_Files", ref_files), ("Ref_Handle", ref_handle)):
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
