"""Render the review picture from the exported STEP files.

    flatpak run --filesystem=$PWD --command=FreeCADCmd org.freecad.FreeCAD \
      workspace/projects/gridfinity/magnet-pen/case/render_views.py
"""
import os
import types

import Part
from FreeCAD import Vector as V
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
SHARED = os.path.join(HERE, "../../toolholders/render_views.py")
rv = types.SimpleNamespace()
ns = {"__file__": SHARED, "__name__": "views"}
exec(open(SHARED).read().rsplit("\nfor name in", 1)[0], ns)  # the drawing code, without its own run loop
rv.__dict__.update(ns)

holder, tray, lid = Part.Shape(), Part.Shape(), Part.Shape()
lid.read(os.path.join(HERE, "top_flat_2x3x3.step"))
holder.read(os.path.join(HERE, "pen_holder_2x3x4.step"))
tray.read(os.path.join(HERE, "tray_2x3x6.step"))
BLUE, PALE, INK = (0.47, 0.63, 0.80), (0.90, 0.80, 0.58), (0.25, 0.25, 0.27)
pens = {}
for i in range(4):
    x = (i - 1.5) * 19.5
    pens[f"b{i}"] = (Part.makeCylinder(7.5, 82, V(x, -37.5, 18.5), V(0, 1, 0)), INK)
    pens[f"k{i}"] = (Part.makeCylinder(8.15, 13, V(x, 44.5, 18.5), V(0, 1, 0)), ((0.85, 0.11, 0.38), (0.1, 0.3, 0.6))[i % 2])


def picture(parts, cam, ppm=5):
    v = rv.View({k: s for k, (s, _) in parts.items()}, cam, ppm)
    for s, c in parts.values():
        v.draw_solid(s, c)
    for s, _ in parts.values():
        v.draw_edges(s)
    v.draw_silhouette()
    im = v.finish()
    return im[0] if isinstance(im, tuple) else im


up = tray.copy()
up.translate(V(0, 0, 28))
high = tray.copy()
high.translate(V(0, 0, 75))
iso = rv.camera((-0.55, -1, 0.75))
GREEN = (0.55, 0.75, 0.60)
images = [picture({"h": (holder, BLUE)}, iso), picture({"h": (holder, BLUE), **pens}, iso),
          picture({"h": (holder, BLUE), **pens, "t": (high, PALE)}, iso),
          picture({"h": (holder, BLUE), "t": (up, PALE)}, iso)]
cut = Part.makeBox(200, 300, 200, V(9.75 - 200, -150, -5))      # keep the +X side of a pen axis
section = {"h": (holder.cut(cut), BLUE), "b": (pens["b2"][0].cut(cut), INK), "k": (pens["k2"][0].cut(cut), pens["k2"][1]),
           "t": (up.cut(cut), PALE)}
images.append(picture(section, rv.camera((-1, 0, 0)), 7))
images.append(picture({"h": (holder, BLUE)}, rv.camera((0, 0, 1), up_hint=(0, 1, 0)), 6))  # shows the labels
seated, lifted = lid.copy(), lid.copy()
seated.translate(V(0, 0, 70))
lifted.translate(V(0, 0, 110))
stack = {"h": (holder, BLUE), "t": (up, PALE)}
images.append(picture({**stack, "l": (lifted, GREEN)}, iso))
images.append(picture({**stack, "l": (seated, GREEN)}, iso))
images.append(picture({**section, "l": (seated.cut(cut), GREEN)}, rv.camera((-1, 0, 0)), 7))
images.append(picture({"l": (lid, GREEN)}, rv.camera((-0.55, -1, -0.75))))
W = max(a.width + b.width for a, b in zip(images[::2], images[1::2]))
rows = [(a, b, max(a.height, b.height)) for a, b in zip(images[::2], images[1::2])]
sheet = Image.new("RGB", (W, sum(r[2] for r in rows)), "white")
y = 0
for a, b, h in rows:
    sheet.paste(a, (0, y))
    sheet.paste(b, (W - b.width, y))
    y += h
os.makedirs(os.path.join(HERE, "views"), exist_ok=True)
sheet.save(os.path.join(HERE, "views/overview.png"))
print("saved", sheet.size)
