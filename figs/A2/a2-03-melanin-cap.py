"""A2, Chapter 3, fig:a2-03-melanin-cap (04-skin-colour-and-the-sun.md). Grains of melanin in lighter and in darker skin, and the ultraviolet that passes.

Shares: the lightest epidermis passed 24 percent of UVB and 55 percent of UVA, the darkest 7.4 and 17.5 (ref brenner2008)."""

import numpy as np
from _a2_03 import DERMIS, MELANIN, NUC, PALE, head, oval, say, w

from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.02
PASS = {"light": (24.0, 55.0), "dark": (7.4, 17.5)}
assert [round(a / b, 1) for a, b in zip(PASS["light"], PASS["dark"])] == [3.2, 3.1]


def cells(c, x0, fill, dark, seed):
    rng = np.random.default_rng(seed)
    x1, y0, n, v = x0 + 2.40, 1.42, 5, 0.48
    c.polygon([(x0, y0 - 0.20), (x1, y0 - 0.20), (x1, y0), (x0, y0)], fill=DERMIS, color=None)
    for row, (lo, hi) in enumerate(((0.0, 0.66), (0.66, 1.22))):
        for k in range(n):
            a, b = x0 + k * v, x0 + (k + 1) * v
            if row == 0 and k == 2:
                c.polygon([(a, y0), (b, y0), (b, y0 + hi), (a, y0 + hi)], fill=PALE, color=None)
                continue
            c.polygon([(a + 0.01, y0 + lo + 0.01), (b - 0.01, y0 + lo + 0.01), (b - 0.01, y0 + hi - 0.01), (a + 0.01, y0 + hi - 0.01)], fill=fill, color="membrane", width=0.7)
            m = (a + b) / 2, y0 + lo + (hi - lo) * 0.42
            c.polygon(oval(*m, 0.115, 0.15 if row == 0 else 0.115), fill=NUC, color="dna", width=0.5)
            top = m[1] + (0.15 if row == 0 else 0.115)
            if dark:
                for _ in range(26 if row == 0 else 20):
                    t = rng.uniform(0.12, 0.88) * np.pi
                    r = rng.uniform(1.18, 1.75)
                    p = m[0] + 0.118 * r * np.cos(t), m[1] + (top - m[1]) * r * np.sin(t)
                    c.polygon(sh.place(sh.blob(0.026, 0.014, 0, n=16), p, rng.uniform(0, 180)), fill=MELANIN, color=None)
                for _ in range(7):
                    p = rng.uniform(a + 0.05, b - 0.05), rng.uniform(y0 + lo + 0.05, y0 + lo + 0.13)
                    c.polygon(sh.place(sh.blob(0.026, 0.014, 0, n=16), p, rng.uniform(0, 180)), fill=MELANIN, color=None)
            else:
                for u in np.linspace(0.25, 0.75, 4 if row == 0 else 2):
                    q = m[0] + 0.15 * np.cos(u * np.pi), m[1] + (top - m[1] + 0.045) * np.sin(u * np.pi)
                    for _ in range(4 if row == 0 else 2):
                        p = q[0] + rng.uniform(-0.018, 0.018), q[1] + rng.uniform(-0.018, 0.018)
                        c.polygon(sh.place(sh.blob(0.014, 0.008, 0, n=12), p, rng.uniform(0, 180)), fill=MELANIN, color=None)
    # the pigment cell with its arms between the others
    mx = x0 + 2.5 * v
    body = oval(mx, y0 + 0.20, 0.16, 0.15)
    arms = [sh.tube(sh.spline(p, 8), np.linspace(0.08, 0.025, len(sh.spline(p, 8)))) for p in
            ([(mx, y0 + 0.3), (mx - 0.10, y0 + 0.5), (mx - 0.235, y0 + 0.66), (mx - 0.24, y0 + 1.0)], [(mx, y0 + 0.3), (mx + 0.10, y0 + 0.5), (mx + 0.235, y0 + 0.66), (mx + 0.24, y0 + 1.0)],
             [(mx - 0.1, y0 + 0.2), (mx - 0.22, y0 + 0.12), (mx - 0.24, y0 + 0.40)], [(mx + 0.1, y0 + 0.2), (mx + 0.22, y0 + 0.12), (mx + 0.24, y0 + 0.40)])]
    for p in arms:
        c.polygon(p, fill=tint("signal", 0.55), color="signal", width=0.5)
    c.polygon(body, fill=tint("signal", 0.55), color="signal", width=0.8)
    c.polygon(oval(mx, y0 + 0.20, 0.07), fill=NUC, color="dna", width=0.5)
    c.path([(x0, y0), (x1, y0)], color="membrane", width=1.4)
    return mx, y0


@figure("a2-03-melanin-cap", size=(W, H), aspect="equal",
        alt="Two drawings of the two lowest rows of the epidermis, lighter skin on the left and darker skin on the right. Each has one pigment cell with arms between its neighbours. In lighter skin the grains are small, "
            "few and in clusters above the nucleus. In darker skin they are larger, many and single, and form a dense cap above the nucleus. Bars below give the ultraviolet that passes: UVB 24 and 7.4 percent, UVA 55 and 17.5 percent.")
def cap(c):
    c.view(0, W, 0, H)
    for x0, name, fill, key in ((0.06, "Lighter skin", "#F3E3C6", "light"), (2.84, "Darker skin", "#D9B78C", "dark")):
        head(c, x0 + 1.20, H - 0.12, name)
        mx, y0 = cells(c, x0, fill, key == "dark", 4)
        c.path([(mx, y0 + 0.10), (mx, y0 - 0.26)], color="ink", width=0.6)
        say(c, mx, y0 - 0.34, "pigment cell")
        for k, (band, v) in enumerate(zip(("UVB", "UVA"), PASS[key], strict=True)):
            y = 0.56 - 0.30 * k
            a = x0 + 0.42
            c.polygon([(a, y - 0.09), (a + 1.30, y - 0.09), (a + 1.30, y + 0.09), (a, y + 0.09)], fill="white", color="ink", width=0.8)
            c.polygon([(a, y - 0.09), (a + 1.30 * v / 100, y - 0.09), (a + 1.30 * v / 100, y + 0.09), (a, y + 0.09)], fill="series1", color="ink", width=0.8)
            say(c, x0, y, band, pos="right")
            say(c, a + 1.36, y, f"{v:g}" + r"~\%", pos="right")
        say(c, x0 + 1.20, 0.02 + 0.80, "ultraviolet that passes")
