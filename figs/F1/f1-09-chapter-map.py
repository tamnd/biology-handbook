"""F1, Chapter 9, fig:chapter-map. The path of the chapter: from the idea of an assembly line and its speed, through
the ribosome and the polymerases, to copying the genome and building a whole cell, and the wrong ideas to watch for.
"""

from _f1_09 import w
from _f1_map import path_map, warning
from bhb.figlib import figure


def line_bead(c, x, y, s=0.16):
    c.segment((x - s, y - s * 0.6), (x + s, y - s * 0.6), width=0.9)
    c.rounded_rect(x - s * 0.3, y + s * 0.1, x + s * 0.3, y + s * 0.7, s * 0.12, width=0.9)


def ribo(c, x, y, s=0.16):
    c.segment((x - s, y - s * 0.8), (x + s, y - s * 0.8), width=0.8)
    c.circle((x, y - s * 0.1), s * 0.55, width=0.9)
    c.circle((x, y + s * 0.5), s * 0.34, width=0.9)


def split(c, x, y, s=0.16):
    c.segment((x, y - s), (x, y), width=1.0)
    c.segment((x, y), (x - s * 0.8, y + s), width=1.0)
    c.segment((x, y), (x + s * 0.8, y + s), width=1.0)


def loop_forks(c, x, y, s=0.17):
    c.circle((x, y), s * 0.85, width=1.0)
    c.point((x, y + s * 0.85), r=1.6)
    c.point((x, y - s * 0.85), r=1.6)


def cell_clock(c, x, y, s=0.16):
    c.circle((x - s * 0.95, y), s * 0.35, width=1.0)
    c.circle((x - s * 0.35, y), s * 0.35, width=1.0)
    c.circle((x + s * 0.65, y), s * 0.48, width=1.0)
    c.segment((x + s * 0.65, y), (x + s * 0.65, y + s * 0.34), width=0.8)
    c.segment((x + s * 0.65, y), (x + s * 0.88, y), width=0.8)


def bars(c, x, y):
    for dx, h in ((-0.1, 0.09), (0.0, 0.16), (0.1, 0.26)):
        c.segment((dx, -0.13), (dx, -0.13 + h), width=1.6)


STOPS = [
    (line_bead, ["The assembly", "line"]),
    (ribo, ["The ribosome"]),
    (split, ["The two", "polymerases"]),
    (loop_forks, ["Copying the", "genome"]),
    (cell_clock, ["Building", "a cell"]),
    (bars, ["Across", "scales"]),
    (warning, ["Wrong ideas", "to watch for"]),
]


@figure("f1-09-chapter-map", size=(w(0.9), 2.3), aspect="equal",
        alt="A path with seven stops, in two rows, each read from left to right, each with a number and a small"
            " icon. One, the assembly line, a track with a bead added. Two, the ribosome, a two-part ribosome on"
            " a strand. Three, the polymerases, two strands splitting. Four, copying the genome, a circle with"
            " two forks. Five, building a cell, a dividing cell with a clock. Six, the speed of making across"
            " scales, a stack of bars. Seven, wrong ideas to watch for, a warning triangle. The first three"
            " learn the speeds, the next two use them, and the last two gather the chapter.")
def chapter_map(c):
    path_map(c, STOPS, fit=0.25)
