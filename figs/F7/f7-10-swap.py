"""F7, Chapter 10, fig:f7-10-swap. A reporter gene in four steps: the switch of one gene in front of another."""

from _f7_10 import BLUE, CELL, CODE, GREEN, ORANGE, SHADE, barrel, inch, lines, rays, say  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4


def dna(c, x0, x1, y, switch=0.62, green=False, low=0.09):
    """A line of DNA with a striped switch and a gene behind it."""
    c.segment((x0, y), (x1, y), color="muted", width=2.4)
    a, b = x0 + 0.12, x0 + 0.12 + switch
    c.polygon([(a, y - low), (b, y - low), (b, y + low), (a, y + low)], fill=tint(ORANGE, 0.5), color=ORANGE, width=1.0)
    for k in range(1, 6):
        u = a + (b - a) * k / 6
        c.segment((u, y - low), (u, y + low), color=ORANGE, width=0.8)
    g, h = b + 0.12, x1 - 0.1
    col = GREEN if green else BLUE
    c.polygon([(g, y - low), (h - 0.16, y - low), (h - 0.16, y - 1.7 * low), (h, y), (h - 0.16, y + 1.7 * low), (h - 0.16, y + low), (g, y + low)], fill="white" if green else tint(col, 0.45), color=col, width=1.2)
    return (a + b) / 2, (g + h) / 2


@figure(
    "f7-10-swap",
    size=(5.29, 3.2),
    panels=4,
    cols=2,
    alt=(
        "Four panels. a: a line of DNA with a striped orange switch and a blue gene behind it. b: the same switch, now with the green gene of the glowing protein behind it. "
        "c: a cell with the new DNA; a dark round protein sits on the switch, and three green barrels with rays float in the cell. d: another cell with the same DNA; nothing sits on the switch and there is no barrel."
    ))
def swap(a, b, c, d):
    a.caption, b.caption, c.caption, d.caption = "the gene at home", "the swap", "in a touch cell", "in another cell"
    for q in (a, b, c, d):
        inch(q, 2.55, 1.28)
    m, g = dna(a, 0.1, 2.45, 0.62)
    say(a, m, 0.96, "switch")
    say(a, g, 0.96, "touch gene")
    m, g = dna(b, 0.1, 2.45, 0.62, green=True)
    say(b, m, 0.96, "switch")
    say(b, g, 0.96, "gene of GFP")
    for q, on in ((c, True), (d, False)):
        q.rounded_rect(0.06, 0.04, 2.49, 1.24, 0.3, fill=CELL, color="ink", width=1.3)
        m, g = dna(q, 0.2, 2.35, 0.34, switch=0.58, green=True)
        if on:
            q.circle((m, 0.54), 0.13, fill="ink", color="ink", width=0.8)
            for x, y in ((1.1, 0.86), (1.52, 0.9), (1.94, 0.84)):
                rays(q, x, y, 0.15, 0.21)
                barrel(q, x, y, 0.21)
