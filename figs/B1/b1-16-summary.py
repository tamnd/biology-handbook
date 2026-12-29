"""B1, Chapter 16, fig:b1-16-summary (summary.md). Four things that people do with microbes at work."""

from _b1_16 import CHEESE, GREY, PALE, WATER, bubbles, flake, head, rod, say, tank, w, yeast
from bhb.figlib import figure, tint

W, H = w(1), 3.30
P, Q = 2.56, 1.58


@figure("b1-16-summary", size=(W, H), aspect="equal",
        alt="Four panels. Choose a line: one cell in the accent colour set apart from grey cells, with an arrow to a vat. Set the place: a cut cheese with threads "
            "and rods on its rind. Keep the workers: a basin with flakes and an arrow that leads them back. Mind the surface: a small pale cube and a large dark "
            "one, each with an arrow of heat.")
def summary(c):
    c.view(0, W, 0, H)
    cells = [(0.02, H - 0.02 - Q), (W - 0.02 - P, H - 0.02 - Q), (0.02, 0.02), (W - 0.02 - P, 0.02)]
    for (x, y), name in zip(cells, ("Choose a line", "Set the place", "Keep the workers", "Mind the surface")):
        c.rounded_rect(x, y, x + P, y + Q, 0.08, fill="white", color="muted", width=0.8)
        head(c, x + P / 2, y + Q - 0.17, name)
    x, y = cells[0]
    for a, b, t in ((0.24, 0.30, 10), (0.50, 0.24, 80), (0.30, 0.56, 130), (0.58, 0.50, 40), (0.20, 0.84, 60), (0.50, 0.80, 0)):
        yeast(c, x + a, y + b, 0.20, t, fill=GREY)
    yeast(c, x + 1.02, y + 0.64, 0.24, 20, True, fill="accent")
    c.arrow((x + 1.26, y + 0.64), (x + 1.62, y + 0.64), color="ink", width=1.4)
    tank(c, x + 1.72, y + 0.14, x + 2.36, y + 1.14, 0.80)
    for a in range(4):
        for b in range(5):
            yeast(c, x + 1.84 + 0.135 * a, y + 0.26 + 0.135 * b, 0.105, 37 * a + 61 * b, fill=tint("accent", 0.35), width=0.4)
    x, y = cells[1]
    c.polygon([(x + 0.25, y + 0.16), (x + P - 0.25, y + 0.16), (x + P - 0.25, y + 0.62), (x + 0.25, y + 0.62)], fill=CHEESE, color="ink", width=0.9)
    for k in range(11):
        u = x + 0.38 + 0.18 * k
        c.spline([(u, y + 0.44), (u + 0.03, y + 0.62), (u - 0.02, y + 0.84), (u + 0.03, y + 1.02 - 0.06 * (k % 3))], color=tint("ink", 0.35), width=1.2)
    for k in range(10):
        rod(c, x + 0.47 + 0.18 * k, y + 0.69 + 0.05 * (k % 2), 0.13, 0.055, 25 * (-1) ** k, fill="accent", width=0.4)
    x, y = cells[2]
    c.polygon([(x + 0.30, y + 0.44), (x + 1.42, y + 0.44), (x + 1.42, y + 0.98), (x + 0.30, y + 0.98)], fill=WATER, color=None)
    for k, (a, b) in enumerate(((0.50, 0.62), (0.80, 0.80), (1.05, 0.60), (1.26, 0.82))):
        flake(c, x + a, y + b, 0.26, f"k{k}", 12, 1.6)
    bubbles(c, x + 0.36, x + 1.36, y + 0.48, y + 0.92, 14, "sb", 0.017)
    c.path([(x + 0.30, y + 1.06), (x + 0.30, y + 0.44), (x + 1.42, y + 0.44), (x + 1.42, y + 1.06)], color="ink", width=1.2)
    p = [(x + 1.66, y + 1.06), (x + 1.66, y + 0.74), (x + 1.92, y + 0.44), (x + 2.04, y + 0.44), (x + 2.30, y + 0.74), (x + 2.30, y + 1.06)]
    c.polygon([(x + 1.66, y + 0.98), *p[1:-1], (x + 2.30, y + 0.98)], fill=WATER, color=None)
    c.polygon([(x + 1.83, y + 0.545), (x + 1.92, y + 0.44), (x + 2.04, y + 0.44), (x + 2.13, y + 0.545)], fill=tint("ink", 0.40), color=None)
    c.path(p, color="ink", width=1.2)
    c.arrow((x + 1.44, y + 0.92), (x + 1.65, y + 0.92), color="ink", width=1.2)
    c.path([(x + 1.98, y + 0.40), (x + 1.98, y + 0.22), (x + 0.44, y + 0.22)], color="accent", width=1.6)
    c.arrow((x + 0.44, y + 0.22), (x + 0.44, y + 0.42), color="accent", width=1.6)
    x, y = cells[3]
    for a, s, pale in ((0.42, 0.26, 0.85), (1.12, 0.78, 0.25)):
        d = 0.28 * s
        q = [(x + a, y + 0.16), (x + a + s, y + 0.16), (x + a + s, y + 0.16 + s), (x + a, y + 0.16 + s)]
        c.polygon(q, fill=tint("accent", pale), color="ink", width=1.0)
        c.polygon([q[3], q[2], (q[2][0] + d, q[2][1] + d), (q[3][0] + d, q[3][1] + d)], fill=tint("accent", min(0.95, pale + 0.1)), color="ink", width=1.0)
        c.polygon([q[1], (q[1][0] + d, q[1][1] + d), (q[2][0] + d, q[2][1] + d), q[2]], fill=tint("accent", max(0, pale - 0.1)), color="ink", width=1.0)
        c.arrow((x + a + s + d + 0.03, y + 0.16 + 0.62 * s), (x + a + s + d + 0.27, y + 0.16 + 0.62 * s), color="ink", width=1.4)
