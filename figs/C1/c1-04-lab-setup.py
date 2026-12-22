"""C1, Chapter 4, fig:lab-setup. Cut thin, dry warm not hot, weigh the same pieces each day. Not to scale."""

from _c1_04 import STORE, WATER

from bhb.figlib import figure, tint
from bhb.figlib.bio import not_to_scale

CODE = "C1"

MASSES = [27, 11, 7, 6]      # the column of masses in grams that fall over the days, as the notebook in fig:lab-plot


@figure("c1-04-lab-setup", size=(4.7, 3.0), aspect="equal",
        alt="Three scenes, not to scale. Left, a potato cut into thin even slices on a board, with a knife. Middle, "
            "the slices on a rack over a tray in a warm airy place, labelled airing cupboard or oven on its lowest "
            "setting. Right, a kitchen scale with a slice on it, and a notebook with a column of masses that fall "
            "over the days.")
def lab_setup(c):
    _cut(c, 0.0)
    _dry(c, 13.0)
    _weigh(c, 25.0)
    not_to_scale(c, (30.0, -3.2), pos="left")


def _cut(c, x):
    c.polygon([(x - 1, 0), (x + 8, 0), (x + 7.5, 1.2), (x - 0.5, 1.2)], fill=tint("membrane", 0.5), color="ink",
              width=0.6)      # the board
    for i in range(5):
        bx = x + 0.6 + i * 1.0
        c.polygon([(bx, 1.2), (bx + 0.7, 1.2), (bx + 0.6, 3.0), (bx + 0.1, 3.0)], fill=tint(STORE, 0.4), color="ink",
                  width=0.5)      # a slice
    c.polygon([(x + 5.7, 1.2), (x + 7.2, 1.2), (x + 6.8, 3.4), (x + 6.1, 3.4)], fill=tint(STORE, 0.55), color="ink",
              width=0.6)      # the rest of the potato
    c.polygon([(x + 2.2, 4.4), (x + 3.4, 5.6), (x + 1.0, 5.6)], fill=tint(WATER, 0.3), color="ink", width=0.6)
    c.segment((x + 1.0, 5.6), (x - 0.8, 7.0), color="ink", width=1.4)      # the knife handle
    c.text((x + 3.5, -1.2), r"\text{cut thin even slices}", pos="below", color="ink")


def _dry(c, x):
    c.polygon([(x - 0.5, 0), (x + 7.5, 0), (x + 7.0, 1.4), (x, 1.4)], fill=tint(WATER, 0.2), color="ink",
              width=0.6)      # the tray
    c.segment((x - 0.3, 2.6), (x + 7.3, 2.6), color="ink", width=0.8)      # the rack
    for i in range(6):
        c.segment((x - 0.1 + i * 1.3, 2.2), (x - 0.1 + i * 1.3, 3.0), color="muted", width=0.5)
    for i in range(4):
        c.circle((x + 0.8 + i * 1.7, 3.2), 0.6, fill=tint(STORE, 0.45), color="ink", width=0.5)      # slices on top
    c.text((x + 3.5, -1.2), r"\text{warm and airy, not hot}", pos="below", color="ink")
    c.text((x + 3.5, 5.4), r"\text{airing cupboard or oven}", pos="center", color="mutedtext")
    c.text((x + 3.5, 4.3), r"\text{on its lowest setting}", pos="center", color="mutedtext")


def _weigh(c, x):
    c.polygon([(x - 0.5, 0), (x + 4.5, 0), (x + 4.0, 1.0), (x, 1.0)], fill=tint("membrane", 0.4), color="ink",
              width=0.6)      # the base
    c.polygon([(x + 0.3, 1.0), (x + 3.7, 1.0), (x + 3.4, 1.8), (x + 0.6, 1.8)], fill=tint(WATER, 0.25), color="ink",
              width=0.6)      # the pan
    c.circle((x + 2.0, 2.3), 0.6, fill=tint(STORE, 0.45), color="ink", width=0.5)      # a slice on the pan
    c.circle((x + 3.2, 0.5), 0.35, color="ink", width=0.5)      # the dial
    # the notebook: a column of masses that fall over the days
    nx, ny = x + 6.5, 6.0
    c.polygon([(nx, ny), (nx + 7.0, ny), (nx + 7.0, ny - 6.0), (nx, ny - 6.0)], fill="white", color="ink", width=0.6)
    for i, m in enumerate(MASSES):
        y = ny - 1.1 - i * 1.3
        c.text((nx + 0.5, y), rf"\text{{day }}{i}", pos="right", color="mutedtext")
        c.text((nx + 6.5, y), rf"{m}\,\text{{g}}", pos="left", color="ink")
    c.text((x + 2.0, -1.2), r"\text{weigh the same pieces}", pos="below", color="ink")
