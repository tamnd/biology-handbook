"""C1, Chapter 5, fig:crawl-map. Two moves of a lipid in the bilayer set side by side: sideways drift, which is easy
and constant, and flip-flop across the sheet, which is rare and costly.

A schematic, not to scale. Sideways drift is the thin crooked arrow of the chapter; flip-flop is the thick arrow with
a cross. The rust accent marks the blocked crossing, the rare move. A membrane lipid makes about ten million sideways
steps a second but may take hours to flip to the other face (lagerholm2017)."""

import numpy as np  # noqa: F401

from _c1_kit import lines
from bhb.figlib import figure

from _c1_05 import CODE, bilayer, blocked_arrow, crooked_arrow, lipid  # noqa: F401

ACCENT = "accent"
W = 4.5  # about 0.85 of the text block (0.85 x 5.3 in)


@figure("c1-05-crawl-map", size=(W, 2.2),
        alt="A patch of bilayer. A thin crooked arrow runs sideways along one face, labelled easy, sideways drift, "
            "ten million steps a second. A thick blocked arrow points from the top face down through the oily middle "
            "to the bottom face, with a cross on it, labelled rare, flip-flop, hours. The crooked sideways arrow and "
            "the blocked crossing arrow sit side by side.")
def crawl_map(c):
    x0, x1 = 0.6, 8.4
    ym, length = 2.5, 0.8
    bilayer(c, x0, x1, ym, 0.72, length, head_r=0.14, tail_len=0.5, width=0.9)
    top, bot = ym + length, ym - length

    steps = 10_000_000                 # about ten million sideways steps a second
    assert steps == 10 ** 7

    # the easy move: sideways drift along the top face
    crooked_arrow(c, (1.4, top + 0.45), (4.6, top + 0.45), color="ink", width=1.1)
    lines(c, (3.0, top + 0.6), "easy: sideways drift\\\\ten million steps a second", pos="above")

    # the rare move: flip-flop, top face down through the oily middle to the bottom face
    xf = 7.34      # between two lipids
    blocked_arrow(c, (xf, top), (xf, bot), color="ink", width=2.4, cross=ACCENT)
    lines(c, (xf, top + 0.6), "rare: flip-flop\\\\hours", pos="above", color=ACCENT)
