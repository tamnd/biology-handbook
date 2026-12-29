"""L1, Chapter 13, fig:l1-13-spray-test (05-enemies-near-the-mother-tree.md). One station of the test in Belize, and what the sprays did [@bagchi2014]."""

from _l1_13 import CODE, beetle, lines, seedling, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.55
S = 0.62           # the side of a plot of one square metre in the drawing
PLOTS = [(1.02, 1.32, "water"), (1.86, 1.32, "fungicide 1"), (1.02, 0.36, "insecticide"), (1.86, 0.36, "fungicide 2")]


@figure("l1-13-spray-test", size=(W, H), aspect="equal",
        alt="Left: one station from above, with three round seed traps in a column and four square plots with seedlings, labelled water, fungicide 1, insecticide and fungicide 2. Right: three bars for the diversity of kinds, with the seedlings"
            " under water set to 100. Seeds in the traps 50, seedlings under water 100, seedlings under fungicide 1 84.")
def spray(c):
    c.view(0, W, 0, H)
    for y in (0.5, 1.15, 1.8):
        c.circle((0.42, y), 0.2, fill="white", color="ink", width=1.0)
        for q in (-0.1, 0, 0.1):
            h = (0.04 - q * q) ** 0.5
            c.segment((0.42 + q, y - h), (0.42 + q, y + h), color="muted", width=0.4)
            c.segment((0.42 - h, y + q), (0.42 + h, y + q), color="muted", width=0.4)
        for q, r in ((-0.06, 0.05), (0.07, -0.04), (0.01, -0.11)):
            c.circle((0.42 + q, y + r), 0.025, fill="ink", color="ink", width=0.3)
    c.text((0.42, 2.14), "\\strut seed traps")
    kinds = [(0.14, 0.12), (0.34, 0.3), (0.5, 0.1), (0.16, 0.38), (0.5, 0.4)]
    for x, y, name in PLOTS:
        c.polygon([(x, y), (x + S, y), (x + S, y + S), (x, y + S)], fill=tint("plastid", 0.88), color="ink", width=0.9)
        for k, (p, q) in enumerate(kinds):
            seedling(c, x + p, y + q, 0.17, fill=tint("plastid", (0.2, 0.7, 0.45, 0.2, 0.7)[k]), width=0.5)
        c.text((x + S / 2, y - 0.11), "\\strut " + name)
    c.text((1.75, 2.14), "\\strut four plots of 1 m²")
    x0, y0, k = 3.12, 0.62, 0.0135
    c.segment((x0 - 0.05, y0), (W - 0.02, y0), color="ink", width=0.8)
    for n, (name, v, f) in enumerate(((["seeds"], 50, tint("muted", 0.6)), (["seedlings,", "water"], 100, tint("muted", 0.3)), (["seedlings,", "fungicide 1"], 84, "accent"))):
        a = x0 + 0.05 + 0.75 * n
        c.polygon([(a, y0), (a + 0.46, y0), (a + 0.46, y0 + k * v), (a, y0 + k * v)], fill=f, color="ink", width=0.7)
        c.text((a + 0.23, y0 + k * v), f"\\strut {v}", pos="above", gap=1)
        lines(c, a + 0.23, 0.46, name)
    c.text((4.18, 2.37), "\\strut diversity, water = 100", color="mutedtext")
