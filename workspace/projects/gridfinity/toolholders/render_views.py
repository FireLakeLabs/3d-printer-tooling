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
NAME = os.environ.get("HOLDER", "")  # render one holder, or all of them when unset
VIEWS = os.path.join(OUT, "views")
os.makedirs(VIEWS, exist_ok=True)

SS = 3  # supersampling
BG = np.array([1.0, 1.0, 1.0])
COLORS = {
    "Holder": (0.47, 0.63, 0.80),
    "Ref_Steel": (0.80, 0.80, 0.82),
    "Ref_Dark": (0.36, 0.37, 0.40),
    "Open_Dark": (0.36, 0.37, 0.40),
    "Ref_Leather": (0.80, 0.52, 0.30),
    "Ref_Clear": (0.86, 0.89, 0.92),
}
FONT = font_manager.findfont("DejaVu Sans")
MAX_HEIGHT = 95.0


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


TITLES = {
    "knife_holder_1x1": "Husky folding knife, on end (1x1)",
    "leatherman_holder_1x2_on_edge": "Leatherman Skeletool CX, slanted on edge (1x2)",
    "leatherman_holder_1x2_on_face": "Leatherman Skeletool CX, slanted on its face (1x2)",
    "monocle_case_holder_2x1": "Monocle case, upright (2x1)",
    "cutters_holder_3x2": "Cutters on a ramp, hooded tip and full-height walls (3x2)",
}
X, Y, Z = (1, 0, 0), (0, 1, 0), (0, 0, 1)
ISO = camera((-0.8, -1.2, 0.95))
PPM = 6
M = (8, 8, 12, 6)


def sheet(name):
    doc = App.openDocument(os.path.join(OUT, name + ".FCStd"))
    everything = {o.Name: o.Shape for o in doc.Objects}
    full = {n: s for n, s in everything.items() if not n.startswith("Open_")}
    sprung = {n: s for n, s in everything.items() if n == "Holder" or n.startswith("Open_")}
    holder = {"Holder": full["Holder"]}
    bb = full["Holder"].BoundBox
    top = max(s.BoundBox.ZMax for s in full.values())
    panels = [
        render(full, camera((0, -1, 0)), PPM, "Front", None, M),
        render(full, camera(X), PPM, "Side (from the right)", None, M),
        render(full, camera(Z, up_hint=Y), PPM, "Above", None, M, (), (-0.30, -0.45, 0.84)),
        render(full, ISO, PPM, "Angled", None, M),
        render(holder, ISO, PPM, "Holder only", None, M),
    ]
    rows = [panels[:3], panels[3:]]
    if len(sprung) > 1:
        half = Part.makeBox(bb.XLength / 2 + 50, 400, 400, App.Vector(-50, -100, -100))
        cut = {n: s.common(half) for n, s in full.items()}
        rows.append([render(cut, camera(X), 9, "Cut through the middle, cap on (the hood covers the tip)", None, M)])
        rows.append([
            render(sprung, camera(Z, up_hint=Y), PPM, "Cap off, sprung open: above", None, M, (), (-0.30, -0.45, 0.84)),
            render(sprung, ISO, PPM, "Cap off, sprung open: angled", None, M),
        ])
    gap, head_h = 24, 64
    width = max(sum(p.width for p in row) + gap * (len(row) - 1) for row in rows) + 2 * gap
    height = head_h + sum(max(p.height for p in row) for row in rows) + gap * (len(rows) + 1)
    out = Image.new("RGB", (width, height), (255, 255, 255))
    draw = ImageDraw.Draw(out)
    draw.text((gap, 14), TITLES[name], font=font(32), fill=(20, 20, 20))
    draw.text((gap, 52), f"holder {bb.XLength:.1f} x {bb.YLength:.1f} x {bb.ZLength:.1f} mm, "
              f"{top:.1f} mm to the top of the tool", font=font(20), fill=(90, 90, 90))
    y = head_h + gap
    for row in rows:
        row_h = max(p.height for p in row)
        x = (width - sum(p.width for p in row) - gap * (len(row) - 1)) // 2
        for p in row:
            out.paste(p, (x, y + (row_h - p.height) // 2))
            x += p.width + gap
        y += row_h + gap
    out.save(os.path.join(VIEWS, name + ".png"))
    print(name, out.size)


for name in ([NAME] if NAME else list(TITLES)):
    sheet(name)
