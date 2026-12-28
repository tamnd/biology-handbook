"""E1, Chapter 12, fig:e1-12-warbler-ring (03-a-sea-cut-in-two.md). The ring of the greenish warbler as a sketch, after
the account of Irwin, Irwin and Price 2001 and Alcaide et al. 2014. The song marks show the idea and are not recordings."""

import math

from _e1_12 import CODE, GREY, PALE, WARM, ellipse, sheet, w, words  # noqa: F401
from bhb.figlib import figure

CX, CY, RX, RY = 6.35, 4.05, 3.35, 2.2


def at(deg, k=1.0):
    a = math.radians(deg)
    return CX + k * RX * math.cos(a), CY + k * RY * math.sin(a)


def rising(c, x, y, n):
    """A song of n notes that climb."""
    for k in range(n):
        c.segment((x + 0.24 * k, y + 0.07 * k), (x + 0.24 * k + 0.12, y + 0.07 * k + 0.2), color="accent", width=1.6)


def zigzag(c, x, y, n):
    """A song of n notes that go up and down."""
    pts = [(x + 0.15 * k, y + (0.24 if k % 2 else 0.0)) for k in range(n)]
    c.path(pts, color="accent", width=1.6)


@figure("e1-12-warbler-ring", size=(w(0.95), 8.2 / 2.54), aspect="equal",
        alt="A drawing of a ring of forest around a bare high plateau. Five patches of the ring carry names: west"
            " Siberia at the upper left, west Himalaya at the lower left, Himalaya at the bottom, central China at the"
            " lower right and east Siberia at the upper right. Next to each patch, small marks stand for the song: two"
            " short marks at the bottom, more marks with a rising pattern on the left side, and more marks with a"
            " zigzag pattern on the right side. At the top, where the two ends meet, a sign reads: do not answer each"
            " other's songs. A broken line at the right marks a gap in north China, and a broken line at the lower left"
            " marks an old break.")
def warbler_ring(c):
    sheet(c, 12.75, 8.2)
    ellipse(c, CX, CY, 2.35, 1.35, fill=PALE, edge="muted", width=0.7)
    words(c, CX, CY + 0.22, "high plateau of Tibet")
    words(c, CX, CY - 0.22, "no trees")
    # the ring runs from the gap in the east over the north, the west and the south; two halves overlap in the north
    west = [at(d) for d in range(84, 271, 3)]
    east1 = [at(d) for d in range(270, 341, 3)]
    east2 = [at(d) for d in range(12, 100, 3)]
    for pts in (west, east1, east2):
        c.path(pts, color="ink", width=15)
    for pts in (west, east1, east2):
        c.path(pts, color=WARM if pts is west else GREY, width=13.4)
    for d in (213,):
        c.path([at(d, 0.84), at(d, 1.2)], color="ink", width=1.6, dash="dashed")
    x, y = at(-4, 1.0)
    c.path([(x - 0.35, y), (x + 0.35, y)], color="ink", width=1.6, dash="dashed")
    words(c, x + 0.5, y + 0.23, "gap in the", pos="right")
    words(c, x + 0.5, y - 0.23, "forest", pos="right")
    words(c, 0.1, 1.9, "old break", pos="right")
    c.segment((1.85, 2.0), (at(213, 1.2)[0] - 0.08, at(213, 1.2)[1] - 0.03), color="muted", width=0.6)
    words(c, 2.35, 6.25, "west Siberia", pos="left")
    rising(c, 0.75, 5.25, 6)
    words(c, 2.65, 3.95, "west Himalaya", pos="left")
    rising(c, 1.0, 3.1, 4)
    words(c, CX, 1.12, "Himalaya")
    for k in range(2):
        c.segment((CX - 0.16 + 0.24 * k, 0.5), (CX - 0.04 + 0.24 * k, 0.7), color="accent", width=1.6)
    words(c, 9.45, 2.15, "central China", pos="right")
    zigzag(c, 9.7, 1.5, 6)
    words(c, 9.75, 6.25, "east Siberia", pos="right")
    zigzag(c, 9.95, 5.4, 11)
    words(c, CX, 7.75, "do not answer each other's songs")
    c.path([(CX - 1.0, 6.85), (CX - 0.45, 7.3), (CX + 0.45, 7.3), (CX + 1.0, 6.85)], color="ink", width=1.0, arrow="<->")
