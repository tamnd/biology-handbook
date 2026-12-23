"""F2, Chapter 6, fig:chapter-map. Five stops: the net of bonds (the cause), then the four surprises that follow
from it, in the order the chapter takes them."""

import math

from _f2_06 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def net(c, x, y):
    pts = [(x - 0.18, y + 0.02), (x + 0.16, y + 0.12), (x + 0.04, y - 0.16), (x - 0.02, y + 0.16)]
    for p in pts:
        c.circle(p, 0.05, color="ink", width=0.7)
    for i in range(len(pts)):
        for j in range(i + 1, len(pts)):
            c.segment(pts[i], pts[j], color="muted", width=0.5, dash="dotted")


def pot_heat(c, x, y):
    c.segment((x - 0.2, y + 0.16), (x + 0.2, y + 0.16), color="ink", width=1.0)
    c.segment((x - 0.2, y + 0.16), (x - 0.16, y - 0.05), color="ink", width=0.9)
    c.segment((x + 0.2, y + 0.16), (x + 0.16, y - 0.05), color="ink", width=0.9)
    for dx in (-0.08, 0.0, 0.08):
        c.segment((x + dx, y - 0.14), (x + dx, y - 0.06), color="accent", width=0.9)


def strider(c, x, y):
    c.segment((x - 0.22, y), (x + 0.22, y), color="water", width=1.0)
    c.circle((x, y + 0.1), 0.06, fill=tint("ink", 0.5), color="ink", width=0.6)
    for dx in (-0.14, 0.14):
        c.segment((x, y + 0.1), (x + dx, y), color="ink", width=0.6)


def ice_block(c, x, y):
    c.segment((x - 0.22, y - 0.04), (x + 0.22, y - 0.04), color="water", width=1.0)
    c.polygon([(x - 0.1, y - 0.1), (x + 0.1, y - 0.1), (x + 0.1, y + 0.14), (x - 0.1, y + 0.14)],
              fill=tint("water", 0.85), color="water", width=0.7)


def shell(c, x, y):
    c.circle((x, y), 0.07, fill=tint("accent", 0.4), color="accent", width=0.8)
    for k in range(6):
        a = 2 * math.pi * k / 6
        c.circle((x + 0.17 * math.cos(a), y + 0.17 * math.sin(a)), 0.035, color="water", width=0.5)


STOPS = [
    (1.0, net, ["A net", "of bonds"], True),
    (3.2, pot_heat, ["Water holds", "heat"], False),
    (5.4, strider, ["The skin", "of water"], False),
    (7.6, ice_block, ["Ice that", "floats"], False),
    (9.8, shell, ["The shell", "around an ion"], False),
]


@figure("f2-06-chapter-map", size=(w(0.9), 2.3), aspect="auto",
        alt="A path with five stops, left to right, each with a small icon. A net of bonds, several circles joined by"
            " dotted lines. Water holds heat, a small pot over a flame. The skin of water, an insect standing on a"
            " water surface. Ice that floats, a block of ice on water. The shell around an ion, a central ion ringed"
            " by water molecules.")
def chapter_map(c):
    c.path([(0.4, 0), (10.4, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, title, cause in STOPS:
        c.point((x, 0), color="accent" if cause else "ink", r=2.2)
        icon(c, x, 0.95)
        for k, line in enumerate(title):
            c.text((x, -0.42 - 0.42 * k), line, pos="below", size="footnotesize")
