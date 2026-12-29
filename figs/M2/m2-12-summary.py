"""M2, Chapter 12, fig:m2-12-summary. The chapter in one picture: one stock of two-carbon units, two roads, two brakes."""

from _m2_12 import card, cholesterol, inch, lines, row
from _m2_map import coin, square
from bhb.figlib import figure


@figure(
    "m2-12-summary",
    size=(5.2, 3.25),
    alt=(
        "In the middle at the left acetyl-CoA from citrate. The upper road: with ATP to malonyl-CoA, then with NADPH to a chain of"
        " sixteen carbon atoms, then to fat and membranes. A line with a flat end goes from malonyl-CoA up to burning. The lower"
        " road: to HMG-CoA, through one slow gate with NADPH, and on to cholesterol. A line with a flat end goes from cholesterol"
        " back to the gate."
    ))
def summary(c):
    inch(c)
    c.text((0.42, 1.55), "acetyl-CoA", color="accent")
    row(c, 0.34, 1.32, "11", step=0.17)
    c.text((0.42, 1.02), "from citrate", color="muted")
    # the upper road
    c.path([(0.42, 1.7), (0.42, 2.1), (1.0, 2.1)], arrow="->", color="accent", width=1.6)
    coin(c, (0.62, 2.3), 3, word="right")
    c.text((1.5, 2.1), "malonyl-CoA")
    c.arrow((2.0, 2.1), (2.55, 2.1), color="accent", width=1.6)
    square(c, (2.05, 2.32), full=True, cut=True, word="right")
    row(c, 2.7, 2.1, "1100110011001100", step=0.11, r=0.045, zig=0.033)
    c.text((3.52, 1.86), "chain of sixteen")
    c.arrow((4.46, 2.1), (4.69, 2.1), color="accent", width=1.6)
    lines(c, (4.74, 2.1), "fat,|membranes", pos="right", align="left")
    c.path([(1.5, 2.24), (1.5, 2.6)], color="ink", width=1.3)
    c.segment((1.38, 2.61), (1.62, 2.61), width=2.2)
    c.text((1.5, 2.78), "burning of fat")
    # the lower road
    c.path([(0.42, 0.88), (0.42, 0.45), (1.0, 0.45)], arrow="->", color="accent", width=1.6)
    c.text((1.38, 0.45), "HMG-CoA")
    c.arrow((1.74, 0.45), (3.3, 0.45), color="accent", width=1.6)
    card(c, 2.24, 0.24, 2.76, 0.66, fill="white", color="ink", width=1.0)
    c.segment((2.5, 0.28), (2.5, 0.62), color="ink", width=2.2)
    c.text((2.5, 0.06), "one slow gate")
    cholesterol(c, (4.2, 0.5), b=0.17, width=1.1)
    c.text((4.35, -0.36), "cholesterol")
    c.path([(4.05, 0.26), (4.05, 1.22), (2.5, 1.22), (2.5, 0.8)], color="ink", width=1.3)
    c.segment((2.38, 0.78), (2.62, 0.78), width=2.2)
