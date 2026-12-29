"""G2, Chapter 13, fig:g2-13-ecori-on-dna (section 1). EcoRI on its site, from the coordinates of the entry 1CKQ (data/G2/ecori-on-dna), and the site as letters."""

import numpy as np

from _g2_13 import CUT, STRAND, inch, ladder, rows, say
from bhb.figlib import BACK, FILL, MAIN, MARK, figure, tint

W, H = 5.29, 3.15
SETS = ("ecori-on-dna",)
SCALE = 0.0345      # inches in an angstrom
COLOR = {"A": "protein", "B": tint("protein", 0.42), "C": STRAND[0], "D": STRAND[1]}


def chains():
    out = {}
    for r in rows("ecori-on-dna", "extract", "trace.csv"):
        p = [float(r[k]) for k in (("px", "py", "pz") if r["px"] else ("x", "y", "z"))]
        out.setdefault(r["chain"], []).append((int(r["number"]), p, [float(r[k]) for k in "xyz"], r["residue"]))
    return out


def curve(p, n):
    """A smooth line through the points of a strand (Catmull and Rom), n steps between two points."""
    e = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for i in range(1, len(e) - 2):
        a, b, c, d = e[i - 1:i + 3]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(0.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return out + [e[-2]]


@figure("g2-13-ecori-on-dna", size=(W, H),
        alt="Left, a protein of two like folded chains, one dark plum and one light plum, that sits like a clamp round a short double helix in two shades of grey-blue. The helix lies across the page. Two red "
            "dots mark the cuts, one on each strand. A bar shows 2 nanometres. Right, the site as letters: G A A T T C above and C T T A A G below, with a red cut after the G of each strand.")
def structure(c):
    inch(c, W, H)
    data = chains()
    dna = np.array([r[2] for k in "CD" for r in data[k]])
    mid = dna.mean(axis=0)
    # the axis of the helix: from the pairs at one end to the pairs at the other end
    pairs = np.array([(np.array(data["C"][i][2]) + np.array(data["D"][12 - i][2])) / 2 for i in range(13)])
    x = pairs[-2:].mean(axis=0) - pairs[:2].mean(axis=0)
    x /= np.linalg.norm(x)
    body = np.array([r[1] for k in "AB" for r in data[k]]).mean(axis=0)
    y = body - mid
    y -= (y @ x) * x
    y /= np.linalg.norm(y)
    y = -y
    z = np.cross(x, y)
    turn = np.stack([x, y, z])
    tilt = np.radians(14)
    turn = np.array([[1, 0, 0], [0, np.cos(tilt), -np.sin(tilt)], [0, np.sin(tilt), np.cos(tilt)]]) @ turn
    every = np.concatenate([[r[1] for r in v] for v in data.values()]) @ turn.T
    lo, hi = every.min(axis=0), every.max(axis=0)
    off = np.array([1.60, H / 2 + 0.06]) - SCALE * (lo + hi)[:2] / 2
    parts, blobs = [], {}
    for k, v in data.items():
        p = np.array([r[1] for r in v]) @ turn.T
        if k in "AB":
            p[1:-1] = (p[:-2] + 2 * p[1:-1] + p[2:]) / 4
            step, wide = 5, 1.9
            blobs[k] = p[:, :2] * SCALE + off
        else:
            p = np.array(curve(p, 8))
            step, wide = 8, 4.2
        for i in range(0, len(p) - 1, step):
            q = p[i:i + step + 1]
            parts.append((q[:, 2].mean(), k, q[:, :2] * SCALE + off, wide))
    for k in "AB":      # a pale body behind the trace, one disc for each amino acid
        t = np.linspace(0, 2 * np.pi, 18, endpoint=False)
        ball = 0.155 * np.stack([np.cos(t), np.sin(t)], axis=1)
        for q in blobs[k]:
            c.path(ball + q, closed=True, fill=tint("protein", 0.90), color=None, layer=BACK)
    a = np.array([r[2] for r in data["C"]]) @ turn.T
    b = np.array([r[2] for r in data["D"]]) @ turn.T
    for i in range(1, 13):      # T1 of each strand has no partner in its own complex
        q = np.array([a[i], b[13 - i]])
        parts.append((q[:, 2].mean(), "rung", q[:, :2] * SCALE + off, 1.2))
    parts.sort(key=lambda t: t[0])
    for _, k, q, wide in parts:
        if k == "rung":
            c.path(q, color=tint("muted", 0.65), width=wide, layer=FILL)
            continue
        n = np.linspace(0, len(q) - 1, 6 * len(q))
        fine = np.stack([np.interp(n, range(len(q)), q[:, i]) for i in (0, 1)], axis=1)
        c.path(fine[3:-3], color="white", width=wide + 1.5, layer=FILL)
        c.spline(q, color=COLOR[k], width=wide, layer=FILL, cap="round")
    for k in "CD":
        r = data[k][5]
        assert r[0] == 6 and r[3] == "A", r
        p = (np.array(r[1]) @ turn.T)[:2] * SCALE + off
        c.circle(tuple(p), 0.062, fill=CUT, color="white", width=0.7, layer=MARK)
    bar = 20 * SCALE
    c.segment((0.10, 0.16), (0.10 + bar, 0.16), color="ink", width=2.0, layer=MAIN)
    say(c, 0.10 + bar + 0.08, 0.16, "2 nm", pos="right", gap=0)
    # the site
    x0, y0, step = 3.90, 1.62, 0.20
    ladder(c, x0, y0, "GAATTC", step=step, high=0.22)
    g = 0.215
    xa, xb = x0 + step, x0 + 5 * step
    c.path([(xa, y0 + g + 0.16), (xa, y0), (xb, y0), (xb, y0 - g - 0.16)], color=CUT, width=1.4, layer=MARK)
    for yy, l, r in ((y0 + 0.11, "5'", "3'"), (y0 - 0.11, "3'", "5'")):
        c.text((x0 - 0.02, yy), l, pos="left", gap=0)
        c.text((x0 + 6 * step + 0.02, yy), r, pos="right", gap=0)
    say(c, xa, y0 + g + 0.29, "cut")
    say(c, xb, y0 - g - 0.29, "cut")
    say(c, x0 + 3 * step, y0 + 0.86, "the site of EcoRI")
