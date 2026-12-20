"""Gridfinity holders for four everyday tools, measured from photos on the mat.

    flatpak run --command=FreeCADCmd org.freecad.FreeCAD build_holders.py

Every holder uses the same axes: X = left-right, Y = front-to-back, Z = up.
Sizes read off the photos carry a few percent of uncertainty, because a thick
object photographed from close range looks bigger than it is. The pockets are
cut with that slack included.
"""

import math
import os

import FreeCAD as App
import MeshPart
import Part
from FreeCAD import Vector as V

OUT = os.path.dirname(os.path.abspath(__file__))

PITCH = 42.0
CLEARANCE = 0.25
FOOT_H = 4.75
BASE_TOP = 7.0
CORNER_R = 3.75
MAX_HEIGHT = 95.0
Z_LOW = FOOT_H + 0.15  # blocks start inside the base plate so the fuse is clean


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


def prism(x0, y0, x1, y1, r, z0, z1):
    return Part.Face(rounded_rect(x0, y0, x1, y1, r, z0)).extrude(V(0, 0, z1 - z0))


def size(units):
    return units * PITCH - 2 * CLEARANCE


def base(units_x, units_y):
    def ring(cx, cy, s, r, z):
        return rounded_rect(cx - s / 2, cy - s / 2, cx + s / 2, cy + s / 2, r, z)

    feet = []
    for i in range(units_x):
        for j in range(units_y):
            cx, cy = PITCH * i + PITCH / 2 - CLEARANCE, PITCH * j + PITCH / 2 - CLEARANCE
            feet.append(Part.makeLoft(
                [ring(cx, cy, 35.6, 0.8, 0), ring(cx, cy, 37.2, 1.6, 0.8),
                 ring(cx, cy, 37.2, 1.6, 2.6), ring(cx, cy, 41.5, 3.75, FOOT_H)],
                True, True,
            ))
    plate = prism(0, 0, size(units_x), size(units_y), CORNER_R, FOOT_H, BASE_TOP)
    return plate.fuse(feet)


def along_x(x0, x1, yz):
    pts = [V(x0, y, z) for y, z in yz]
    return Part.Face(Part.makePolygon(pts + [pts[0]])).extrude(V(x1 - x0, 0, 0))


def on_ramp(shape, angle_deg, y, z):
    """Local +Y becomes the ramp direction, local +Z the ramp normal."""
    shape.rotate(V(0, 0, 0), V(1, 0, 0), angle_deg)
    shape.translate(V(0, y, z))
    return shape


def mirrored_outline(cx, half_widths, z0, z1):
    """Prism of an outline given as (y, half-width) pairs, symmetric about cx."""
    right = [V(cx + hw, y, z0) for y, hw in half_widths]
    left = [V(cx - hw, y, z0) for y, hw in reversed(half_widths)]
    pts = right + left
    return Part.Face(Part.makePolygon(pts + [pts[0]])).extrude(V(0, 0, z1 - z0))


# ----------------------------------------------------------------------- knife
def knife():
    """Husky folding utility knife standing on end in a 1x1."""
    # Closed: about 85 long, 34 wide, 8 thick, 14 with the clip.
    length, width, thick = 85.0, 34.0, 8.0
    w = size(1)
    cx = cy = w / 2
    pocket_x, pocket_y, floor, depth, wall_y, flare = 37.0, 17.0, 6.0, 40.0, 4.0, 1.0
    top = floor + depth
    hx, hy = pocket_x / 2, pocket_y / 2
    block = prism(0, cy - hy - wall_y, w, cy + hy + wall_y, 3.0, Z_LOW, top)
    pocket = prism(cx - hx, cy - hy, cx + hx, cy + hy, 1.5, floor, top + 1)
    lead_in = Part.makeLoft([
        rounded_rect(cx - hx, cy - hy, cx + hx, cy + hy, 1.5, top - flare),
        rounded_rect(cx - hx - flare, cy - hy - flare, cx + hx + flare, cy + hy + flare, 1.5 + flare, top + 0.01),
    ], True, True)
    body = base(1, 1).fuse(block).cut([pocket, lead_in]).removeSplitter()

    handle = Part.makeBox(width, thick, length, V(cx - width / 2, cy - thick / 2, floor))
    clip = Part.makeBox(12, 1.0, 45, V(cx - 6, cy + thick / 2 + 2.5, floor + 14))
    return body, {"Ref_Dark": handle, "Ref_Steel": clip}


# ------------------------------------------------------------------- Skeletool
# Leatherman Skeletool CX, closed: about 103 long, 32 wide, 13.4 thick, 18.3
# across the pivot bolts, with a pocket clip on one face. Both holders are 1 unit
# wide and 2 deep: the low end of the tool is at the front and it leans back.
SKELETOOL = dict(length=103.0, width=32.0, thick=13.4, bolts=18.3, bolt_r=5.5, corner_r=6.0)


def ramp_and_wall(x0, x1, angle, stop_y, floor_z, land_depth, wall_z, back_y):
    """Wedge whose land is land_depth above the ramp floor, plus a level front wall."""
    a = math.radians(angle)
    land_y, land_z = stop_y - land_depth * math.sin(a), floor_z + land_depth * math.cos(a)
    z_at = lambda y: land_z + (y - land_y) * math.tan(a)
    y_meet = land_y + (wall_z - land_z) / math.tan(a)
    if z_at(0) > Z_LOW:
        front = [(0, Z_LOW), (0, z_at(0))]
    else:  # a steep land reaches the base before it reaches the front edge
        front = [(land_y + (Z_LOW - land_z) / math.tan(a), Z_LOW)]
    ramp = along_x(x0, x1, front + [(back_y, z_at(back_y)), (back_y, Z_LOW)])
    wall = along_x(x0, x1, [(0, Z_LOW), (0, wall_z), (y_meet, wall_z), (y_meet, Z_LOW)])
    return ramp.fuse(wall)


def leatherman_on_edge():
    """Resting on its long edge, slanted. This is what fits 1x2, but it is tall."""
    t = SKELETOOL
    angle, slot_w, wall, stop_y, floor_z, land_depth = 55.0, 21.0, 4.0, 25.2, 4.0, 12.0
    a = math.radians(angle)
    w, d = size(1), size(2)
    cx = w / 2
    wall_z = floor_z + (stop_y - 2.0) / math.tan(a)  # where the leaning stop face is still 2 mm thick
    back_y = stop_y + 50 * math.cos(a)
    block = ramp_and_wall(cx - slot_w / 2 - wall, cx + slot_w / 2 + wall, angle, stop_y, floor_z, land_depth, wall_z, back_y)
    channel = on_ramp(Part.makeBox(slot_w, 200, 80, V(cx - slot_w / 2, 0, 0)), angle, stop_y, floor_z)
    body = base(1, 2).fuse(block).cut(channel).removeSplitter()

    # Outline in the slant plane: Y is along the tool, Z is across its width.
    r, L, W = t["corner_r"], t["length"], t["width"]
    k = r * (1 - math.sqrt(0.5))
    P = lambda y, z: V(cx - t["thick"] / 2, y, z)
    corners = [(P(r, 0), P(L - r, 0)), (P(L, r), P(L, W - r)), (P(L - r, W), P(r, W)), (P(0, W - r), P(0, r))]
    mids = [P(L - k, k), P(L - k, W - k), P(k, W - k), P(k, k)]
    edges = []
    for i, (p, q) in enumerate(corners):
        edges += [Part.makeLine(p, q), Part.Arc(q, mids[i], corners[(i + 1) % 4][0]).toShape()]
    steel = Part.Face(Part.Wire(edges)).extrude(V(t["thick"], 0, 0)).fuse(
        Part.makeCylinder(t["bolt_r"], t["bolts"], V(cx - t["bolts"] / 2, 9, W / 2), V(1, 0, 0))
    )
    clip = Part.makeBox(1.0, 62, 7, V(cx + t["thick"] / 2 + 3.5, 30, W - 10))
    return body, {"Ref_Dark": on_ramp(steel, angle, stop_y, floor_z), "Ref_Steel": on_ramp(clip, angle, stop_y, floor_z)}


def leatherman_on_face():
    """Lying on its face on a ramp, clip up. Fits 1x2 and stays under the drawer limit."""
    t = SKELETOOL
    angle, pocket_w, floor_z, land_depth, stop_h = 49.0, 34.0, 5.5, 8.0, 16.0
    a = math.radians(angle)
    w, d = size(1), size(2)
    cx = w / 2
    stop_y = 1.5 + stop_h * math.sin(a)
    wall_z = floor_z + stop_h * math.cos(a)
    back_y = PITCH - CLEARANCE + 0.75 * PITCH + 0.25  # ramp covers three quarters of the back square
    block = ramp_and_wall(0, w, angle, stop_y, floor_z, land_depth, wall_z, back_y).common(prism(0, 0, w, d, CORNER_R, 0, 200))
    pocket = on_ramp(Part.makeBox(pocket_w, 200, 80, V(cx - pocket_w / 2, 0, 0)), angle, stop_y, floor_z)
    body = base(1, 2).fuse(block).cut(pocket).removeSplitter()

    proud = (t["bolts"] - t["thick"]) / 2  # the pivot bolt heads stand proud of each face
    steel = Part.makeBox(t["width"], t["length"], t["thick"], V(cx - t["width"] / 2, 0, proud)).fuse(
        Part.makeCylinder(t["bolt_r"], t["bolts"], V(cx, 9, 0), V(0, 0, 1))
    )
    clip = Part.makeBox(7, 62, 1.0, V(cx + 4, 30, proud + t["thick"] + 3.5))
    return body, {"Ref_Dark": on_ramp(steel, angle, stop_y, floor_z), "Ref_Steel": on_ramp(clip, angle, stop_y, floor_z)}


# ---------------------------------------------------------------- monocle case
def monocle():
    # Leather case: about 65 wide, 65 tall, 26 thick, rounded bottom, with a stud about 3 below it.
    case_r, case_h, case_t = 32.5, 65.0, 26.0
    w, d = size(2), size(1)
    cx, cy = w / 2, d / 2
    pocket_r, pocket_t, lowest, depth = case_r + 3.0, 31.0, 11.0, 32.0
    top = lowest + depth
    zc = lowest + pocket_r
    block = prism(0, 0, w, d, CORNER_R, Z_LOW, top)
    pocket = Part.makeCylinder(pocket_r, pocket_t, V(cx, cy - pocket_t / 2, zc), V(0, 1, 0))
    stud_relief = Part.makeBox(14, pocket_t, 12, V(cx - 7, cy - pocket_t / 2, lowest - 3.5))
    body = base(2, 1).fuse(block).cut([pocket, stud_relief]).removeSplitter()

    z_case = lowest + case_r
    case = Part.makeCylinder(case_r, case_t, V(cx, cy - case_t / 2, z_case), V(0, 1, 0)).common(
        Part.makeBox(2 * case_r, case_t, case_r, V(cx - case_r, cy - case_t / 2, lowest))
    ).fuse(Part.makeBox(2 * case_r, case_t, case_h - case_r, V(cx - case_r, cy - case_t / 2, z_case)))
    stud = Part.makeCylinder(2.5, 3.0, V(cx, cy - 6, lowest - 3.0), V(0, 0, 1))
    return body, {"Ref_Leather": case.removeSplitter(), "Ref_Steel": stud}


# --------------------------------------------------------------------- cutters
# Flush cutters traced from the cap-on photo as (distance from the cap tip, offset from
# the centreline). The top of the tool sits nearer the camera than the mat, hence the scale.
CUTTER_SCALE = 0.97
CUTTER_PIVOT = 26.6 * CUTTER_SCALE
CUTTER_OUTER = [(42.0, 11.0), (45.8, 13.9), (55.8, 16.0), (65.8, 18.6), (75.8, 20.75), (85.8, 23.2),
                (95.8, 24.9), (105.8, 26.2), (115.8, 27.0), (125.8, 27.35), (135.8, 26.65), (138.6, 23.6)]
CUTTER_INNER = [(135.8, 20.4), (125.8, 17.7), (115.8, 15.7), (105.8, 13.95), (95.8, 12.1), (85.8, 10.1),
                (75.8, 8.1), (65.8, 5.8), (55.8, 4.0), (50.8, 3.0), (44.0, 5.0)]
CUTTER_THICK = 12.6
CAP_THICK = 10.0
JAW_REACH = 20.4  # bare jaw tips below the pivot; the cap tip is CUTTER_PIVOT below it


def cutter_handle(points, opening_deg, drop):
    """One handle swung open about the pivot, with the tool slid `drop` down the ramp."""
    d = math.radians(opening_deg)
    out = []
    for s, h in points:
        ds, h = s * CUTTER_SCALE - CUTTER_PIVOT, h * CUTTER_SCALE
        out.append((CUTTER_PIVOT + ds * math.cos(d) - h * math.sin(d) - drop, ds * math.sin(d) + h * math.cos(d)))
    return out


def cutters():
    """Ramp with full-height walls and a hood over the tip, sized for the handles sprung open."""
    angle, stop_y, floor_z = 32.0, 10.0, 8.0
    wall_h, wall_min, wall_end = 14.0, 4.0, 95.0  # walls stop 95 up the ramp; the handles overhang
    hood_len, hood_t, clear = 29.0, 1.0, 0.5  # hood ends just short of the cap's end, flush with the wall tops
    a = math.radians(angle)
    w, d = size(2), size(3)
    cx = w / 2

    def at(s, n):
        return stop_y + s * math.cos(a) - n * math.sin(a), floor_z + s * math.sin(a) + n * math.cos(a)

    # Without the cap the tool slides down until the bare jaw tips reach the stop.
    drop = CUTTER_PIVOT - JAW_REACH
    # Widest opening that keeps the handle ends inside the footprint.
    limit = cx - 0.75
    opening = max(o / 20 for o in range(0, 400) if max(h for _, h in cutter_handle(CUTTER_OUTER, o / 20, drop)) <= limit)

    swung = cutter_handle(CUTTER_OUTER[:-1], opening, drop)
    outline = [(0, 5.7), (19, 11.1), (30, 11.1)] + [(s, h + clear) for s, h in swung]
    (s0, h0), (s1, h1) = outline[-2], outline[-1]
    outline.append((170, h1 + (h1 - h0) / (s1 - s0) * (170 - s1)))

    def half_width(s):
        for (sa, ha), (sb, hb) in zip(outline, outline[1:]):
            if s <= sb:
                return ha + (hb - ha) * (max(s, sa) - sa) / (sb - sa)
        return outline[-1][1]

    assert cx - half_width(wall_end) >= 3.5, "cutters: side wall too thin at the back"

    top0, top1, back = at(0, wall_h), at(wall_end, wall_h), at(wall_end, 0)
    profile = [(0, Z_LOW), (0, top0[1]), top0, top1, back, (back[0], Z_LOW)]
    # Vertical outer faces that leave at least wall_min beside the pocket at the top of the wall.
    lean = wall_h * math.sin(a)
    plan = [(-1.0, 16.0)] + [(stop_y + s * math.cos(a) - lean, max(16.0, h + wall_min)) for s, h in outline]
    block = along_x(0, w, profile).common(mirrored_outline(cx, plan, 0, 200)).common(prism(0, 0, w, d, CORNER_R, 0, 200))

    pocket = mirrored_outline(cx, outline, 0, 80).cut(Part.makeBox(w, hood_len + 20, 80, V(0, -20, wall_h - hood_t)))
    body = base(2, 3).fuse(block).cut(on_ramp(pocket, angle, stop_y, floor_z)).removeSplitter()

    def solid(points, sign, thick):
        pts = [V(cx + sign * h, s, 0) for s, h in points]
        return Part.Face(Part.makePolygon(pts + [pts[0]])).extrude(V(0, 0, thick))

    def tool(opening_deg, slid):
        handle = cutter_handle(CUTTER_OUTER + CUTTER_INNER, opening_deg, slid)
        head = [(CUTTER_PIVOT - slid - 4, 0), (CUTTER_PIVOT - slid - 4, 9.5), (CUTTER_PIVOT - slid + 22, 10.0), (CUTTER_PIVOT - slid + 22, 0)]
        parts = [solid(handle, sign, CUTTER_THICK) for sign in (1, -1)] + [solid(head, sign, 6.0) for sign in (1, -1)]
        return parts[0].fuse(parts[1:])

    cap = mirrored_outline(cx, [(0, 2.4), (17.7, 9.5), (30.6, 9.5)], 0, CAP_THICK)
    jaw = [(CUTTER_PIVOT - drop - 2, 1.5), (CUTTER_PIVOT - drop - 2, 8.0), (0.3, 4.2), (0.3, 3.0)]
    open_tool = tool(opening, drop).fuse([solid(jaw, sign, 5.0) for sign in (1, -1)])
    print(f"  cutters: handles can open {opening:.1f} deg each; pocket {2 * half_width(wall_end):.1f} wide at the back of the walls, "
          f"wall there {cx - half_width(wall_end):.1f}")
    return body, {
        "Ref_Clear": on_ramp(cap, angle, stop_y, floor_z),
        "Ref_Dark": on_ramp(tool(0, 0), angle, stop_y, floor_z),
        "Open_Dark": on_ramp(open_tool, angle, stop_y, floor_z),
    }


HOLDERS = {
    "knife_holder_1x1": knife,
    "leatherman_holder_1x2_on_edge": leatherman_on_edge,
    "leatherman_holder_1x2_on_face": leatherman_on_face,
    "monocle_case_holder_2x1": monocle,
    "cutters_holder_3x2": cutters,
}
TALLER_THAN_DRAWER = {"leatherman_holder_1x2_on_edge"}  # built for comparison; cannot meet the limit

for name, build in HOLDERS.items():
    body, refs = build()
    assert body.isValid(), f"{name}: body is not a valid shape"
    assert len(body.Solids) == 1, f"{name}: expected one solid, got {len(body.Solids)}"
    tools = Part.makeCompound(list(refs.values()))
    bb, tb = body.BoundBox, tools.BoundBox
    clash = body.common(tools).Volume
    print(f"{name}: body {bb.XLength:.1f} x {bb.YLength:.1f} x {bb.ZLength:.1f}, {body.Volume / 1000:.0f} cm3; "
          f"tool top Z {tb.ZMax:.1f}, tool Y {tb.YMin:.1f}..{tb.YMax:.1f}, X {tb.XMin:.1f}..{tb.XMax:.1f}; "
          f"interference {clash:.3f} mm3")
    if name in TALLER_THAN_DRAWER:
        print(f"  note: {max(bb.ZMax, tb.ZMax):.1f} mm tall, over the {MAX_HEIGHT:.0f} mm drawer clearance")
    else:
        assert max(bb.ZMax, tb.ZMax) <= MAX_HEIGHT, f"{name}: over the drawer clearance"
    assert tb.XMin >= 0 and tb.XMax <= bb.XMax and tb.YMin >= 0 and tb.YMax <= bb.YMax, f"{name}: tool leaves the footprint"
    assert clash < 0.01, f"{name}: reference tool intersects the holder"

    doc = App.newDocument(name)
    doc.addObject("Part::Feature", "Holder").Shape = body
    for label, shape in refs.items():
        doc.addObject("Part::Feature", label).Shape = shape
    doc.recompute()
    doc.saveAs(os.path.join(OUT, name + ".FCStd"))

    mesh = MeshPart.meshFromShape(Shape=body, LinearDeflection=0.02, AngularDeflection=0.2, Relative=False)
    assert mesh.isSolid() and not mesh.hasNonManifolds(), f"{name}: mesh is not watertight"
    mesh.write(os.path.join(OUT, name + ".3mf"))
    print(f"  mesh {mesh.CountFacets} facets, watertight, self-intersecting={mesh.hasSelfIntersections()}")
print("saved")
