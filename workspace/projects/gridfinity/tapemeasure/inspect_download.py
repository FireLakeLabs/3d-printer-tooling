"""Check the downloaded MakerWorld 785596 project and draw its sections.

    python3 -I workspace/projects/gridfinity/tapemeasure/inspect_download.py \
        "workspace/library/downloads/fatmax-16-tape/makerworld-785596/Tape+Measure+Gridfinity.3mf"

Standard library only. Reads the mesh straight from the 3MF archive, prints
bounds, integrity, flat levels and magnet holes, and writes views/sections.svg.
Z is reported from the bottom of the feet.
"""
import collections
import math
import os
import re
import sys
import zipfile

src = sys.argv[1]
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "views", "sections.svg")
txt = zipfile.ZipFile(src).read("3D/Objects/object_2.model").decode()
V = [tuple(map(float, m)) for m in re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"', txt)]
F = [tuple(map(int, m)) for m in re.findall(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"', txt)]
zb = min(v[2] for v in V)
V = [(x, y, z - zb) for x, y, z in V]
mn = [min(v[i] for v in V) for i in range(3)]
mx = [max(v[i] for v in V) for i in range(3)]
print("faces", len(F), "size", [round(mx[i] - mn[i], 2) for i in range(3)])

edges = collections.Counter()
for a, b, c in F:
    for e in ((a, b), (b, c), (c, a)):
        edges[e] += 1
print("open or non-manifold edges", sum(1 for (a, b), n in edges.items() if n != 1 or edges.get((b, a), 0) != 1))

parent = list(range(len(V)))
def find(i):
    while parent[i] != i:
        parent[i] = parent[parent[i]]
        i = parent[i]
    return i
vol = 0.0
flats = collections.defaultdict(float)
for a, b, c in F:
    parent[find(a)] = find(b)
    parent[find(b)] = find(c)
    A, B, C = V[a], V[b], V[c]
    vol += (A[0] * (B[1] * C[2] - B[2] * C[1]) - A[1] * (B[0] * C[2] - B[2] * C[0]) + A[2] * (B[0] * C[1] - B[1] * C[0])) / 6
    if abs(A[2] - B[2]) < 1e-4 and abs(A[2] - C[2]) < 1e-4:
        nz = (B[0] - A[0]) * (C[1] - A[1]) - (B[1] - A[1]) * (C[0] - A[0])
        flats[(round(A[2], 2), "up" if nz > 0 else "down")] += abs(nz) / 2
print("shells", len({find(i) for i in range(len(V))}), "volume cm3", round(vol / 1000, 1))
for (z, d), a in sorted(flats.items()):
    if a > 3:
        print(f"  flat z={z:5.2f} {d:4s} area {a:7.1f} mm2")

# magnet holes: connected down-facing patches 2 mm above the feet
T = [f for f in F if all(abs(V[i][2] - 2.0) < 1e-3 for i in f)]
grp = {}
def gfind(i):
    grp.setdefault(i, i)
    while grp[i] != i:
        grp[i] = grp[grp[i]]
        i = grp[i]
    return i
for a, b, c in T:
    grp[gfind(a)] = gfind(b)
    grp[gfind(b)] = gfind(c)
holes = collections.defaultdict(list)
for f in T:
    holes[gfind(f[0])] += [V[i] for i in f]
dia = {round(max(p[0] for p in h) - min(p[0] for p in h), 2) for h in holes.values()}
ctr = sorted({round(abs((max(p[0] for p in h) + min(p[0] for p in h)) / 2), 2) for h in holes.values()})
print("magnet holes", len(holes), "diameter", dia, "centres at +/-", ctr)


def cut(axis, val):
    """Segments where the mesh crosses the plane axis=val, in the other two axes."""
    o = [i for i in range(3) if i != axis]
    segs = []
    for f in F:
        P = [V[i] for i in f]
        pts = []
        for i in range(3):
            p, q = P[i], P[(i + 1) % 3]
            if (p[axis] - val) * (q[axis] - val) < 0:
                t = (val - p[axis]) / (q[axis] - p[axis])
                pts.append((p[o[0]] + t * (q[o[0]] - p[o[0]]), p[o[1]] + t * (q[o[1]] - p[o[1]])))
        if len(pts) == 2:
            segs.append(pts)
    return segs


S = 4.0  # px per mm
panels = [
    ("Plan section 12 mm above the feet", cut(2, 12.0), False),
    ("Section across the clip cutouts (X-Z at Y = 0)", cut(1, 0.013), True),
    ("Section along the tape (Y-Z at X = 0)", cut(0, 0.013), True),
    ("Section through a magnet row (X-Z at Y = 8.25)", cut(1, 8.25), True),
]
W, pad, y0 = 100 * S, 40, 30
parts, y = [], y0
for title, segs, vertical in panels:
    h = (45 if vertical else 90) * S
    ox, oy = pad + 50 * S, (y + 20 + h - 2 * S) if vertical else (y + 20 + h / 2)
    parts.append(f'<text x="{pad}" y="{y + 12}" font-size="14" font-family="sans-serif">{title}</text>')
    d = " ".join(f"M{ox + p[0] * S:.1f},{oy - p[1] * S:.1f}L{ox + q[0] * S:.1f},{oy - q[1] * S:.1f}" for p, q in segs)
    parts.append(f'<path d="{d}" stroke="#1f4e79" stroke-width="1.4" fill="none"/>')
    if vertical:
        for zz in (0, 7, 35, 39.65):
            parts.append(f'<line x1="{ox - 47 * S}" x2="{ox + 47 * S}" y1="{oy - zz * S}" y2="{oy - zz * S}" stroke="#bbb" stroke-dasharray="4 4"/>')
            parts.append(f'<text x="{ox + 47.5 * S}" y="{oy - zz * S + 4}" font-size="11" font-family="sans-serif" fill="#555">{zz:g}</text>')
    y += h + 50
svg = f'<svg xmlns="http://www.w3.org/2000/svg" width="{W + 2 * pad + 20:.0f}" height="{y:.0f}" viewBox="0 0 {W + 2 * pad + 20:.0f} {y:.0f}"><rect width="100%" height="100%" fill="white"/>' + "".join(parts) + "</svg>"
open(out, "w").write(svg)
print("wrote", out)
