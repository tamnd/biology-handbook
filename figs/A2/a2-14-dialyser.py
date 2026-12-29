"""A2, Chapter 14, fig:a2-14-dialyser (section 7). A dialyser of hollow fibres, and a piece of one fibre.

After ref niddk2026hemodialysis and ref openstaxkidney. A few fibres are drawn for thousands; sizes in panel b are not to scale."""

import numpy as np
from _a2_14 import BLOOD, SALT, STRONG, VEIN, WALL, WATER, box, dots, lead, mix, oval, say, w

from bhb.figlib import figure, tint

W, H = w(1), 3.42
BLOODIN = "#F3D3CD"
BATH = tint("water", 0.78)
UREA = "#C58A12"


@figure("a2-14-dialyser", size=(W, H), aspect="equal",
        alt="Panel a: a tall clear cylinder filled with thin parallel fibres. Blood enters at the top and leaves at the bottom inside the fibres. The bath fluid enters at the bottom and leaves at the top round them. "
            "Panel b: a short piece of one fibre, much enlarged. Inside are red cells, large protein shapes, and small dots of urea. Dots of urea pass through pores in the wall to the bath, cells and proteins stay, and sodium dots are equally dense on both sides.")
def dialyser(c):
    c.view(0, W, 0, H)
    say(c, 0.02, H - 0.12, "(a)", pos="right", gap=0)
    x0, x1, y0, y1 = 0.70, 1.26, 0.52, 2.72
    m = (x0 + x1) / 2
    # the side ports of the bath
    for y in (0.78, 2.46):
        box(c, x1 - 0.02, y - 0.06, x1 + 0.22, y + 0.06, BATH, "ink", 0.9)
    box(c, x0, y0, x1, y1, BATH, None)
    n = 7
    xs = np.linspace(x0 + 0.075, x1 - 0.075, n)
    for x in xs:
        c.path([(x, y0), (x, y1)], color="#7C0E18", width=3.6)
        for k in range(22):
            a, b = y1 - (y1 - y0) * k / 22, y1 - (y1 - y0) * (k + 1) / 22
            c.path([(x, a), (x, b - 0.003)], color=mix("#A8433F", "#E58C82", k / 21), width=2.2)
    c.path([(x0, y0), (x0, y1), (x1, y1), (x1, y0), (x0, y0)], color="ink", width=1.2)
    for s, y in ((1, y1), (-1, y0)):
        c.polygon([(x0 - 0.05, y), (x1 + 0.05, y), (x1 + 0.05, y + s * 0.10), (m + 0.07, y + s * 0.22), (m + 0.07, y + s * 0.30), (m - 0.07, y + s * 0.30), (m - 0.07, y + s * 0.22), (x0 - 0.05, y + s * 0.10)], fill="#A8433F" if s > 0 else "#E58C82", color="ink", width=0.9)
    c.arrow((0.52, 3.10), (0.52, 2.72), color=BLOOD, width=2.2)
    c.arrow((0.52, 0.50), (0.52, 0.12), color=BLOOD, width=2.2)
    say(c, 0.30, 3.12 - 0.20, "blood", pos="center")
    say(c, 0.24, 2.92 - 0.20, "in", pos="center")
    say(c, 0.28, 0.40, "blood", pos="center")
    say(c, 0.26, 0.20, "out", pos="center")
    c.arrow((1.94, 0.78), (1.54, 0.78), color=WATER, width=2.2)
    c.arrow((1.54, 2.46), (1.94, 2.46), color=WATER, width=2.2)
    say(c, 1.74, 0.97, "bath in")
    say(c, 1.76, 2.65, "bath out")
    say(c, 0.30, 1.62, "fibres")
    lead(c, (0.53, 1.62), (float(xs[1]), 1.62))
    # (b)
    a0, a1, b0, b1, t = 2.44, W - 0.03, 0.98, 2.52, 0.09
    say(c, a0 - 0.08, H - 0.12, "(b)", pos="right", gap=0)
    box(c, a0, 0.36, a1, 3.12, BATH, None)
    box(c, a0, b0, a1, b1, BLOODIN, None)
    pores = np.linspace(a0 + 0.30, a1 - 0.30, 7)
    cuts = [a0, *[v for p in pores for v in (p - 0.055, p + 0.055)], a1]
    for y in (b0, b1):
        for p, q in zip(cuts[::2], cuts[1::2]):
            box(c, p, y - t / 2, q, y + t / 2, "#B79FAF", WALL, 0.8)
    for x, y, ang in ((2.86, 2.14, 12), (3.72, 2.18, -18), (4.72, 2.12, 24), (3.24, 1.34, -10), (4.34, 1.36, 14)):
        c.polygon(oval(x, y, 0.25, 0.155, angle=ang), fill=BLOOD, color="#6E0B16", width=0.8)
        c.polygon(oval(x, y, 0.11, 0.06, angle=ang), fill="#C9545A", color=None)
    prot = [(3.30, 2.20), (4.22, 2.26), (2.78, 1.62), (3.80, 1.66), (4.92, 1.60), (3.80, 1.26), (4.86, 1.24)]
    for x, y in prot:
        c.polygon(np.vstack([oval(x, y, 0.105, 0.075, angle=30)]), fill=tint("dna", 0.45), color=VEIN, width=0.8)
    big = [(x, y, 0.27) for x, y in ((2.86, 2.14), (3.72, 2.18), (4.72, 2.12), (3.24, 1.34), (4.34, 1.36))] + [(x, y, 0.125) for x, y in prot] + [(4.02, 1.87, 0.0)]
    rng = np.random.default_rng(11)
    used = []

    def scatter(k, yr, r):
        """Places for k dots away from cells, walls, words and each other."""
        out = []
        while len(out) < k:
            x, y = rng.uniform(a0 + 0.06, a1 - 0.06), rng.uniform(*yr)
            if all((x - u) ** 2 + (y - v) ** 2 > (s + r + 0.015) ** 2 for u, v, s in big) and all((x - u) ** 2 + (y - v) ** 2 > (2 * r + 0.03) ** 2 for u, v in used) and min(abs(x - pores)) > (0.09 if yr[0] < 0.8 or yr[0] > 2.4 else 0):
                out.append((x, y))
                used.append((x, y))
        return out

    inside, below, above = (b0 + 0.09, b1 - 0.09), (0.42, b0 - 0.12), (b1 + 0.12, 3.06)
    for y in (inside, below, above):
        area = (y[1] - y[0]) * (0.62 if y is inside else 1)
        for x, v in scatter(round(16 * area), y, 0.028):
            box(c, x - 0.024, v - 0.024, x + 0.024, v + 0.024, SALT, None)
    dots(c, scatter(20, inside, 0.03), UREA, 0.032)
    for i, p in enumerate(pores):
        if i % 2 == 0:
            for y, s in ((b1, 1), (b0, -1)):
                c.arrow((p, y - s * 0.10), (p, y + s * 0.34), color=STRONG, width=1.6)
                dots(c, [(p, y + s * 0.42)], UREA, 0.032)
    # key
    dots(c, [(2.52, 0.17)], UREA, 0.036)
    say(c, 2.60, 0.17, "urea", pos="right", gap=0)
    box(c, 3.03, 0.145, 3.08, 0.195, SALT, None)
    say(c, 3.13, 0.17, "sodium", pos="right", gap=0)
    c.polygon(oval(3.80, 0.17, 0.10, 0.07, angle=30), fill=tint("dna", 0.45), color=VEIN, width=0.8)
    say(c, 3.95, 0.17, "protein", pos="right", gap=0)
    c.polygon(oval(4.64, 0.17, 0.13, 0.08), fill=BLOOD, color="#6E0B16", width=0.8)
    say(c, 4.81, 0.17, "red cell", pos="right", gap=0)
