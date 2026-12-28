"""C1, Chapter 4, fig:lab-setup. Cut thin, dry warm not hot, weigh the same pieces each day. Not to scale."""

from _c1_kit import Part, inches, lines
from _c1_04 import STORE, WATER

from bhb.figlib import figure, tint
from bhb.figlib.bio import not_to_scale

CODE = "C1"

MASSES = [27, 11, 7, 6]      # the column of masses in grams that fall over the days, as the notebook in fig:lab-plot


def _cut(c):
    c.polygon([(-1, 0), (8, 0), (7.5, 0.9), (-0.5, 0.9)], fill=tint("membrane", 0.5), color="ink", width=0.6)      # the board
    for i in range(5):
        x = 0.1 + i * 0.85
        c.polygon([(x, 0.9), (x + 0.5, 0.9), (x + 0.45, 2.9), (x + 0.05, 2.9)], fill=tint(STORE, 0.4), color="ink",
                  width=0.5)      # a slice
    c.spline([(5.4, 0.92), (6.7, 0.92), (7.2, 1.8), (6.6, 3.0), (5.4, 3.0), (5.4, 2.0)], closed=True, fill=tint(STORE, 0.55),
             color="ink", width=0.6)      # the rest of the potato
    c.polygon([(4.55, 1.0), (4.95, 1.5), (4.95, 5.4), (4.55, 5.4)], fill="white", color="ink", width=0.6)      # the blade
    c.rounded_rect(4.45, 5.4, 5.05, 7.6, 0.2, fill="ink", color="ink", width=0.6)      # the handle


def _dry(c):
    c.polygon([(-0.5, 0), (7.5, 0), (7.0, 1.2), (0, 1.2)], fill=tint(WATER, 0.2), color="ink", width=0.6)      # the tray
    c.segment((-0.3, 2.2), (7.3, 2.2), color="ink", width=1.0)      # the rack
    for x in (0.2, 6.8):
        c.segment((x, 1.2), (x, 2.2), color="ink", width=0.8)
    for i in range(4):
        c.rounded_rect(0.4 + i * 1.65, 2.25, 1.75 + i * 1.65, 2.75, 0.2, fill=tint(STORE, 0.45), color="ink", width=0.5)


def _weigh(c):
    c.polygon([(-0.5, 0), (4.5, 0), (4.0, 1.4), (0, 1.4)], fill=tint("membrane", 0.4), color="ink", width=0.6)      # the base
    c.polygon([(0.0, 1.8), (4.0, 1.8), (4.4, 2.3), (-0.4, 2.3)], fill=tint(WATER, 0.25), color="ink", width=0.6)      # the pan
    c.segment((2.0, 1.4), (2.0, 1.8), color="ink", width=1.6)
    c.rounded_rect(1.3, 2.35, 2.7, 2.85, 0.2, fill=tint(STORE, 0.45), color="ink", width=0.5)      # a slice on the pan
    c.circle((2.0, 0.7), 0.45, fill="white", color="ink", width=0.5)      # the dial
    c.segment((2.0, 0.7), (2.25, 1.0), color="ink", width=0.5)


def _notebook(c):
    """A column of masses that fall over the days."""
    c.polygon([(0, 0), (6.9, 0), (6.9, 6.6), (0, 6.6)], fill="white", color="ink", width=0.6)
    for i, m in enumerate(MASSES):
        y = 5.75 - i * 1.6
        c.text((0.1, y), rf"\text{{day }}{i}", pos="right", color="mutedtext")
        c.text((6.8, y), rf"{m}\,\text{{g}}", pos="left", color="ink")


@figure("c1-04-lab-setup", size=(4.8, 1.85), alt="Three scenes, not to scale. Left, a potato cut into thin even slices on a board, with a knife. Middle, "
            "the slices on a rack over a tray in a warm airy place, labelled airing cupboard or oven on its lowest "
            "setting. Right, a kitchen scale with a slice on it, and a notebook with a column of masses that fall "
            "over the days.")
def lab_setup(c):
    inches(c, 4.8, 1.85)
    s, foot = 0.118, 0.52
    _cut(Part(c, (0.14, foot), s))
    _dry(Part(c, (1.62, foot), s))
    _weigh(Part(c, (3.0, foot), s))
    _notebook(Part(c, (3.84, foot), s))
    for x, words in ((0.55, "cut thin\\\\even slices"), (2.03, "warm and airy,\\\\not hot"), (3.24, "weigh the\\\\same pieces")):
        lines(c, (x, foot), words, pos="below", gap=4)
    lines(c, (2.03, foot + 0.5), "airing cupboard or oven\\\\on its lowest setting", pos="above", color="mutedtext")
    not_to_scale(c, (4.25, 0.24), pos="below")
