"""G2, Chapter 7, fig:g2-07-chapter-map. The seven sections in three rows."""

import math

from _g2_07 import BASE, CODE, GO, PLUM, RNA, SHADE, card, inch, lines, stop_sign  # noqa: F401
from bhb.figlib import BACK, figure, tint

W, H = 1.36, 0.98


def boxes(c, x, y, fills, step=0.14, r=0.06, h=0.08):
    for k, fill in enumerate(fills):
        c.rounded_rect(x + k * step - r, y - h, x + k * step + r, y + h, 0.015, fill=fill, color="ink", width=0.8)


def words(c, x, y):
    boxes(c, x - 0.45, y, [tint("rna", 0.5)] * 2)
    boxes(c, x + 0.1, y, [tint("rna", 0.5)] * 3)


def faults(c, x, y):
    c.segment((x - 0.5, y - 0.1), (x + 0.42, y - 0.1), color=RNA, width=2.4)
    for dx, up in ((-0.25, True), (0.17, False)):
        c.segment((x + dx - 0.07, y + 0.1), (x + dx + 0.07, y + 0.1), color="ink", width=1.6)
        if up:
            c.segment((x + dx, y + 0.03), (x + dx, y + 0.17), color="ink", width=1.6)


def tube(c, x, y):
    t = [math.pi + k * math.pi / 12 for k in range(13)]
    low = [(x + 0.11 * math.cos(a), y - 0.12 + 0.11 * math.sin(a)) for a in t]
    c.path([(x - 0.11, y + 0.06), *low, (x + 0.11, y + 0.06)], color=None, fill=tint("rna", 0.6), closed=True)
    c.path([(x - 0.11, y + 0.24), *low, (x + 0.11, y + 0.24)], color="ink", width=1.0)
    c.segment((x - 0.15, y + 0.24), (x + 0.15, y + 0.24), color="ink", width=1.2)


def wheel(c, x, y):
    for r in (0.25, 0.16, 0.07):
        c.circle((x, y), r, fill="white", color="ink", width=0.8)
    for k in range(16):
        a = k * math.pi / 8
        p = 0.07 if k % 4 == 0 else 0.16
        c.segment((x + p * math.cos(a), y + p * math.sin(a)), (x + 0.25 * math.cos(a), y + 0.25 * math.sin(a)), width=0.6)


def marks(c, x, y):
    c.segment((x - 0.5, y - 0.1), (x + 0.42, y - 0.1), color=RNA, width=2.4)
    c.path([(x - 0.4, y - 0.02), (x - 0.4, y + 0.2), (x - 0.2, y + 0.09)], color="ink", width=0.8, closed=True, fill=GO)
    stop_sign(c, x + 0.26, y + 0.09, 0.1)


def frames(c, x, y):
    for k in range(3):
        for i in range(3):
            c.rounded_rect(x - 0.46 + k * 0.09 + i * 0.27, y + 0.1 - k * 0.15, x - 0.22 + k * 0.09 + i * 0.27, y + 0.2 - k * 0.15, 0.015,
                           fill=tint("muted", 0.4 + 0.2 * k), color="ink", width=0.7)


def mitochondrion(c, x, y):
    c.rounded_rect(x - 0.42, y - 0.2, x + 0.34, y + 0.2, 0.2, fill=tint("energy", 0.8), color="ink", width=1.0)
    n = 33
    c.path([(x - 0.3 + 0.52 * k / (n - 1), y + 0.11 * math.sin(k * math.pi / 4)) for k in range(n)], color="energy", width=1.1, smooth=True)


ROWS = [
    ("Count", [("1", "how long is a word", words), ("2", "add and take away", faults)]),
    ("Read", [("3", "the first word", tube), ("4", "the other words", wheel), ("5", "start and stop", marks)]),
    ("Compare", [("6", "three frames", frames), ("7", "a second code", mitochondrion)]),
]


@figure(
    "g2-07-chapter-map",
    size=(5.29, 3.5),
    alt=(
        "A map with seven numbered boxes in three rows. Count: 1 how long is a word, with two and three small boxes, and 2 "
        "add and take away, with a plus and a minus sign on a strip. Read: 3 the first word, with a tube, 4 the other words, "
        "with a small wheel, and 5 start and stop, with a green and a red mark on a strip. Compare: 6 three frames, with "
        "three shifted rows of blocks, and 7 a second code, with a mitochondrion. Arrows lead from row to row."
    ))
def chapter_map(c):
    inch(c)
    for k, (title, stops) in enumerate(ROWS):
        y = -k * 1.2
        lines(c, (-0.02, y), title, pos="right", align="left", gap=0)
        for i, (n, name, icon) in enumerate(stops):
            x = 1.52 + i * 1.44
            card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
            c.text((x - W / 2 + 0.12, y + H / 2 - 0.13), r"\textbf{" + n + "}")
            icon(c, x + 0.05, y + 0.1)
            c.text((x, y - H / 2 + 0.13), r"\strut " + name)
        if k < 2:
            for x in (1.52, 2.96):
                c.arrow((x, y - H / 2 - 0.03), (x, y - 1.2 + H / 2 + 0.03), color="muted", width=1.2)
