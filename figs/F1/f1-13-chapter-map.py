"""F1, Chapter 13, fig:chapter-map. The path of the chapter: the size in base pairs, the gene count, the C-value,
the onion test, what fills a large genome, and the wrong ideas to watch for.
"""

from _f1_13 import w
from _f1_map import path_map, warning
from bhb.figlib import figure, tint


def rungs(c, x, y, s=0.16):
    c.segment((x - s * 0.5, y - s * 0.8), (x - s * 0.5, y + s * 0.8), width=0.8)
    c.segment((x + s * 0.5, y - s * 0.8), (x + s * 0.5, y + s * 0.8), width=0.8)
    for dy in (-0.5, 0.0, 0.5):
        c.segment((x - s * 0.5, y + s * dy), (x + s * 0.5, y + s * dy), color="muted", width=0.6)


def strip_genes(c, x, y, s=0.16):
    c.rounded_rect(x - s * 0.9, y - s * 0.3, x + s * 0.9, y + s * 0.3, s * 0.1, width=0.8)
    for dx in (-0.55, 0.1, 0.6):
        c.rounded_rect(x + s * dx, y - s * 0.3, x + s * (dx + 0.25), y + s * 0.3, s * 0.05, width=0.5, fill="ink")


def balance(c, x, y, s=0.16):
    c.segment((x, y - s * 0.8), (x, y + s * 0.7), width=0.8)
    c.segment((x - s * 0.3, y - s * 0.8), (x + s * 0.3, y - s * 0.8), width=0.8)
    c.segment((x - s * 0.7, y + s * 0.7), (x + s * 0.7, y + s * 0.7), width=0.8)
    for dx in (-0.7, 0.7):
        c.segment((x + s * dx, y + s * 0.7), (x + s * dx, y + s * 0.05), color="muted", width=0.6)
        c.segment((x + s * (dx - 0.3), y - s * 0.15), (x + s * (dx + 0.3), y - s * 0.15), width=0.8)
    c.spline([(x + s * (-0.95 + 0.0625 * k), y + s * (0.02 + 0.13 * (-1) ** k)) for k in range(9)], color="accent",
             width=0.8)                                                                       # the coil of DNA
    c.rounded_rect(x + s * 0.55, y - s * 0.15, x + s * 0.85, y + s * 0.12, s * 0.04, width=0.8)


def onion_bulb(c, x, y, s=0.16):
    ox, px = x - s * 0.42, x + s * 0.55
    c.spline([(ox, y + s * 0.75), (ox + s * 0.15, y + s * 0.35), (ox + s * 0.45, y - s * 0.15), (ox, y - s * 0.6),
              (ox - s * 0.45, y - s * 0.15), (ox - s * 0.15, y + s * 0.35)], width=0.9, closed=True,
             fill=tint("ink", 0.9))
    c.circle((px, y + s * 0.6), s * 0.2, width=0.9)
    c.segment((px, y + s * 0.4), (px, y - s * 0.15), width=0.9)
    c.segment((px - s * 0.28, y + s * 0.18), (px + s * 0.28, y + s * 0.18), width=0.9)
    for dx in (-0.2, 0.2):
        c.segment((px, y - s * 0.15), (px + s * dx, y - s * 0.65), width=0.9)


def strip_shaded(c, x, y, s=0.16):
    c.rounded_rect(x - s * 0.9, y - s * 0.3, x + s * 0.9, y + s * 0.3, s * 0.1, width=0.8, fill=tint("ink", 0.85))
    for dx in (-0.5, 0.35):
        c.rounded_rect(x + s * dx, y - s * 0.3, x + s * (dx + 0.18), y + s * 0.3, s * 0.05, width=0.5, fill="ink")


STOPS = [
    (rungs, ["Counting", "base pairs"]),
    (strip_genes, ["Counting", "genes"]),
    (balance, ["The", "C-value"]),
    (onion_bulb, ["The onion", "test"]),
    (strip_shaded, ["What fills a", "large genome"]),
    (warning, ["Wrong ideas", "to watch for"]),
]


@figure("f1-13-chapter-map", size=(w(0.9), 2.3), aspect="equal",
        alt="A path with six stops, in two rows, each read from left to right, each with a number and a small"
            " icon. One, counting base pairs, a short ladder of DNA rungs. Two, counting genes, a strip of DNA"
            " with a few marked blocks. Three, the C-value, a small balance weighing a coil of DNA. Four, the"
            " onion test, an onion beside a human figure. Five, what fills a large genome, a strip of DNA mostly"
            " shaded with a few genes. Six, wrong ideas to watch for, a warning triangle. The first three fix"
            " the three numbers, the fourth sets them against each other, the fifth explains the gap, and the"
            " last gives the cautions.")
def chapter_map(c):
    path_map(c, STOPS, fit=0.2)
