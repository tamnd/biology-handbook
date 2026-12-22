"""C1, Chapter 9, fig:endosymbiont-story (04-once-free-bacteria.md). Two rows of three frames, read left to right. The
top row makes a mitochondrion: a large cell meets a rod-shaped bacterium, wraps it in a pouch of its own membrane, and
the bacterium becomes a lodger with two skins and its own DNA ring. The bottom row makes a chloroplast the same way
from a green cyanobacterium. The double skin comes from the swallowing; the inner skin is the lodger's own. Not to
scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_09 import DNA, GREEN, INNER, OUTER, bacterium, dna_ring

CODE = "C1"


def host(c, cx, cy, w, h):
    c.rounded_rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 0.25,
                   color=OUTER, width=1.4, fill=tint("muted", 0.95))


def pouch(c, cx, cy, r):
    c.arc((cx, cy), r, -120, 120, color=OUTER, width=1.6)


def lodger(c, cx, cy, length, width, green=False):
    inner = GREEN if green else INNER
    c.rounded_rect(cx - length / 2 - 0.06, cy - width / 2 - 0.06, cx + length / 2 + 0.06, cy + width / 2 + 0.06,
                   width / 2, color=OUTER, width=1.4)
    c.rounded_rect(cx - length / 2, cy - width / 2, cx + length / 2, cy + width / 2, width / 2,
                   color=inner, width=1.3, fill=tint(GREEN if green else "muted", 0.82 if green else 0.9))
    if green:
        for fx in np.linspace(cx - 0.22 * length, cx + 0.22 * length, 3):
            c.segment((fx, cy - 0.2 * width), (fx, cy + 0.2 * width), color=GREEN, width=1.1)
    dna_ring(c, (cx, cy), 0.1, width=1.0, double=False)


@figure("c1-09-endosymbiont-story", size=(5.08, 3.5),
        alt="Two rows, each with three frames. The top row: a large cell meets a small rod-shaped bacterium; the "
            "large cell wraps the bacterium in a pouch of its own membrane; the bacterium now sits inside with two "
            "skins and becomes a mitochondrion. The bottom row: a cell that already has a mitochondrion meets a green "
            "cyanobacterium; it wraps it the same way; the green bacterium becomes a chloroplast. Each final body "
            "keeps a small DNA ring inside.")
def endosymbiont_story(c):
    xs = [0.0, 2.1, 4.2]
    y_top, y_bot = 1.1, -1.1
    fw, fh = 1.8, 1.7
    for row, y in ((0, y_top), (1, y_bot)):
        green = row == 1
        for x in xs:
            c.rounded_rect(x - fw / 2, y - fh / 2, x + fw / 2, y + fh / 2, 0.08, color="light", width=0.8)
        host(c, xs[0], y, 1.1, 1.1)
        bacterium(c, xs[0] + 0.5, y, 0.5, 0.2, dna=False, green=green)
        host(c, xs[1], y, 1.1, 1.1)
        bacterium(c, xs[1], y, 0.5, 0.22, dna=False, green=green)
        pouch(c, xs[1], y, 0.5)
        lodger(c, xs[2], y, 0.7, 0.34, green=green)
        c.text((x, y), "", pos="center")
    c.text((xs[0], y_top + fh / 2 + 0.05), "1  meet", pos="above")
    c.text((xs[1], y_top + fh / 2 + 0.05), "2  wrap", pos="above")
    c.text((xs[2], y_top + fh / 2 + 0.05), "3  become", pos="above")
    c.text((xs[0] - fw / 2 - 0.1, y_top), "mitochondrion", pos="left")
    c.text((xs[0] - fw / 2 - 0.1, y_bot), "chloroplast", pos="left")
    c.text((xs[2], y_top - fh / 2 - 0.08), "inner = old bacterial skin,", pos="below")
    c.text((xs[2], y_top - fh / 2 - 0.3), "outer = from the host", pos="below")
    c.text((xs[1], y_bot - fh / 2 - 0.3), "not to scale", pos="below", color="muted")
