"""C1, Chapter 13, fig:opening-division. The opening plate of index.md. One round animal cell filmed through a
division, in eight frames left to right, with a clock reading above each. A drawing of our own, schematic, not to
scale. We cannot embed a film, so this is a drawn schematic of a time-lapse of a dividing animal cell."""

import numpy as np

from bhb.figlib import FULL, figure

from _c1_13 import CHROMO, ENVELOPE, FOLLOW, POLE, chromo_rod, chromo_x, nucleus, pole

CODE = "C1"

TIMES = (0, 10, 20, 30, 40, 50, 60, 80)
DX = 1.2        # the gap between two frames
R = 0.42        # the radius of the cell


def miniclock(c, center, minutes):
    """A small clock face with one hand set by the time, and the reading in minutes below it."""
    x, y = center
    c.circle(center, 0.17, color="ink", width=0.8)
    a = 90 - (minutes % 60) / 60.0 * 360.0
    c.segment(center, (x + 0.13 * np.cos(np.radians(a)), y + 0.13 * np.sin(np.radians(a))), color="ink", width=1.0)
    c.text((x, y - 0.3), f"{minutes}", pos="below", color="muted", math=False, size="footnotesize")


@figure("c1-13-opening-division", size=(FULL, 1.95),
        alt="Eight frames of one animal cell in a row, filmed down a microscope, with a clock above each reading from "
            "0 to 80 minutes. In the first the cell is round with a clear nucleus. The nucleus fades and short paired "
            "rods appear, then the membrane is gone and the rods scatter near two poles. The rods line up in a tight "
            "row across the middle, then split into two groups that move to the ends. The cell pinches in the middle, "
            "forms two new nuclei, and parts into two round cells, each with a nucleus.")
def opening_division(c):
    for i, t in enumerate(TIMES):
        x = i * DX
        miniclock(c, (x, 1.0), t)

    def xs(i):
        return i * DX

    # 0: round cell, clear nucleus with loose chromatin
    nucleus(c, (xs(0), 0), 0.24)
    for dy in (-0.08, 0.06):
        c.polyline([(xs(0) - 0.12, dy), (xs(0) - 0.02, dy + 0.06), (xs(0) + 0.08, dy - 0.04), (xs(0) + 0.14, dy + 0.03)],
                   color=CHROMO, width=0.9)
    _ring(c, xs(0))

    # 10: nucleus fading, short paired rods appearing
    nucleus(c, (xs(1), 0), 0.28, dashed=True, fill=False)
    chromo_x(c, (xs(1) - 0.12, 0.05), h=0.12, spread=0.07, width=2.0)
    chromo_x(c, (xs(1) + 0.12, -0.05), h=0.12, spread=0.07, color=FOLLOW, width=2.2)
    _ring(c, xs(1))

    # 20: membrane gone, rods scattered, two faint poles
    pole(c, (xs(2), 0.34), reach=0.16)
    pole(c, (xs(2), -0.34), reach=0.16)
    chromo_x(c, (xs(2) - 0.14, 0.04), h=0.12, spread=0.07, width=2.0)
    chromo_x(c, (xs(2) + 0.1, 0.1), h=0.12, spread=0.07, color=FOLLOW, width=2.2)
    chromo_x(c, (xs(2) + 0.02, -0.12), h=0.12, spread=0.07, width=2.0)
    _ring(c, xs(2))

    # 30: a tight row across the middle (metaphase)
    pole(c, (xs(3) - 0.34, 0), reach=0.14)
    pole(c, (xs(3) + 0.34, 0), reach=0.14)
    for dy, col in ((0.16, CHROMO), (0.0, FOLLOW), (-0.16, CHROMO)):
        chromo_x(c, (xs(3), dy), h=0.07, spread=0.06, color=col, width=2.0)
    _ring(c, xs(3))

    # 40: two groups moving apart (anaphase)
    pole(c, (xs(4) - 0.34, 0), reach=0.14)
    pole(c, (xs(4) + 0.34, 0), reach=0.14)
    for dy, col in ((0.14, CHROMO), (0.0, FOLLOW), (-0.14, CHROMO)):
        chromo_rod(c, (xs(4) - 0.18, dy), h=0.1, color=col, width=2.0)
        chromo_rod(c, (xs(4) + 0.18, dy), h=0.1, color=col, width=2.0)
    _ring(c, xs(4))

    # 50: two groups at the ends, a shallow furrow
    for s in (-1, 1):
        for dy, col in ((0.12, CHROMO), (0.0, FOLLOW), (-0.12, CHROMO)):
            chromo_rod(c, (xs(5) + s * 0.22, dy), h=0.09, color=col, width=2.0)
    _ring(c, xs(5), furrow=0.08)

    # 60: deep furrow, two new nuclei forming
    for s in (-1, 1):
        nucleus(c, (xs(6) + s * 0.22, 0), 0.16)
    _ring(c, xs(6), furrow=0.26)

    # 80: two separate round daughter cells, each with a nucleus
    for s in (-1, 1):
        c.circle((xs(7) + s * 0.3, 0), 0.3, color="ink", width=1.3, fill=None)
        nucleus(c, (xs(7) + s * 0.3, 0), 0.13)


def _ring(c, x, furrow=0.0):
    """The cell membrane, a round ring at x, pinched in by `furrow` at the middle when a furrow has formed."""
    if furrow <= 0:
        c.circle((x, 0), R, color="ink", width=1.3, fill=None)
        return
    a = np.linspace(0, 2 * np.pi, 120)
    rx = R - furrow * np.exp(-((np.cos(a)) ** 2) * 6) * np.sign(np.abs(np.sin(a)))
    pts = [(x + R * np.cos(t), (R - furrow * np.exp(-(np.sin(t) ** 2) * 8)) * np.sin(t)) for t in a]
    c.polygon(pts, color="ink", width=1.3, fill=None)
