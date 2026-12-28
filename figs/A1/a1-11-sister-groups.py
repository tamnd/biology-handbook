"""A1, Chapter 11, fig:a1-11-sister-groups (section 7). How many of the 8,192 rows of 13 tosses hold 0 to 13 heads."""

from math import comb

from _a1_11 import GREY, lead, say, w
from bhb.figlib import figure

W, H = w(1), 2.68
X0, Y0, DX, DY = 0.78, 0.55, 0.312, 1.82 / 1800


@figure("a1-11-sister-groups", size=(W, H), aspect="equal",
        alt="A bar chart. The axis below gives the number of heads in 13 tosses, from 0 to 13. The axis at the left gives the number of rows of heads and tails, from 0 "
            "to 1,800. The bars rise from 1 at 0 heads to 1,716 at 6 and at 7 heads and fall again to 1 at 13 heads. The three bars at 11, 12 and 13 heads, with 78, "
            "13 and 1 rows, are coloured and marked with the words 11 or more: 92 of 8,192 rows.")
def bars(c):
    c.view(0, W, 0, H)
    end = X0 + 14 * DX + 0.04
    for v in (600, 1200, 1800):
        c.segment((X0, Y0 + v * DY), (end, Y0 + v * DY), color="light", width=0.6)
    for v, name in ((0, "0"), (600, "600"), (1200, "1,200"), (1800, "1,800")):
        c.segment((X0 - 0.05, Y0 + v * DY), (X0, Y0 + v * DY), color="ink", width=0.8)
        say(c, X0 - 0.07, Y0 + v * DY, name, pos="left")
    for k in range(14):
        x = X0 + (k + 0.5) * DX + 0.02
        n = comb(13, k)
        c.polygon([(x - 0.115, Y0), (x + 0.115, Y0), (x + 0.115, Y0 + max(n * DY, 0.012)), (x - 0.115, Y0 + max(n * DY, 0.012))], fill="accent" if k > 10 else GREY, color=None)
        say(c, x, Y0 - 0.13, str(k))
    c.segment((X0, Y0), (end, Y0), color="ink", width=1.0)
    c.segment((X0, Y0), (X0, Y0 + 1900 * DY), color="ink", width=1.0)
    say(c, X0 + 7 * DX, 0.17, "heads in 13 tosses")
    say(c, 0.02, H - 0.12, "rows of heads and tails", pos="right")
    say(c, X0 + 12.4 * DX, Y0 + 0.88, "11 or more:", color="accent")
    say(c, X0 + 12.4 * DX, Y0 + 0.70, "92 of 8,192", color="accent")
    say(c, X0 + 12.4 * DX, Y0 + 0.52, "rows", color="accent")
    x = X0 + 11 * DX + 0.04
    c.path([(x, Y0 + 0.24), (x, Y0 + 0.31), (x + 3 * DX - 0.04, Y0 + 0.31), (x + 3 * DX - 0.04, Y0 + 0.24)], color="accent", width=1.0)
