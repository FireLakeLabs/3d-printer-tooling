"""Draw the three baseplate variants' first cell and magnet pockets to scale.

    python3 -I workspace/projects/gridfinity/drawers/compare_variants.py

Standard library only. Cuts each mesh about 1.5 mm above the bottom, through the
magnet pockets, and writes views/variants.svg.
"""
import math
import os
import re
import zipfile

HERE = os.path.dirname(os.path.abspath(__file__))
P = "gridfinity-baseplate-7.5x9-magnets-padded"
VARIANTS = [
    ("Original", f"{P}/{P}_A1.3mf", "6 split pieces + 3 rails", "#1f4e79"),
    ("6.4", f"{P}-6.4/{P}_A1.3mf", "6 split pieces + 3 rails", "#b35900"),
    ("Larger-hole", f"{P}-bigholes/{P}_body.3mf", "1 piece, 315 × 381 mm + 3 rails", "#2e7d32"),
]
ZCUT, CELL = 1.515, 42.0  # between the pocket's vertex rings


def first_cell(path):
    txt = zipfile.ZipFile(os.path.join(HERE, path)).read("3D/3dmodel.model").decode()
    V = [tuple(map(float, m)) for m in re.findall(r'<vertex x="([^"]+)" y="([^"]+)" z="([^"]+)"', txt)]
    x0, y0 = min(v[0] for v in V), min(v[1] for v in V)
    segs = []
    for m in re.finditer(r'<triangle v1="(\d+)" v2="(\d+)" v3="(\d+)"', txt):
        T = [V[int(i)] for i in m.groups()]
        if min(p[0] for p in T) > x0 + CELL + 1 or min(p[1] for p in T) > y0 + CELL + 1:
            continue
        pts = []
        for i in range(3):
            p, q = T[i], T[(i + 1) % 3]
            if (p[2] - ZCUT) * (q[2] - ZCUT) < 0:
                t = (ZCUT - p[2]) / (q[2] - p[2])
                pts.append((p[0] + t * (q[0] - p[0]) - x0, p[1] + t * (q[1] - p[1]) - y0))
        if len(pts) == 2:
            segs.append(pts)
    # pocket nearest the cell corner, centred 8 mm in from both edges
    hole = [s for s in segs if all(math.hypot(p[0] - 8, p[1] - 8) < 4 for p in s)]
    r = [math.hypot(p[0] - 8, p[1] - 8) for s in hole for p in s if math.hypot(p[0] - 8, p[1] - 8) > 2]
    return segs, hole, 2 * max(r), 2 * min(r)


S, ZS, pad = 6.0, 30.0, 30
colw = 46 * S + pad
out, font = [], 'font-family="sans-serif"'
for n, (name, path, pieces, col) in enumerate(VARIANTS):
    segs, hole, dia, rib = first_cell(path)
    cx = 8.0
    print(name, "pocket diameter", round(dia, 2), "across ribs", round(rib, 2))
    ox, oy = pad + n * colw, 70
    out.append(f'<text x="{ox}" y="30" font-size="18" font-weight="bold" {font} fill="{col}">{name}</text>')
    out.append(f'<text x="{ox}" y="50" font-size="13" {font}>{pieces}</text>')
    d = " ".join(f"M{ox + p[0] * S:.1f},{oy + (44 - p[1]) * S:.1f}L{ox + q[0] * S:.1f},{oy + (44 - q[1]) * S:.1f}"
                 for p, q in segs if max(p[0], q[0]) <= 44 and max(p[1], q[1]) <= 44)
    out.append(f'<path d="{d}" stroke="{col}" stroke-width="1.3" fill="none"/>')
    out.append(f'<text x="{ox}" y="{oy + 46 * S + 4}" font-size="12" {font} fill="#555">Corner cell, cut through the four magnet pockets</text>')
    # enlarged pocket with a 6 mm magnet for scale
    zx, zy = ox + 22 * S, oy + 46 * S + 40 + 4 * ZS
    out.append(f'<circle cx="{zx}" cy="{zy}" r="{3 * ZS}" fill="#d9d9d9"/>')
    d = " ".join(f"M{zx + (p[0] - cx) * ZS:.1f},{zy - (p[1] - cx) * ZS:.1f}L{zx + (q[0] - cx) * ZS:.1f},{zy - (q[1] - cx) * ZS:.1f}" for p, q in hole)
    out.append(f'<path d="{d}" stroke="{col}" stroke-width="2.5" fill="none"/>')
    out.append(f'<text x="{zx}" y="{zy + 5}" font-size="13" {font} text-anchor="middle" fill="#444">6 mm magnet</text>')
    out.append(f'<text x="{zx}" y="{zy + 4 * ZS + 22}" font-size="16" {font} text-anchor="middle" fill="{col}">pocket {dia:.1f} mm, {rib:.1f} mm across the ribs</text>')
W, H = pad + 3 * colw, 70 + 46 * S + 40 + 8 * ZS + 50
svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W:.0f}" height="{H:.0f}" viewBox="0 0 {W:.0f} {H:.0f}">'
       f'<rect width="100%" height="100%" fill="white"/>{"".join(out)}</svg>')
open(os.path.join(HERE, "views", "variants.svg"), "w").write(svg)
