"""B1, Chapter 15, fig:b1-15-summary (summary.md). The chapter in four small pictures."""

import numpy as np

from _b1_15 import FAINT, LAWN, crowd, drug, head, rod, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.75


@figure("b1-15-summary", size=(W, H), aspect="equal",
        alt="Four panels. The target: a rod-shaped cell with a bulge at a gap in its wall and small triangles beside it. The ring: a paper disc in a clear ring on a lawn. The "
            "sorting: a dish of many pale dots and two dark ones, an arrow, and a dish of dark dots. The memory: a low hill and a high hill on a time axis, the second one "
            "steeper.")
def summary(c):
    c.view(0, W, 0, H)
    bw, bh = (W - 0.16) / 2, (H - 0.12) / 2
    mids = {}
    for k, name in enumerate(("The target", "The ring", "The sorting", "The memory")):
        x0, y0 = 0.02 + (k % 2) * (bw + 0.12), H - 0.02 - bh - (k // 2) * (bh + 0.08)
        c.rounded_rect(x0, y0, x0 + bw, y0 + bh, 0.08, color="muted", width=0.8, fill="white")
        head(c, x0 + bw / 2, y0 + bh - 0.16, name)
        mids[k] = (x0 + bw / 2, y0 + (bh - 0.24) / 2)
    x, y = mids[0]
    y -= 0.08
    c.polygon(sh.union([rod(x, y, 1.44, 0.46), sh.blob(0.20, 0.20, rough=0, n=60) + np.array([x + 0.05, y + 0.32])], grain=0.012), fill=FAINT, color="muted", width=0.9)
    out = sh.resample(rod(x, y, 1.52, 0.52), n=300, closed=True)
    open_at = [i for i in range(300) if out[i][1] > y + 0.2 and abs(out[i][0] - x - 0.05) < 0.19]
    first, last = min(open_at), max(open_at)
    c.path(np.vstack([out[last + 1:], out[:first]]), color="ink", width=2.6)
    for a, b in ((-0.55, 0.40), (-0.32, 0.37), (0.45, 0.39), (0.68, 0.34)):
        drug(c, x + a, y + b, 0.06)
    x, y = mids[1]
    c.rounded_rect(x - 1.05, y - 0.42, x + 1.05, y + 0.42, 0.05, fill=LAWN, color="ink", width=0.8)
    c.circle((x, y), 0.34, fill="white", color=None)
    c.circle((x, y), 0.09, fill="white", color="ink", width=1.0)
    x, y = mids[2]
    crowd(c, x - 0.62, y, 0.42, 26, 2, 21)
    crowd(c, x + 0.62, y, 0.42, 0, 27, 21)
    c.arrow((x - 0.13, y), (x + 0.13, y), color="ink", width=1.4)
    x, y = mids[3]
    base = y - 0.40
    c.arrow((x - 1.05, base), (x + 1.10, base), color="ink", width=1.0)
    t = np.linspace(0, 1, 60)
    low = np.stack([x - 0.95 + 0.85 * t, base + 0.26 * np.sin(np.pi * t ** 0.8) ** 2 + 0.05 * t], axis=1)
    s = np.linspace(0, 1, 60)
    high = np.stack([x + 0.18 + 0.80 * s, base + 0.05 + 0.72 * np.sin(np.pi * s ** 0.5) ** 2 + 0.14 * s], axis=1)
    c.path(np.vstack([low, high]), color="accent", width=2.0)
    for a in (-0.95, 0.10):
        c.arrow((x + a, base + 0.46), (x + a, base + 0.16), color="ink", width=1.2)
