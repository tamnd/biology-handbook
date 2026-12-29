"""F7, Chapter 15, fig:f7-15-chapter-map. The five sections in three rows."""

from _f7_15 import CELL, CODE, GLOW, axes, card, cell, inch, lines, say  # noqa: F401
from bhb.figlib import figure, tint

W, H = 1.86, 0.98


def two(c, x, y):
    c.segment((x - 0.5, y - 0.24), (x + 0.5, y - 0.24), width=0.9)
    for dx, f in ((-0.27, CELL), (0.27, GLOW)):
        c.path([(x + dx - 0.18, y - 0.24), (x + dx - 0.09, y - 0.1), (x + dx, y + 0.24), (x + dx + 0.09, y - 0.1), (x + dx + 0.18, y - 0.24)], closed=True, fill=f, width=0.9)
    c.segment((x, y - 0.24), (x, y + 0.29), color="accent", width=1.1, dash="dashed")


def row(c, x, y):
    c.segment((x - 0.6, y + 0.11), (x + 0.6, y + 0.11), color="muted", width=0.9)
    c.segment((x - 0.6, y - 0.13), (x + 0.6, y - 0.13), color="muted", width=0.9)
    for k in range(5):
        cell(c, x - 0.48 + 0.24 * k, y - 0.01, 0.075, fill=(GLOW, CELL, CELL, GLOW, CELL)[k], width=0.7)
    c.arrow((x - 0.02, y + 0.3), (x - 0.02, y - 0.27), color="signal", width=1.2)


def gate(c, x, y):
    a = axes(c, x - 0.42, y - 0.25, 0.85, 0.54, (0, 1), (0, 1))
    for u, v in ((0.08, 0.1), (0.15, 0.18), (0.12, 0.05), (0.5, 0.55), (0.6, 0.5), (0.55, 0.68), (0.68, 0.62), (0.62, 0.75), (0.46, 0.45), (0.94, 0.35)):
        c.point(a(u, v), r=1.4)
    c.polygon([a(0.38, 0.36), a(0.7, 0.4), a(0.82, 0.72), a(0.64, 0.92), a(0.4, 0.7)], color="accent", width=1.1)


def spill(c, x, y):
    c.segment((x - 0.55, y - 0.24), (x + 0.55, y - 0.24), width=0.9)
    for dx, k in ((-0.15, "plastid"), (0.17, "rna")):
        c.path([(x + dx - 0.34, y - 0.24), (x + dx - 0.16, y - 0.06), (x + dx - 0.04, y + 0.25), (x + dx + 0.06, y + 0.24), (x + dx + 0.19, y - 0.05), (x + dx + 0.36, y - 0.24)], color=k, width=1.3, smooth=True)


def look(c, x, y):
    for dx in (-0.3, 0.3):
        cell(c, x + dx, y, 0.2, fill=GLOW if dx < 0 else CELL)
    for u, v in ((-0.07, 0.06), (0.06, 0.05), (0.0, -0.08)):
        c.circle((x + 0.3 + u, y + v), 0.035, fill="#2E9E4F", color=None)


ROWS = [
    ("See|one cell", [("1", "a mean", two), ("2", "single file", row)]),
    ("Decide", [("3", "a gate", gate), ("4", "two colours", spill)]),
    ("Judge", [("5", "count or look", look)]),
]


@figure(
    "f7-15-chapter-map",
    size=(5.1, 3.5),
    alt=(
        "A map with five numbered boxes in three rows. See one cell: 1 a mean, with two peaks and a dashed line between them, "
        "2 single file, with cells in a stream. Decide: 3 a gate, a line round some dots, 4 two colours, two curves that "
        "overlap. Judge: 5 count or look, with an evenly green cell and one with spots."
    ))
def chapter_map(c):
    inch(c)
    for k, (title, stops) in enumerate(ROWS):
        y = -k * 1.2
        lines(c, (-0.02, y), title, pos="right", align="left", gap=0)
        for i, (n, words, icon) in enumerate(stops):
            x = 1.95 + i * 2.05
            card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
            c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
            icon(c, x + 0.05, y + 0.09)
            c.text((x, y - H / 2 + 0.12), r"\strut " + words)
            if i:
                c.arrow((x - 2.05 + W / 2 + 0.02, y), (x - W / 2 - 0.02, y), color="muted", width=1.2)
    for x, y in ((1.95, 0), (4.0, 0), (1.95, -1.2)):
        c.arrow((x, y - H / 2 - 0.03), (x, y - 1.2 + H / 2 + 0.03), color="muted", width=1.2)
