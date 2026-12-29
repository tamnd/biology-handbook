"""M1, Chapter 10, fig:m1-10-two-ways-to-hold (section 5). Two enzymes with made-up numbers: one holds the substrate, one holds the top."""

from _m1_10 import GREY, head, route, say, w
from bhb.figlib import figure

W, H = w(1), 3.25
K = 0.0205          # inches for one kJ/mol
BASE = 0.86


def side(c, x, title, s, top):
    """The hill in water is 90 high. The enzyme lowers the bound substrate by s and the top by 90 - top."""
    y = lambda e: BASE + K * e
    head(c, x + 1.24, H - 0.12, title)
    route(c, [(x + 0.06, y(0)), (x + 0.36, y(0)), (x + 1.34, y(90)), (x + 2.10, y(-15)), (x + 2.46, y(-15))], GREY, 1.4)
    route(c, [(x + 0.06, y(0)), (x + 0.30, y(0)), (x + 0.66, y(-s)), (x + 0.78, y(-s)), (x + 1.34, y(top)), (x + 1.86, y(-s - 5)), (x + 2.16, y(-15)), (x + 2.46, y(-15))], "protein", 2.2)
    c.arrow((x + 0.30, y(0)), (x + 0.30, y(90)), color="muted", width=1.1)
    c.path([(x + 0.18, y(90)), (x + 1.34, y(90))], color="muted", width=0.6, dash="dashed")
    say(c, x + 0.25, y(45), "90", pos="left", gap=0)
    c.path([(x + 0.60, y(top)), (x + 1.34, y(top))], color="protein", width=0.6, dash="dashed")
    c.arrow((x + 0.72, y(-s)), (x + 0.72, y(top)), color="protein", width=1.4)
    say(c, x + 0.77, y(9), str(top + s), pos="right", color="protein", gap=0)


@figure("m1-10-two-ways-to-hold", size=(W, H), aspect="equal",
        alt="Two energy diagrams side by side, with energy up the page. In each the grey path is the reaction in water, with a high hill. Left, titled holds the "
            "substrate: the plum path starts in a deep well, and its top is lower by the same amount. An arrow from the well to the top is as long as the arrow "
            "of the grey hill: 90 and 90. Right, titled holds the top: the plum path starts in a shallow well and its top is much lower. The arrow from the "
            "well to the top is short: 40 instead of 90.")
def hold(c):
    c.view(0, W, 0, H)
    side(c, 0.02, "holds the substrate", 30, 60)
    side(c, 2.76, "holds the top", 10, 30)
    c.path([(W / 2, 0.10), (W / 2, H - 0.04)], color="muted", width=0.6)
