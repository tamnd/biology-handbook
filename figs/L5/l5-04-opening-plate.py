"""L5, Chapter 4, fig:l5-04-opening-plate (index.md). One line of an old notebook and three things that it leaves open: the
date, the hour and the place. A drawing, not to scale."""

import numpy as np

from _l5_04 import DARK, FAINT, GREEN, GREY, PALE, SOFT, WOOD, ask, clock, moth, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.3


def leaf(c, x, y, day, month):
    c.rounded_rect(x - 0.4, y - 0.42, x + 0.4, y + 0.42, 0.04, color="ink", width=0.9, fill=PALE)
    c.polygon([(x - 0.385, y + 0.2), (x + 0.385, y + 0.2), (x + 0.385, y - 0.40), (x - 0.385, y - 0.40)], fill="white", color=None)
    c.segment((x - 0.4, y + 0.2), (x + 0.4, y + 0.2), color="ink", width=0.7)
    c.text((x, y + 0.3), r"\strut " + month)
    c.text((x, y - 0.11), r"\strut\textbf{" + day + "}")


def school(c, x, y):
    c.polygon([(x - 0.17, y - 0.1), (x + 0.17, y - 0.1), (x + 0.17, y + 0.08), (x - 0.17, y + 0.08)], fill=tint(WOOD, 0.45), color="ink", width=0.7)
    c.polygon([(x - 0.21, y + 0.08), (x + 0.21, y + 0.08), (x, y + 0.2)], fill=tint(WOOD, 0.15), color="ink", width=0.7)
    c.segment((x, y + 0.2), (x, y + 0.36), color="ink", width=0.7)
    c.polygon([(x, y + 0.36), (x + 0.12, y + 0.32), (x, y + 0.27)], fill=DARK, color=None)


@figure("l5-04-opening-plate", size=(W, H), aspect="equal",
        alt="A drawing. In the middle lies an open notebook with a drawn moth and one line in red: 3/4, 6.10, moth on the"
            " white flowers by the school. On the left two calendar leaves, 4 March and 3 April. At the top right a clock at"
            " ten past six between a sun and a moon. At the bottom right a map with two schools and a tree. Beside each"
            " of the three stands a red question mark.")
def plate(c):
    c.view(0, W, 0, H)
    c.rounded_rect(1.2, 0.18, 3.62, 3.12, 0.06, color="ink", width=1.0, fill=FAINT)
    c.rounded_rect(1.32, 0.24, 3.56, 3.06, 0.04, color=GREY, width=0.7, fill="white")
    for k in range(11):
        c.circle((1.26, 0.45 + 0.24 * k), 0.035, color="ink", width=0.7, fill="white", n=16)
    moth(c, 2.44, 2.3, 1.45, fill=tint(WOOD, 0.45), detail=True)
    for y in (1.29, 1.02, 0.75, 0.48):
        c.segment((1.45, y), (3.45, y), color=tint("water", 0.6), width=0.6)
    c.text((1.47, 1.40), r"\strut 3/4, 6.10, moth on the", pos="right", color="accent")
    c.text((1.47, 1.13), r"\strut white flowers by the school", pos="right", color="accent")
    leaf(c, 0.52, 2.55, "4", "March")
    leaf(c, 0.52, 0.85, "3", "April")
    ask(c, 0.52, 1.7, 0.36)
    clock(c, 4.45, 2.5, 0.33, 6, 10)
    c.circle((3.86, 2.86), 0.1, color="ink", width=0.8, fill=tint("accent", 0.75), n=30)
    for k in range(8):
        a = np.radians(45 * k)
        c.segment((3.86 + 0.14 * np.cos(a), 2.86 + 0.14 * np.sin(a)), (3.86 + 0.19 * np.cos(a), 2.86 + 0.19 * np.sin(a)), color="ink", width=0.8)
    t = np.radians(np.linspace(-110, 110, 30))
    c.polygon([(4.97 + 0.15 * np.cos(a), 2.86 + 0.15 * np.sin(a)) for a in t] + [(4.96 + 0.07 * np.cos(a), 2.86 + 0.141 * np.sin(a)) for a in t[::-1]],
              fill=SOFT, color="ink", width=0.7)
    ask(c, 5.03, 2.36, 0.36)
    x0, y0, x1, y1 = 3.78, 0.35, 5.2, 1.72
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], fill=tint("plastid", 0.88), color="ink", width=0.9)
    for road in ([(x0, 0.86), (4.3, 0.95), (4.75, 0.93), (x1, 1.05)], [(4.36, y1), (4.42, 1.3), (4.40, 0.95), (4.56, y0)]):
        c.spline(road, color="muted", width=5.0)
        c.spline(road, color="white", width=3.6)
    school(c, 4.07, 1.17)
    school(c, 4.93, 0.52)
    c.polygon(sh.blob(0.17, 0.16, rough=0.12, n=40) + np.array([4.92, 1.42]), fill=tint(GREEN, 0.3), color="ink", width=0.7)
    c.segment((4.92, 1.27), (4.92, 1.16), color="ink", width=1.6)
    ask(c, 4.17, 0.6, 0.34)
