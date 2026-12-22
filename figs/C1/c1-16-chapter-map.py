"""C1, Chapter 16, fig:chapter-map. The path through the chapter, six stops and the lab. No scale."""

import numpy as np

from bhb.figlib import WIDE, figure

import _c1_16 as k

CODE = "C1"

BW, BH = 2.7, 1.0      # the size of a stop box


def box(c, at, number, accent=False):
    cx, cy = at
    col = "accent" if accent else "ink"
    c.rounded_rect(cx - BW / 2, cy - BH / 2, cx + BW / 2, cy + BH / 2, 0.22, color=col,
                   width=1.3 if accent else 0.8, fill="#F6F6F4")
    c.circle((cx - BW / 2, cy + BH / 2), 0.28, color=col, width=0.8, fill="white")
    c.label((cx - BW / 2, cy + BH / 2), str(number), pos="center", color=col, size="footnotesize")


def icon_egg(c, at):
    c.circle(at, 0.30, color="accent", width=0.9)
    c.circle((at[0] - 0.08, at[1] + 0.05), 0.11, color="accent", width=0.7)


def icon_genes(c, at):
    cx, cy = at
    c.rounded_rect(cx - 0.33, cy - 0.06, cx - 0.03, cy + 0.06, 0.05, color=k.OFF, width=0.7, fill="#E3E3E3")
    c.rounded_rect(cx + 0.06, cy - 0.06, cx + 0.36, cy + 0.06, 0.05, color=k.LIT, width=0.9)
    k.tick(c, (cx + 0.21, cy + 0.2), s=0.28)


def icon_stem(c, at):
    cx, cy = at
    c.circle((cx + 0.04, cy), 0.21, color=k.STEM, width=0.9)
    c.arc((cx + 0.04, cy + 0.24), 0.2, 200, -10, color=k.STEM, width=0.8, arrow="->")


def icon_ladder(c, at):
    cx, cy = at
    for i, w in enumerate((0.40, 0.30, 0.20, 0.10)):
        y = cy + 0.26 - i * 0.17
        c.segment((cx - w, y), (cx + w, y), color="ink", width=0.8)


def icon_tree(c, at):
    cx, cy = at
    c.segment((cx - 0.34, cy), (cx, cy), color="ink", width=0.8)
    for dy in (-0.26, 0, 0.26):
        c.segment((cx, cy), (cx + 0.3, cy + dy), color="ink", width=0.7)


def icon_back(c, at):
    cx, cy = at
    c.arc((cx, cy), 0.26, -30, 190, color="muted", width=0.9, arrow="->")


@figure("c1-16-chapter-map", size=(WIDE, 3.0),
        alt="A path with six stops in two rows and a lab below. One egg, many cells leads to the same DNA read "
            "differently, drawn in the accent, then to stem cells. The path drops to potency, then the blood family "
            "tree, then making a stem cell. The lab hangs below the blood family tree.")
def chapter_map(c):
    top, bot = 0.0, -2.7
    xs = (0.0, 3.7, 7.4)
    n1, n2, n3 = (xs[0], top), (xs[1], top), (xs[2], top)
    n4, n5, n6 = (xs[2], bot), (xs[1], bot), (xs[0], bot)
    lab = (xs[1], bot - 2.3)
    c.arrow((n1[0] + BW / 2, top), (n2[0] - BW / 2, top), color="muted")
    c.arrow((n2[0] + BW / 2, top), (n3[0] - BW / 2, top), color="muted")
    c.arrow((n3[0], top - BH / 2), (n4[0], bot + BH / 2), color="muted")
    c.arrow((n4[0] - BW / 2, bot), (n5[0] + BW / 2, bot), color="muted")
    c.arrow((n5[0] - BW / 2, bot), (n6[0] + BW / 2, bot), color="muted")
    c.segment((n5[0], bot - BH / 2), (lab[0], lab[1] + BH / 2), color="muted", width=0.6, dash="dashed")
    boxes = ((n1, 1, icon_egg), (n2, 2, icon_genes), (n3, 3, icon_stem),
             (n4, 4, icon_ladder), (n5, 5, icon_tree), (n6, 6, icon_back), (lab, 7, None))
    for at, num, icon in boxes:
        box(c, at, num, accent=(num == 2))
        if icon:
            icon(c, (at[0] + 0.15, at[1]))
    names = (((xs[0], top), "one egg, many cells"), ((xs[1], top), "same DNA, read differently"),
             ((xs[2], top), "stem cells"), ((xs[2], bot), "potency"),
             ((xs[1], bot), "the blood family tree"), ((xs[0], bot), "making a stem cell"))
    for at, words in names:
        c.text((at[0], at[1] + BH / 2), words, pos="above", gap=3)
    c.text((lab[0], lab[1] - BH / 2), "the lab", pos="below", gap=3)
