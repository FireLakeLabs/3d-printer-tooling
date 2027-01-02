"""List the undersides of an STL or 3MF that may need support, as placed in the file."""

import argparse
from collections import Counter, defaultdict
import math
from pathlib import Path

import meshes

CEILING = 85  # Degrees from vertical. Above this an underside has to bridge.
BED = 0.3     # Surfaces this close to the lowest point count as resting on the bed.


def patches(placed, steepest):
    """Group neighbouring undersides and measure each group."""
    low = placed.bounds()[2][0]
    points = placed.vertices
    faces, parent = [], {}

    def root(x):
        while parent.setdefault(x, x) != x:
            parent[x] = x = parent[parent[x]]
        return x

    for triangle in placed.triangles:
        corners = [points[i] for i in triangle]
        found = meshes.normal(*corners)
        if not found or found[0][2] >= 0 or max(p[2] for p in corners) - low <= BED:
            continue
        slope = math.degrees(math.asin(min(1, -found[0][2])))
        if slope <= steepest + 1:  # A nominal 45 degree chamfer is not a finding.
            continue
        kind = "ceiling" if slope >= CEILING else "slope"
        keys = [(kind, *(round(v, 3) for v in p)) for p in corners]
        for key in keys[1:]:
            parent[root(key)] = root(keys[0])
        faces.append((keys[0], slope, found[1], corners))
    groups = defaultdict(list)
    for key, *face in faces:
        groups[root(key)].append(face)
    for key, group in groups.items():
        spread = [[p[i] for face in group for p in face[2]] for i in range(3)]
        yield (key[0], min(f[0] for f in group), max(f[0] for f in group), sum(f[1] for f in group),
               min(spread[2]) - low, max(spread[2]) - low,
               max(spread[0]) - min(spread[0]), max(spread[1]) - min(spread[1]))


def report(path, steepest, smallest):
    print(path)
    for placed in meshes.read(path):
        box = placed.bounds()
        size = " × ".join(f"{high - low:.1f}" for low, high in box)
        print(f"  {placed.name}: {size} mm")
        if placed.volume() <= 0:
            print("    Review: mesh is inside out or open. Undersides cannot be trusted")
        seen, skipped, small = Counter(), Counter(), Counter()
        for kind, flat, steep, area, low, high, x, y in patches(placed, steepest):
            if area < smallest:
                skipped[kind] += 1
                small[kind] += area
                continue
            angle = f"{flat:.0f}" if round(flat) == round(steep) else f"{flat:.0f} to {steep:.0f}"
            height = f"{low:.1f}" if high - low < 0.05 else f"{low:.1f} to {high:.1f}"
            text = (f"ceiling at z {height}" if kind == "ceiling" else f"{angle}° from vertical, z {height}")
            # Rotated copies of a feature count together.
            x, y = sorted((round(x, 1), round(y, 1)))
            seen[(kind, f"{text}, {area:.0f} mm², within {x:.1f} × {y:.1f} mm")] += 1
        for kind, title in (("slope", "Sloped undersides"), ("ceiling", "Flat undersides to bridge or support")):
            lines = sorted((text, count) for (k, text), count in seen.items() if k == kind)
            if lines or skipped[kind]:
                print(f"    {title}:")
            for text, count in lines:
                print(f"      {text}" + (f", {count} of these" if count > 1 else ""))
            if skipped[kind]:
                print(f"      {skipped[kind]} under {smallest:g} mm² not listed, {small[kind]:.0f} mm² in all")
        if not seen and not skipped:
            print("    No undersides past the limit")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", type=Path, nargs="+")
    parser.add_argument("--angle", type=float, default=45, help="Limit in degrees from vertical. Default 45")
    parser.add_argument("--area", type=float, default=5, help="Smallest group to list in mm². Default 5")
    args = parser.parse_args()
    for path in args.model:
        report(path, args.angle, args.area)


if __name__ == "__main__":
    main()
