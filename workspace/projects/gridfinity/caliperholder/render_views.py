"""Render review views of the holder without a display (software z-buffer).

    flatpak run --command=FreeCADCmd org.freecad.FreeCAD render_views.py
"""

import math
import os

import FreeCAD as App
import numpy as np
import Part
from matplotlib import font_manager
from PIL import Image, ImageDraw, ImageFont

OUT = os.path.dirname(os.path.abspath(__file__))
NAME = "caliper_holder_6x1"
VIEWS = os.path.join(OUT, "views")
os.makedirs(VIEWS, exist_ok=True)

SS = 3  # supersampling
BG = np.array([1.0, 1.0, 1.0])
COLORS = {
    "CaliperHolder": (0.47, 0.63, 0.80),
    "Ref_Steel": (0.80, 0.80, 0.82),
    "Ref_Housing": (0.42, 0.43, 0.46),
    "Ref_Knobs": (0.85, 0.72, 0.45),
}
FONT = font_manager.findfont("DejaVu Sans")
MAX_HEIGHT = 95.0
CELL = (-0.25, 251.75, -0.25, 41.75)  # 6x1 grid boundary in model X, Y


def unit(v):
    v = np.asarray(v, float)
    return v / np.linalg.norm(v)


def camera(toward_viewer, up_hint=(0, 0, 1)):
    t = unit(toward_viewer)
    u = unit(np.asarray(up_hint, float) - np.dot(up_hint, t) * t)
    r = np.cross(u, t)
    return r, u, t


class View:
    def __init__(self, shapes, cam, ppm, margin_mm=(14, 14, 14, 14), extra_pts=(), light=(-0.45, 0.55, 0.70)):
        self.r, self.u, self.t = cam
        self.s = ppm * SS
        pts = [np.array([[v.x, v.y, v.z] for v in sh.tessellate(1.0)[0]]) for sh in shapes.values()]
        pts = np.vstack(pts + ([np.asarray(extra_pts, float)] if len(extra_pts) else []))
        a, b = pts @ self.r, pts @ self.u
        ml, mr, mt, mb = margin_mm
        self.a0, self.b1 = a.min() - ml, b.max() + mt
        self.w = int(math.ceil((a.max() + mr - self.a0) * self.s))
        self.h = int(math.ceil((self.b1 - (b.min() - mb)) * self.s))
        self.zbuf = np.full((self.h, self.w), -np.inf)
        self.img = np.tile(BG, (self.h, self.w, 1))
        self.ink = np.zeros((self.h, self.w), bool)
        self.light = unit(light[0] * self.r + light[1] * self.u + light[2] * self.t)

    def project(self, p):
        p = np.asarray(p, float)
        return (p @ self.r - self.a0) * self.s, (self.b1 - p @ self.u) * self.s, p @ self.t

    def px(self, p):
        """Final-image pixel coordinates of a model point."""
        x, y, _ = self.project(p)
        return float(x) / SS, float(y) / SS

    def draw_solid(self, shape, color):
        verts, tris = shape.tessellate(0.03)
        v = np.array([[p.x, p.y, p.z] for p in verts])
        tris = np.array(tris)
        p0, p1, p2 = v[tris[:, 0]], v[tris[:, 1]], v[tris[:, 2]]
        n = np.cross(p1 - p0, p2 - p0)
        ln = np.linalg.norm(n, axis=1)
        keep = ln > 1e-12
        n[keep] /= ln[keep, None]
        facing = n @ self.t
        keep &= facing > 1e-6
        shade = 0.42 + 0.58 * np.clip(n @ self.light, 0, 1)
        sx, sy, sz = self.project(v)
        base = np.asarray(color)
        for i in np.nonzero(keep)[0]:
            ia, ib, ic = tris[i]
            xs = np.array([sx[ia], sx[ib], sx[ic]])
            ys = np.array([sy[ia], sy[ib], sy[ic]])
            zs = np.array([sz[ia], sz[ib], sz[ic]])
            x0, x1 = max(int(xs.min()), 0), min(int(xs.max()) + 1, self.w - 1)
            y0, y1 = max(int(ys.min()), 0), min(int(ys.max()) + 1, self.h - 1)
            if x1 < x0 or y1 < y0:
                continue
            gx, gy = np.meshgrid(np.arange(x0, x1 + 1) + 0.5, np.arange(y0, y1 + 1) + 0.5)
            d = (ys[1] - ys[2]) * (xs[0] - xs[2]) + (xs[2] - xs[1]) * (ys[0] - ys[2])
            if abs(d) < 1e-12:
                continue
            w0 = ((ys[1] - ys[2]) * (gx - xs[2]) + (xs[2] - xs[1]) * (gy - ys[2])) / d
            w1 = ((ys[2] - ys[0]) * (gx - xs[2]) + (xs[0] - xs[2]) * (gy - ys[2])) / d
            w2 = 1 - w0 - w1
            eps = -1e-4
            inside = (w0 >= eps) & (w1 >= eps) & (w2 >= eps)
            if not inside.any():
                continue
            z = w0 * zs[0] + w1 * zs[1] + w2 * zs[2]
            zb = self.zbuf[y0:y1 + 1, x0:x1 + 1]
            hit = inside & (z > zb)
            zb[hit] = z[hit]
            self.img[y0:y1 + 1, x0:x1 + 1][hit] = base * shade[i]

    def draw_edges(self, shape, bias=0.45):
        for e in shape.Edges:
            if len(shape.ancestorsOfType(e, Part.Face)) < 2:
                continue  # seam of a cylinder
            pts = np.array([[p.x, p.y, p.z] for p in e.discretize(Deflection=0.02)])
            if len(pts) < 2:
                continue
            seg = np.linalg.norm(np.diff(pts, axis=0), axis=1)
            dist = np.concatenate([[0], np.cumsum(seg)])
            n = max(int(dist[-1] * self.s * 1.5), 2)
            q = np.linspace(0, dist[-1], n)
            dense = np.stack([np.interp(q, dist, pts[:, k]) for k in range(3)], axis=1)
            x, y, z = self.project(dense)
            xi, yi = x.astype(int), y.astype(int)
            ok = (xi >= 1) & (xi < self.w - 1) & (yi >= 1) & (yi < self.h - 1)
            xi, yi, z = xi[ok], yi[ok], z[ok]
            vis = np.zeros(len(z), bool)
            for dx in (-1, 0, 1):
                for dy in (-1, 0, 1):
                    vis |= np.abs(self.zbuf[yi + dy, xi + dx] - z) < bias
            xi, yi = xi[vis], yi[vis]
            for dx in (0, 1):
                for dy in (0, 1):
                    self.ink[yi + dy, xi + dx] = True

    def draw_silhouette(self, jump=1.2):
        z = np.where(np.isfinite(self.zbuf), self.zbuf, -1e6)
        for axis in (0, 1):
            d = np.abs(np.diff(z, axis=axis)) > jump
            if axis == 0:
                self.ink[:-1, :] |= d
                self.ink[1:, :] |= d
            else:
                self.ink[:, :-1] |= d
                self.ink[:, 1:] |= d

    def finish(self):
        img = self.img.copy()
        img[self.ink] = (0.10, 0.12, 0.16)
        im = Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8))
        return im.resize((self.w // SS, self.h // SS), Image.LANCZOS)


def font(size):
    return ImageFont.truetype(FONT, size)


def dashed(draw, a, b, fill, width=2, dash=10, gap=7):
    (x0, y0), (x1, y1) = a, b
    length = math.hypot(x1 - x0, y1 - y0)
    n = int(length // (dash + gap)) + 1
    for i in range(n):
        s, e = i * (dash + gap), min(i * (dash + gap) + dash, length)
        if s >= length:
            break
        draw.line(
            [(x0 + (x1 - x0) * s / length, y0 + (y1 - y0) * s / length),
             (x0 + (x1 - x0) * e / length, y0 + (y1 - y0) * e / length)],
            fill=fill, width=width,
        )


def dim(draw, view, p, q, label, offset=(0, 0), fill=(60, 60, 60), anchor="mm"):
    a, b = view.px(p), view.px(q)
    a = (a[0] + offset[0], a[1] + offset[1])
    b = (b[0] + offset[0], b[1] + offset[1])
    draw.line([a, b], fill=fill, width=2)
    for end in (a, b):
        dx, dy = b[1] - a[1], a[0] - b[0]
        n = math.hypot(dx, dy) or 1
        dx, dy = dx / n * 6, dy / n * 6
        draw.line([(end[0] - dx, end[1] - dy), (end[0] + dx, end[1] + dy)], fill=fill, width=2)
    nudge = {"l": 12, "r": -12}.get(anchor[0], 0)
    mid = ((a[0] + b[0]) / 2 + nudge, (a[1] + b[1]) / 2)
    f = font(20)
    box = draw.textbbox(mid, label, font=f, anchor=anchor)
    draw.rectangle([box[0] - 4, box[1] - 2, box[2] + 4, box[3] + 2], fill=(255, 255, 255))
    draw.text(mid, label, font=f, fill=fill, anchor=anchor)


def render(shapes, cam, ppm, title, annotate=None, margin_mm=(14, 14, 16, 14), extra_pts=(), light=(-0.45, 0.55, 0.70)):
    view = View(shapes, cam, ppm, margin_mm, extra_pts, light)
    for name, sh in shapes.items():
        view.draw_solid(sh, COLORS[name])
    for sh in shapes.values():
        view.draw_edges(sh)
    view.draw_silhouette()
    im = view.finish()
    draw = ImageDraw.Draw(im)
    draw.text((18, 12), title, font=font(26), fill=(30, 30, 30))
    if annotate:
        annotate(draw, view, im)
    return im


doc = App.openDocument(os.path.join(OUT, NAME + ".FCStd"))
holder = doc.getObject("CaliperHolder").Shape
refs = {n: doc.getObject(n).Shape for n in ("Ref_Steel", "Ref_Housing", "Ref_Knobs")}
full = {"CaliperHolder": holder, **refs}
bb = holder.BoundBox
tools_top = max(s.BoundBox.ZMax for s in refs.values())
YB = refs["Ref_Steel"].BoundBox.Center.y
section = {"CaliperHolder": holder.common(Part.makeBox(300, 60, 120, App.Vector(-10, YB, -5))), **refs}
RED = (200, 40, 40)
GREY = (120, 120, 120)


def limit_line(draw, view, a, b):
    pa, pb = view.px(a), view.px(b)
    dashed(draw, pa, pb, RED, width=2)
    draw.text((pb[0] - 4, pb[1] - 8), "95 mm drawer clearance", font=font(20), fill=RED, anchor="rb")


def front_notes(draw, view, im):
    limit_line(draw, view, (-8, 0, MAX_HEIGHT), (259.5, 0, MAX_HEIGHT))
    for x in (CELL[0], CELL[1]):
        dashed(draw, view.px((x, 0, -3)), view.px((x, 0, 100)), GREY, width=1)
    dim(draw, view, (0, 0, 0), (251.5, 0, 0), "251.5 (6 units)", offset=(0, 34))
    dim(draw, view, (251.5, 0, 0), (251.5, 0, tools_top), f"{tools_top:.1f} to top of caliper", offset=(40, 0), anchor="lm")
    dim(draw, view, (0, 0, 0), (0, 0, bb.ZMax), f"{bb.ZMax:.1f} holder", offset=(-30, 0), anchor="rm")


def end_notes(draw, view, im):
    limit_line(draw, view, (0, 49.5, MAX_HEIGHT), (0, -8, MAX_HEIGHT))
    for y in (CELL[2], CELL[3]):
        dashed(draw, view.px((0, y, -3)), view.px((0, y, 100)), GREY, width=1)
    dim(draw, view, (0, 41.5, 0), (0, 0, 0), "41.5 (1 unit)", offset=(0, 34))
    draw.text(view.px((0, -4, 60)), "display side", font=font(18), fill=GREY, anchor="lm")


def top_notes(draw, view, im):
    c = [view.px((CELL[0], CELL[2], 0)), view.px((CELL[1], CELL[2], 0)),
         view.px((CELL[1], CELL[3], 0)), view.px((CELL[0], CELL[3], 0))]
    for i in range(4):
        dashed(draw, c[i], c[(i + 1) % 4], GREY, width=1)
    draw.text(view.px((125.75, -7, 0)), "FRONT (display side)      dashed = 6x1 grid boundary (252 x 42)",
              font=font(18), fill=GREY, anchor="mm")


X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
ISO = camera((-0.75, -1.25, 0.85))
jobs = [
    ("1_front.png", full, camera((0, -1, 0)), 6, "Front (display faces you, long jaws down)", front_notes,
     (30, 62, 18, 16), [(-8, 0, 0), (259.5, 0, 100)]),
    ("2_end.png", full, camera((-1, 0, 0)), 9, "Side (from the jaw end)", end_notes,
     (22, 40, 18, 16), [(0, -8, 0), (0, 49.5, 100)]),
    ("3_top.png", full, camera(Z, up_hint=Y), 6, "Above", top_notes, (12, 12, 14, 16), [], (-0.30, -0.45, 0.84)),
    ("4_iso.png", full, ISO, 6, "Angled, from front left", None, (10, 10, 12, 8), []),
    ("5_iso_empty.png", {"CaliperHolder": holder}, ISO, 6, "Holder only", None, (10, 10, 12, 8), []),
    ("6_section.png", section, camera((0, -1, 0)), 6, "Cut through the slot (front half removed)", None,
     (14, 14, 16, 10), []),
]
for fname, shapes, cam, ppm, title, notes, margins, extra, *light in jobs:
    im = render(shapes, cam, ppm, title, notes, margins, extra, *light)
    im.save(os.path.join(VIEWS, fname))
    print(fname, im.size)
