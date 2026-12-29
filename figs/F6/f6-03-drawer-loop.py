"""F6, Chapter 3, fig:f6-03-drawer-loop (02-ten-thousand-seeds-in-a-loop.md). The loop over the drawer as a round trip."""

import numpy as np

from _f6_03 import CASE, bean, box, drawer, question, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.20
CX, CY, R = 2.62, 1.62, 1.00


def ring(c, a0, a1, **kw):
    t = np.radians(np.linspace(a0, a1, 40))
    c.path(np.stack([CX + R * np.cos(t), CY + R * np.sin(t)], axis=1), color="accent", width=2.0, arrow="->", **kw)


def balance(c, x, y):
    """A small kitchen balance with a bean on it; (x, y) is the middle of its foot."""
    c.polygon([(x - 0.27, y), (x + 0.27, y), (x + 0.22, y + 0.17), (x - 0.22, y + 0.17)], fill=CASE, color="ink", width=0.9)
    c.polygon([(x - 0.09, y + 0.045), (x + 0.09, y + 0.045), (x + 0.09, y + 0.125), (x - 0.09, y + 0.125)], fill="white", color="ink", width=0.5)
    c.path([(x - 0.27, y + 0.21), (x + 0.27, y + 0.21)], color="ink", width=1.6)
    bean(c, x, y + 0.31, 0.28, 0, k=0.8)


@figure("f6-03-drawer-loop", size=(W, H), aspect="equal",
        alt="On the left an open drawer full of beans. An arrow leads to a round path with three stations. At the top a bean on a balance, marked weigh the next bean. On the right the question more than 350? At the bottom a box with the "
            "name heavy that holds a number, marked add 1 if yes. The path returns to the top. From the top a second arrow leaves to the right, marked no bean left, to a sheet with the words 4983 beans.")
def loop(c):
    c.view(0, W, 0, H)
    drawer(c, 0.08, 1.98, 1.24, 0.72, count=24)
    c.arrow((1.42, 2.52), (2.20, 2.60), width=1.2)
    ring(c, 62, 17)
    ring(c, -17, -62)
    ring(c, 241, 114)
    balance(c, CX, 2.42)
    say(c, CX, 3.08, "weigh the next bean")
    question(c, CX + R, CY, 1.24, 0.40, "more than 350?")
    box(c, CX, 0.60, 0.56, 0.30, "17", "heavy", fill=tint("accent", 0.88))
    say(c, CX, 0.24, "add 1 if yes")
    c.arrow((3.10, 2.62), (4.20, 2.62), width=1.2)
    say(c, 3.70, 2.78, "no bean left")
    x, y = 4.26, 2.16
    c.polygon([(x, y), (x + 0.94, y), (x + 0.94, y + 0.70), (x + 0.78, y + 0.86), (x, y + 0.86)], fill="white", color="ink", width=1.0)
    c.polygon([(x + 0.78, y + 0.86), (x + 0.78, y + 0.70), (x + 0.94, y + 0.70)], fill=CASE, color="ink", width=0.8)
    c.text((x + 0.47, y + 0.40), r"\strut\texttt{4983 beans}", pos="center")
