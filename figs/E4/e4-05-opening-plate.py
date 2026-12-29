"""E4, Chapter 5, fig:e4-05-opening-plate. A tuft of Bangiomorpha from Somerset Island, arctic Canada. Our own drawing after the
descriptions in butterfield2000 and gibson2018: a holdfast of a few cells, one row of flat cells less than 50 micrometres wide,
and a wider part whose cells are divided into wedges. One inch is 200 micrometres. The tuft is restored."""

from _e4_05 import RED, bar, cut, red_thread, w
from bhb.figlib import figure, tint

W, H = w(1), 3.5


@figure("e4-05-opening-plate", size=(W, H), aspect="equal",
        alt="A tuft of six upright threads of flat cells on a dark surface, each with a wider foot. Four are one cell wide and two "
            "have a wider upper part with cells divided lengthwise. On the right a round cut with eight wedge-shaped cells.")
def opening_plate(c):
    c.view(0, W, 0, H)
    c.polygon([(0.05, 0.12), (3.62, 0.12), (3.62, 0.44), (2.9, 0.47), (2.0, 0.43), (1.0, 0.47), (0.05, 0.44)], fill=tint("muted", 0.35),
              color="muted", width=0.8)
    red_thread(c, 1.28, 0.44, 1.55, 0.085, lean=-0.42)
    red_thread(c, 2.72, 0.45, 1.20, 0.080, lean=0.28)
    red_thread(c, 0.98, 0.45, 0.95, 0.075, lean=-0.30)
    red_thread(c, 2.45, 0.44, 2.00, 0.090, lean=0.38)
    red_thread(c, 1.62, 0.44, 2.72, 0.095, wide_from=0.52, wide_half=0.165, lean=-0.22)
    red_thread(c, 2.05, 0.44, 2.95, 0.100, wide_from=0.45, wide_half=0.180, lean=0.12)
    x, y, r = 4.42, 2.45, 0.60
    c.segment((2.36, 2.62), (x - r, y + 0.10), color="muted", width=0.7, dash="dashed")
    cut(c, x, y, r, 8, width=1.0)
    c.text((x, y + r + 0.14), "a cut across, larger", pos="center")
    c.text((0.04, 3.10), "cells cut into wedges", pos="right")
    c.segment((0.85, 2.99), (1.32, 2.66), color="ink", width=0.5)
    c.text((3.55, 1.16), "one row of cells", pos="right")
    c.segment((3.52, 1.18), (2.93, 1.25), color="ink", width=0.5)
    c.text((3.55, 0.80), "the holdfast", pos="right")
    c.segment((3.52, 0.79), (2.90, 0.53), color="ink", width=0.5)
    bar(c, 4.35, 0.40, 0.5, r"100 \textmu m")
