"""M2, Chapter 4, fig:m2-04-hexokinase. Yeast hexokinase, open (1IG8) and closed on glucose (3B8A): outlines of the two
lobes from the alpha carbons, seen along the axis about which the small lobe turns."""

import csv
from pathlib import Path

import contourpy
import numpy as np
from _m2_04 import Part, frame, inch, lines, tint
from bhb.figlib import FILL, MARK, figure

DATA = Path(__file__).parents[2] / "data/M2/hexokinase-jaws/extract"
SCALE = 0.0265            # inches for one angstrom


def load():
    chains, sugar = {}, []
    for r in csv.DictReader(open(DATA / "chains.csv")):
        chains.setdefault(r["entry"], {})[int(r["number"])] = (r["lobe"], np.array([float(r[k]) for k in "xyz"]))
    for r in csv.DictReader(open(DATA / "atoms.csv")):
        sugar.append((r["atom"], np.array([float(r[k]) for k in "xyz"])))
    return chains, sugar


def fit(p, q):
    """The turn r and the shift t that lay the points p on the points q: q is near p @ r.T + t."""
    a, b = p.mean(axis=0), q.mean(axis=0)
    u, _, vt = np.linalg.svd((p - a).T @ (q - b))
    d = np.diag([1.0, 1.0, np.sign(np.linalg.det(vt.T @ u.T))])
    r = vt.T @ d @ u.T
    return r, b - r @ a


def core(p, q, near):
    """As fit, but only with the points that come to lie nearer than `near` angstroms, which leaves out loose loops."""
    keep = np.ones(len(p), bool)
    for _ in range(30):
        r, t = fit(p[keep], q[keep])
        keep = np.linalg.norm(p @ r.T + t - q, axis=1) < near
    return r, t


def outline(points, sigma=2.4, level=0.42, step=0.7):
    """The silhouette of a lobe on the page, from its alpha carbons, in angstrom."""
    p = np.asarray(points)[:, :2]
    lo, hi = p.min(axis=0) - 12, p.max(axis=0) + 12
    x, y = np.arange(lo[0], hi[0], step), np.arange(lo[1], hi[1], step)
    f = np.zeros((len(y), len(x)))
    for a, b in p:
        f += np.outer(np.exp(-((y - b) ** 2) / (2 * sigma**2)), np.exp(-((x - a) ** 2) / (2 * sigma**2)))
    got = contourpy.contour_generator(x, y, f).lines(level)
    return [g[::3] for g in got if len(g) > 60]


def shapes():
    """The lobes of the open and of the closed form, and the sugar, in one frame and turned to the page."""
    chains, sugar = load()
    o, k = chains["1IG8"], chains["3B8A"]
    both = sorted(set(o) & set(k))
    large = [n for n in both if o[n][0] == "L" and k[n][0] == "L"]
    small = [n for n in both if o[n][0] == "S" and k[n][0] == "S"]
    pts = lambda c, ns: np.array([c[n][1] for n in ns])
    r, t = core(pts(k, large), pts(o, large), 2)            # the closed form on the open one, by the large lobes
    turn, _ = core(pts(o, small), pts(k, small) @ r.T + t, 3)
    angle = np.degrees(np.arccos((np.trace(turn) - 1) / 2))
    axis = np.array([turn[2, 1] - turn[1, 2], turn[0, 2] - turn[2, 0], turn[1, 0] - turn[0, 1]])
    z = axis / np.linalg.norm(axis)
    middle = pts(o, large).mean(axis=0)
    up = pts(o, small).mean(axis=0) - middle
    y = up - (up @ z) * z
    y /= np.linalg.norm(y)
    page = np.stack([np.cross(y, z), y, z])
    show = lambda p: (np.asarray(p) - middle) @ page.T
    out = {}
    for name, c, f in (("open", o, lambda p: p), ("closed", k, lambda p: p @ r.T + t)):
        out[name] = {s: show(f(np.array([v for lobe, v in c.values() if lobe == s]))) for s in "LS"}
    out["sugar"] = {a: show((p @ r.T + t)[None])[0] for a, p in sugar}
    return out, angle


HALF = 6.0                # half the thickness of the slice through the sugar, in angstroms


@figure("m2-04-hexokinase", size=(5.29, 2.75), panels=2, alt="Two outlines of yeast hexokinase, a large lobe below and a"
        " small lobe above: open with a wide cleft, and closed on a glucose.")
def draw(a, b):
    form, _ = shapes()
    site = np.mean(list(form["sugar"].values()), axis=0)
    for c, name, share in ((a, "open", "30"), (b, "closed", "3")):
        inch(c)
        frame(c, -0.95, -0.98, 1.52, 1.36)
        p = Part(c, (0, 0), SCALE)
        for lobe, k in (("L", 0.74), ("S", 0.52)):
            pts = form[name][lobe]
            for g in outline(pts[abs(pts[:, 2] - site[2]) < HALF]):
                p.path(g, closed=True, color="protein", width=0.9, fill=tint("protein", k), layer=FILL)
        x, y = site[:2] * SCALE
        hexagon = [(x + 0.078 * np.cos(np.radians(60 * n)), y + 0.078 * np.sin(np.radians(60 * n))) for n in range(6)]
        if name == "closed":
            c.path(hexagon, closed=True, color="series1", width=1.0, fill=tint("series1", 0.35), layer=MARK)
        else:
            c.path(hexagon, closed=True, color="series1", width=0.9, dash="dashed", layer=MARK)
        top = form[name]["S"].mean(axis=0) * SCALE
        lines(c, (top[0] - 0.08, top[1] + 0.02), "small|lobe")
        lines(c, (0.12, -0.27), "large|lobe")
        c.path([(x + 0.10, y), (1.0, y)], color="ink", width=0.7, layer=MARK)
        c.text((1.02, y), share + r"\,\%", pos="right", gap=0)
        c.path([(0.98, -0.80), (0.98 + 20 * SCALE, -0.80)], color="ink", width=1.6)
        c.text((0.98 + 10 * SCALE, -0.77), "2 nm", pos="above", gap=0)
    a.caption, b.caption = "open", "closed on glucose"


if __name__ == "__main__":
    f, angle = shapes()
    print(round(angle, 1), {n: [np.round(v[s].min(0), 0).tolist() + np.round(v[s].max(0), 0).tolist() for s in "LS"] for n, v in f.items() if n != "sugar"}, np.round(np.mean(list(f["sugar"].values()), axis=0), 1))
