"""L1, Chapter 13, fig:l1-13-mixtures (07-what-diversity-does.md). Two species by themselves and mixed, with made-up numbers."""

from _l1_13 import CODE, lines, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.75
K = 0.0042         # inches for one gram
BARS = [(["A by", "itself"], 400, 0), (["B by", "itself"], 0, 200), (["expected", "mixture"], 200, 100), (["mixture 1:", "both gain"], 240, 150), (["mixture 2:", "A takes all"], 380, 10)]


@figure("l1-13-mixtures", size=(W, H), aspect="equal",
        alt="Five bars of dry mass in grams for one square metre. A by itself has 400 and B by itself 200. The expected mixture has 200 of A and 100 of B, together 300. Mixture 1 has 240 of A and 150 of B, together 390. Mixture 2 has 380 of A and"
            " 10 of B, together 390. A dashed line at 400 marks the better species by itself.")
def mixtures(c):
    c.view(0, W, 0, H)
    y0 = 0.55
    c.segment((0.1, y0), (W - 0.05, y0), color="ink", width=0.8)
    c.path([(0.1, y0 + 400 * K), (W - 0.05, y0 + 400 * K)], color="muted", width=0.9, dash="dashed")
    for n, (name, a, b) in enumerate(BARS):
        x = 0.28 + 1.03 * n
        s = 0.58
        if a:
            c.polygon([(x, y0), (x + s, y0), (x + s, y0 + a * K), (x, y0 + a * K)], fill=tint("series1", 0.55), color="ink", width=0.8)
            c.text((x + s / 2, y0 + a * K / 2), f"\\strut A {a}")
        if b:
            c.polygon([(x, y0 + a * K), (x + s, y0 + a * K), (x + s, y0 + (a + b) * K), (x, y0 + (a + b) * K)], fill=tint("series2", 0.55), color="ink", width=0.8)
            if b > 50:
                c.text((x + s / 2, y0 + (a + b / 2) * K), f"\\strut B {b}")
            else:
                c.text((x + s, y0 + a * K - 0.12), f"\\strut B {b}", pos="right", gap=2)
        if a and b:
            c.text((x + s / 2, y0 + (400 * K + 0.03 if a + b > 350 else (a + b) * K)), f"\\strut {a + b}", pos="above", gap=1)
        lines(c, x + s / 2, 0.39, name)
    c.text((0.1, 2.62), "\\strut dry mass, grams for one square metre", pos="right", gap=0, color="mutedtext")
