"""Measure the coupon features in every sliced variant. Fails if a variant is missing."""
import math, re
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

H = Path(__file__).resolve().parents[4] / 'workspace/scratch/design-rules-slices'
NAMES = ['default', 'thinwall', 'arachne', 'partial', 'sacrificial', 'tree', 'tree_mbl10', 'h028', 'h012']
WIDTHS = [0.2, 0.3, 0.35, 0.4, 0.45, 0.5, 0.6, 0.85]
FILAMENT = math.pi * (1.75 / 2) ** 2
BORE_R = 4.5                        # modelled counterbore radius. The through hole is 4.5 across


def load(path):
    """Extrusions per layer top: x0, y0, x1, y1, type, filament mm. Arc fitting must be off."""
    x = y = e0 = 0; kind = ''; rel = True; layers = {}; z = None
    for line in open(path, errors='replace'):
        if line.startswith(';TYPE:'): kind = line[6:].strip()
        elif line.startswith(';Z:'): z = round(float(line[3:]), 3)
        elif line.startswith('M82'): rel = False
        elif line.startswith('M83'): rel = True
        elif line.startswith('G92') and 'E' in line: e0 = 0
        elif line.startswith(('G1 ', 'G0 ')):
            d = {k: float(v) for k, v in re.findall(r'([XYZE])(-?\d*\.?\d+)', line.split(';')[0])}
            nx, ny, e = d.get('X', x), d.get('Y', y), d.get('E')
            if e is not None:
                de = e if rel else e - e0; e0 = e
                if de > 0 and (nx != x or ny != y) and z is not None:
                    layers.setdefault(z, []).append((x, y, nx, ny, kind, de))
            x, y = nx, ny
        elif line.startswith(('G2 ', 'G3 ')):
            d = {k: float(v) for k, v in re.findall(r'([XYE])(-?\d*\.?\d+)', line.split(';')[0])}
            assert d.get('E', 0) <= 0 or 'E' not in d, 'extruding arc found'
            x, y = d.get('X', x), d.get('Y', y)
    return layers


def to_model(layers, name):
    """Undo the slicer's placement. The counterbore blocks are the only features on the top layer."""
    zs = sorted(layers)
    walls = [s for s in layers[zs[1]] if 'wall' in s[4].lower()]
    X = [v for s in walls for v in (s[0], s[2])]; Y = [v for s in walls for v in (s[1], s[3])]
    gx, gy = (min(X) + max(X)) / 2, (min(Y) + max(Y)) / 2
    fits = []
    for f in (lambda x, y: (x - gx + 50, y - gy + 15), lambda x, y: (gx - x + 50, gy - y + 15),
              lambda x, y: (y - gy + 50, gx - x + 15), lambda x, y: (gy - y + 50, x - gx + 15)):
        t = [f(*s[i:i + 2]) for s in layers[zs[-1]] for i in (0, 2)]
        if all(4.9 < p[0] < 71.1 and -30.1 < p[1] < -13.9 for p in t): fits.append(f)
    assert len(fits) == 1, f'{name}: cannot tell how the part was placed'
    f = fits[0]
    return {z: [(*f(a, b), *f(c, d), k, e) for a, b, c, d, k, e in v] for z, v in layers.items()}


def points(s, step=0.05):
    """Points along a move, each with its share of length and filament."""
    length = math.hypot(s[2] - s[0], s[3] - s[1]); n = max(1, int(length / step))
    for i in range(n):
        u = (i + .5) / n
        yield s[0] + u * (s[2] - s[0]), s[1] + u * (s[3] - s[1]), length / n, s[5] / n


def strip(layer, x, half, y0, y1):
    """Path length and plastic volume inside a box round one fin or wall."""
    hits = [(l, e) for s in layer for px, py, l, e in points(s) if abs(px - x) <= half and y0 <= py <= y1]
    return sum(l for l, _ in hits), sum(e for _, e in hits) * FILAMENT


def measure(tag):
    """Report one variant as text, or None when it was not sliced."""
    path = H / tag / 'plate_1.gcode'
    if not path.exists(): return None
    T = to_model(load(path), tag); zs = sorted(T)
    z = min(zs, key=lambda v: abs(v - 3.5)); h = round(z - zs[zs.index(z) - 1], 3)
    fins = [strip(T[z], 10 + i * 9, 1, 38.4, 39.7)[0] for i in range(8)]
    walls = [strip(T[z], 10 + i * 9, 1, 19, 33) for i in range(8)]
    out = [f'== {tag}  z {z}, layer {h}', f'  drawn width        {WIDTHS}',
           f'  fin path mm        {[round(v, 1) for v in fins]}',
           f'  wall path mm       {[round(v, 1) for v, _ in walls]}',
           f'  wall plastic/drawn {[round(v / (w * 12 * h), 2) for (_, v), w in zip(walls, WIDTHS)]}']
    for i, kind in enumerate(['plain', 'step', 'sac']):
        cx, cy = 13 + i * 25, -22; row = []; inside = 0
        for zz in (v for v in zs if v < 4.9):
            near = [(math.hypot(px - cx, py - cy), s[4], l) for s in T[zz] for px, py, l, _ in points(s, 0.1)
                    if abs(px - cx) < 5 and abs(py - cy) < 5]
            if zz < 3.9: inside += sum(l for r, k, l in near if 'upport' in k and r < BORE_R)
            if zz > 4.06:
                model = [r for r, k, _ in near if 'upport' not in k]
                dia = max(0, 2 * (min(model) - 0.21)) if model else 2 * BORE_R  # less half a 0.42 mm bead
                row.append(f'{zz}: {dia:.1f}' + (' bridge' if any('ridge' in k for r, k, _ in near if r < BORE_R) else ''))
        out.append(f'  {kind:5} open dia by layer top: {"; ".join(row)} | support in bore {inside:.0f} mm')
    return '\n'.join(out)


def main():
    tags = [f'{p}-{n}' for p in ('sm', 'oo') for n in NAMES]
    with ProcessPoolExecutor(4) as pool: reports = dict(zip(tags, pool.map(measure, tags)))
    for text in filter(None, reports.values()): print(text)
    missing = [t for t, text in reports.items() if text is None]
    print(f'{len(tags) - len(missing)} of {len(tags)} variants measured')
    if missing: raise SystemExit('MISSING: ' + ', '.join(missing))


if __name__ == '__main__':
    main()
