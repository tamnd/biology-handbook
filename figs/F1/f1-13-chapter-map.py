"""F1, Chapter 13, fig:chapter-map. The path of the chapter: the size in base pairs, the gene count, the C-value,

the onion test, what fills a large genome, and the wrong ideas to watch for.
"""

from _f1_13 import CODE, w  # noqa: F401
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
    c.segment((x, y - s * 0.7), (x, y + s * 0.7), width=0.8)
    c.segment((x - s * 0.7, y + s * 0.7), (x + s * 0.7, y + s * 0.7), width=0.8)
    c.circle((x - s * 0.7, y + s * 0.35), s * 0.3, width=0.7)
    c.circle((x + s * 0.7, y + s * 0.35), s * 0.3, width=0.7)


def onion_bulb(c, x, y, s=0.16):
    c.path([(x, y + s * 0.9), (x + s * 0.6, y), (x + s * 0.35, y - s * 0.8), (x - s * 0.35, y - s * 0.8),
            (x - s * 0.6, y), (x, y + s * 0.9)], width=0.9, closed=True, fill=tint("ink", 0.9))
    c.segment((x, y + s * 0.9), (x, y + s * 1.2), width=0.6)


def strip_shaded(c, x, y, s=0.16):
    c.rounded_rect(x - s * 0.9, y - s * 0.3, x + s * 0.9, y + s * 0.3, s * 0.1, width=0.8, fill=tint("ink", 0.85))
    for dx in (-0.5, 0.35):
        c.rounded_rect(x + s * dx, y - s * 0.3, x + s * (dx + 0.18), y + s * 0.3, s * 0.05, width=0.5, fill="ink")


def warning(c, x, y, s=0.26):
    c.path([(x, y + s), (x + s, y - s * 0.7), (x - s, y - s * 0.7), (x, y + s)], width=1.2, closed=True)
    c.text((x, y - 0.12), "!", size="footnotesize")


STOPS = [
    (1.0, rungs, "1", ["Counting", "base pairs"]),
    (3.3, strip_genes, "2", ["Counting", "genes"]),
    (5.6, balance, "3", ["The", "C-value"]),
    (7.9, onion_bulb, "4", ["The onion", "test"]),
    (10.2, strip_shaded, "5", ["What fills a", "large genome"]),
    (12.5, warning, "6", ["Wrong ideas", "to watch for"]),
]


@figure("f1-13-chapter-map", size=(w(0.9), 2.1), aspect="auto",
        alt="A path with six stops, left to right, each with a number and a small icon. One, counting base pairs, a"
            " short ladder of DNA rungs. Two, counting genes, a strip of DNA with a few marked blocks. Three, the"
            " C-value, a small balance weighing DNA. Four, the onion test, an onion bulb. Five, what fills a large"
            " genome, a shaded strip with a few genes. Six, wrong ideas to watch for, a warning triangle. The first"
            " three fix the three numbers, the fourth sets them against each other, the fifth explains the gap, and"
            " the last gives the cautions.")
def chapter_map(c):
    c.path([(0.4, 0), (13.1, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.95), 0.33, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.95)
        c.text((x, 0.4), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
