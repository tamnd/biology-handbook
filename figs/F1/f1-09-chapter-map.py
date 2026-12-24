"""F1, Chapter 9, fig:chapter-map. The path of the chapter: from the idea of an assembly line and its speed, through

the ribosome and the polymerases, to copying the genome and building a whole cell, and the wrong ideas to watch for.
"""

from _f1_09 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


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
    c.circle((x - s * 0.5, y), s * 0.6, width=1.0)
    c.circle((x + s * 0.5, y), s * 0.6, width=1.0)


def bars(c, x, y, s=0.16):
    for k, h in enumerate((0.6, 1.0, 1.5)):
        xx = x - s + k * s
        c.segment((xx, y - s), (xx, y - s + h * s), width=1.4)


def warning(c, x, y, s=0.26):
    c.path([(x, y + s), (x + s, y - s * 0.7), (x - s, y - s * 0.7), (x, y + s)], width=1.2, closed=True)
    c.text((x, y - 0.12), "!", size="footnotesize")


STOPS = [
    (1.0, line_bead, "1", ["The assembly", "line"]),
    (2.9, ribo, "2", ["The ribosome"]),
    (4.8, split, "3", ["The two", "polymerases"]),
    (6.7, loop_forks, "4", ["Copying the", "genome"]),
    (8.6, cell_clock, "5", ["Building", "a cell"]),
    (10.5, bars, "6", ["Across", "scales"]),
    (12.4, warning, "7", ["Wrong ideas", "to watch for"]),
]


@figure("f1-09-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with seven stops, left to right, each with a number and a small icon. One, the assembly line, a"
            " track with a bead added. Two, the ribosome, a two-part ribosome on a strand. Three, the polymerases, two"
            " strands splitting. Four, copying the genome, a circle with two forks. Five, building a cell, a dividing"
            " cell with a clock. Six, the speed of making across scales, a stack of bars. Seven, wrong ideas to watch"
            " for, a warning triangle. The first three learn the speeds, the next two use them, and the last two"
            " gather the chapter.")
def chapter_map(c):
    c.path([(0.4, 0), (13.0, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
