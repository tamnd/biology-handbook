"""A1, Chapter 5, fig:a1-05-summary (summary.md). The two forms and the four finds of the chapter on one page."""

from importlib import import_module

from _a1_05 import CODE, LINE, bell, curve, lines, polyp, rings, w  # noqa: F401
from bhb.figlib import figure

icons = import_module("a1-05-chapter-map")

W, H = w(1), 3.55
BOXES = ((icons.shot, ["stinging cell:", "fires once, by", "touch and taste"]), (icons.net, ["nerve net: a", "signal goes", "round each cut"]),
         (icons.stone, ["skeleton: stone", "below the polyp,", "a reef"]), (icons.old, ["hydra: chance of", "dying the same", "for 8 years"]))


@figure("a1-05-summary", size=(W, H), aspect="equal",
        alt="At the top a polyp that sits with its mouth up and a medusa that swims with its mouth down, with two arrows: buds off;"
            " egg and larva. Below four boxes: stinging cell, fires once, by touch and taste; nerve net, a signal goes round each"
            " cut; skeleton, stone below the polyp, a reef; hydra, chance of dying the same for 8 years. Last line: two layers, one"
            " opening, no brain.")
def summary(c):
    c.view(0, W, 0, H)
    polyp(c, 1.3, 2.4, 0.62, arms=7)
    c.segment((0.95, 2.4), (1.65, 2.4), color="ink", width=0.9)
    lines(c, 0.86, 2.95, ["polyp,", "mouth up"], pos="left")
    bell(c, 3.95, 2.92, 0.42, threads=13)
    rings(c, 3.95, 2.92, 0.42)
    lines(c, 4.45, 2.95, ["medusa,", "mouth", "down"], pos="right")
    c.path(curve((1.85, 3.12), (2.35, 3.26), (2.95, 3.26), (3.42, 3.14)), color="accent", width=1.4, arrow="->")
    c.path(curve((3.42, 2.66), (2.95, 2.54), (2.35, 2.54), (1.85, 2.66)), color="accent", width=1.4, arrow="->")
    c.text((2.63, 3.4), "\\strut buds off")
    c.text((2.63, 2.68), "\\strut egg and larva")
    d = W / 4
    for k, (icon, words) in enumerate(BOXES):
        c.rounded_rect(d * k + 0.04, 0.5, d * (k + 1) - 0.04, 2.02, 0.06, color="ink", width=0.9, fill="white")
        icon(c, d * (k + 0.5), 1.6)
        lines(c, d * (k + 0.5), 1.1, words)
    c.text((W / 2, 0.22), "\\strut two layers, one opening, no brain", color="accent")
