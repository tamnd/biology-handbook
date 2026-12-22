"""C1, Chapter 10, fig:across-scales (07-the-same-trick-at-every-size.md). Five stops on a line of sizes, from one
motor to a whole arm. The same trick at every size: fuel turned into a step in one direction, a long smooth arrow set
against the short crooked arrow of a random walk. Not to scale across the stops. Our own drawing."""

import numpy as np

from bhb.figlib import FULL, figure, tint
from bhb.figlib.bio import not_to_scale

from _c1_10 import THREAD, PLASTID, MEMBRANE, WATER, crooked, smooth_arrow, ground

CODE = "C1"

STEP_NM = 8.0        # the step of a single motor, nanometres (svoboda1993)
TRANSPORT = 1.0      # transport inside a cell, about a micrometre a second (maday2014)
CRAWL = 18.0         # a white blood cell crawls about 18 micrometres a minute (skoge2016)

GAP = 8.5            # the gap between stops


def contrast(c, x, y):
    """The short crooked arrow of a random walk, set below the ordered motion of the stop."""
    crooked(c, (x - 1.0, y), (x + 0.4, y + 0.3), amp=0.18, width=0.8)


def motor_stop(c, x, y):
    """One motor taking an 8 nm step along a filament."""
    c.segment((x - 2.2, y - 1.0), (x + 2.2, y - 1.0), color=THREAD, width=1.4)
    for dx in (-0.5, 0.5):
        c.circle((x + dx, y - 0.2), 0.3, fill=tint(THREAD, 0.5), color=THREAD, width=0.6)
        c.segment((x + dx, y - 0.45), (x + dx, y - 1.0), color=THREAD, width=0.8)
    smooth_arrow(c, (x - 0.9, y + 0.9), (x + 1.3, y + 0.9), color="accent", width=1.4)
    c.label((x, y + 0.9), r"8\ \mathrm{nm}", pos="above", color="accent", size="footnotesize")


def chloroplast_stop(c, x, y):
    """A chloroplast carried round a cell at a few micrometres a second."""
    c.circle((x, y), 2.0, fill=tint(MEMBRANE, 0.1), color=MEMBRANE, width=1.1)
    c.circle((x + 1.0, y + 0.6), 0.5, fill=tint(PLASTID, 0.5), color=PLASTID, width=0.8)
    c.path([(x - 1.2, y - 1.0), (x - 1.4, y + 0.6), (x, y + 1.3), (x + 1.3, y + 0.5)],
           color="accent", width=1.3, arrow="->", smooth=True)
    c.label((x, y + 2.1), r"1\ \mu\mathrm{m/s}", pos="above", color="accent", size="footnotesize")


def crawl_stop(c, x, y):
    """A white blood cell crawling along a surface at about 18 micrometres a minute."""
    ground(c, x - 2.2, x + 2.4, y - 1.4)
    blob = [(x - 1.8, y - 1.4), (x - 1.6, y + 0.2), (x - 0.4, y + 0.9), (x + 1.0, y + 0.6),
            (x + 1.9, y - 0.2), (x + 2.0, y - 1.4)]
    c.path(blob, color=MEMBRANE, width=1.0, fill=tint(MEMBRANE, 0.15), closed=True, smooth=True)
    smooth_arrow(c, (x - 0.6, y - 0.4), (x + 1.8, y - 0.4), color="accent", width=1.4)
    c.label((x + 0.3, y + 1.3), r"18\ \mu\mathrm{m/min}", pos="above", color="accent", size="footnotesize")


def muscle_stop(c, x, y):
    """A muscle fibre, a few centimetres long, shortening."""
    c.rounded_rect(x - 2.4, y - 0.8, x + 2.4, y + 0.8, 0.5, fill=tint(THREAD, 0.18), color=THREAD, width=1.0)
    for sx in np.linspace(x - 1.9, x + 1.9, 9):
        c.segment((sx, y - 0.8), (sx, y + 0.8), color=THREAD, width=0.5)
    smooth_arrow(c, (x - 1.4, y + 1.6), (x - 2.4, y + 1.6), color="accent", width=1.3)
    smooth_arrow(c, (x + 1.4, y + 1.6), (x + 2.4, y + 1.6), color="accent", width=1.3)
    c.text((x, y - 1.4), "a muscle fibre", pos="below", color="ink", size="footnotesize")


def arm_stop(c, x, y):
    """A whole arm lifting."""
    sh = (x - 1.6, y - 1.2)
    el = (x - 0.2, y + 0.4)
    wr = (x + 1.8, y + 0.2)
    c.segment(sh, el, color=MEMBRANE, width=3.0)
    c.segment(el, wr, color=MEMBRANE, width=3.0)
    c.circle(el, 0.28, fill="white", color=MEMBRANE, width=0.8)
    c.arc(el, 1.6, -10, 60, color="accent", width=1.3, arrow="->")
    c.text((x, y - 1.8), "an arm lifts", pos="below", color="ink", size="footnotesize")


@figure("c1-10-across-scales", size=(FULL, 2.6), aspect="equal",
        alt="Five stops on a line of sizes, left to right, not to scale. One motor taking an 8 nanometre step along a "
            "filament. A chloroplast carried round a cell at about one micrometre a second. A white blood cell "
            "crawling along a surface at 18 micrometres a minute. A striped muscle fibre shortening. A whole arm "
            "lifting. At each stop a long rust-red smooth arrow marks the ordered motion, set against a short crooked "
            "arrow for a random walk.")
def across_scales(c):
    assert STEP_NM == 8.0 and TRANSPORT == 1.0 and CRAWL == 18.0
    y = 0.0
    xs = [i * GAP for i in range(5)]
    c.segment((xs[0] - 3.0, y - 4.4), (xs[-1] + 3.0, y - 4.4), color="muted", width=0.5)
    motor_stop(c, xs[0], y)
    chloroplast_stop(c, xs[1], y)
    crawl_stop(c, xs[2], y)
    muscle_stop(c, xs[3], y)
    arm_stop(c, xs[4], y)
    for x in xs:
        contrast(c, x, y - 2.9)
    c.text((xs[2], y - 3.9), "the short crooked arrow is a random walk, going nowhere",
           pos="center", color="mutedtext", size="footnotesize")
    not_to_scale(c, (xs[-1] + 3.0, y - 3.9), pos="left")
