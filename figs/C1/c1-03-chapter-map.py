"""C1, Chapter 3, fig:chapter-map. The path through the chapter, five stops and the lab. No scale."""

import numpy as np

from _c1_kit import lines
from bhb.figlib import WIDE, figure

import _c1_03 as k

CODE = "C1"

BW, BH = 1.7, 1.25     # the size of a stop box


def box(c, at, number, accent=False):
    cx, cy = at
    col = "accent" if accent else "ink"
    c.rounded_rect(cx - BW / 2, cy - BH / 2, cx + BW / 2, cy + BH / 2, 0.25, color=col,
                   width=1.3 if accent else 0.8, fill=k.CYTO if accent else "#F6F6F4")
    c.circle((cx - BW / 2, cy + BH / 2), 0.32, color=col, width=0.8, fill="white")
    c.label((cx - BW / 2, cy + BH / 2), str(number), pos="center", color=col, size="footnotesize")


def name(c, at, words, pos="below"):
    c.text(at, words, pos=pos)


def icon_membrane(c, at):
    c.circle(at, 0.42, color=k.MEMBRANE, width=1.0)
    c.circle(at, 0.30, color=k.MEMBRANE, width=0.6)


def icon_two(c, at):
    cx, cy = at
    c.rounded_rect(cx - 0.6, cy - 0.12, cx - 0.2, cy + 0.12, 0.12, color="ink", width=0.7)
    c.circle((cx + 0.14, cy), 0.33, color="ink", width=0.7)
    c.circle((cx + 0.14, cy), 0.12, color="accent", width=0.0, fill="accent")


def icon_tree(c, at):
    cx, cy = at
    c.segment((cx, cy - 0.4), (cx, cy - 0.1), color="ink", width=0.8)
    for dx in (-0.35, 0, 0.35):
        c.segment((cx, cy - 0.1), (cx + dx, cy + 0.4), color="ink", width=0.8)


def icon_ruler(c, at):
    cx, cy = at
    c.segment((cx - 0.5, cy), (cx + 0.5, cy), color="ink", width=0.9)
    for dx in (-0.5, -0.25, 0, 0.25, 0.5):
        c.segment((cx + dx, cy), (cx + dx, cy + 0.18), color="ink", width=0.6)


def icon_scales(c, at):
    cx, cy = at
    for r in (0.18, 0.30, 0.44):
        c.arc((cx, cy), r, -70, 70, color="ink", width=0.7)


def icon_flask(c, at):
    cx, cy = at
    c.path([(cx - 0.12, cy + 0.4), (cx - 0.12, cy + 0.05), (cx - 0.38, cy - 0.4), (cx + 0.38, cy - 0.4),
            (cx + 0.12, cy + 0.05), (cx + 0.12, cy + 0.4)], color="ink", width=0.8)
    c.segment((cx - 0.26, cy - 0.12), (cx + 0.26, cy - 0.12), color=k.STORE, width=1.2)


@figure("c1-03-chapter-map", size=(WIDE, 2.3),
        alt="A path with five stops. What every cell has leads to Two floor plans in the middle, drawn in the accent. "
            "From the middle two arrows go out, one to The three domains and one to Sizes and genomes, which both lead "
            "on to Across scales. The lab hangs below the middle.")
def chapter_map(c):
    n1, n2, n3, n4, n6 = (0, 0), (4.6, 0), (9.2, 2.6), (9.2, -2.6), (13.8, 0)
    lab = (4.6, -3.4)
    c.arrow(n1, (n2[0] - BW / 2, n2[1]), color="muted")
    c.arrow((n2[0] + BW / 2, n2[1] + 0.2), (n3[0] - BW / 2, n3[1]), color="muted")
    c.arrow((n2[0] + BW / 2, n2[1] - 0.2), (n4[0] - BW / 2, n4[1]), color="muted")
    c.arrow((n3[0] + BW / 2, n3[1]), (n6[0], n6[1] + BH / 2), color="muted")
    c.arrow((n4[0] + BW / 2, n4[1]), (n6[0] - BW / 2, n6[1] - 0.25), color="muted")
    c.segment((n2[0], n2[1] - BH / 2), (lab[0], lab[1] + BH / 2), color="muted", width=0.5, dash="dashed")
    for at, num, icon in ((n1, 1, icon_membrane), (n2, 2, icon_two), (n3, 3, icon_tree),
                          (n4, 4, icon_ruler), (n6, 6, icon_scales), (lab, 5, icon_flask)):
        box(c, at, num, accent=(num == 2))
        icon(c, (at[0] + 0.25, at[1]))
    name(c, (n1[0], n1[1] - BH / 2), "what every cell has")
    lines(c, (n2[0], n2[1] + BH / 2 + 0.35), "two floor\\\\plans", pos="above")
    name(c, (n3[0], n3[1] + BH / 2 + 0.35), "the three domains", pos="above")
    name(c, (n4[0], n4[1] - BH / 2), "sizes and genomes")
    lines(c, (n6[0], n6[1] - BH / 2), "across\\\\scales", pos="below")
    name(c, (lab[0], lab[1] - BH / 2), "the lab")
