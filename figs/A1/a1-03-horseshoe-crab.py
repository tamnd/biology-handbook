"""A1, Chapter 3, fig:a1-03-horseshoe-crab (04-the-horseshoe-crab.md). What held and what changed in the horseshoe crabs. Dates
from bicknell2020, bicknell2022 and shingate2020."""

from _a1_03 import SHADE, crab, line, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.55
X0, X1 = 0.30, 4.30


def at(ma):
    return X1 - (X1 - X0) * ma / 500


def bar(c, a, b, y, **kw):
    c.polygon([(at(a), y - 0.055), (at(b), y - 0.055), (at(b), y + 0.055), (at(a), y + 0.055)], **kw)


@figure("a1-03-horseshoe-crab", size=(W, H), aspect="equal",
        alt="A chart with time on the lower axis, from 500 million years ago on the left to today on the right. A horseshoe "
            "crab from above stands at the upper left. Rows from the top: way of growing stable, from about 300 to today; "
            "general shape stable, from about 150 to today; whole genome copied three times, a hatched bar from 500 to 135; "
            "the four living species part, from about 135 to today, a small tree with four tips, one from America and three "
            "from Asia; at the bottom fossils of the group, from 480 to today.")
def horseshoe_crab(c):
    c.view(0, W, 0, H)
    axis = 0.52
    for ma in range(0, 501, 100):
        c.segment((at(ma), axis), (at(ma), axis - 0.05), color="ink", width=0.9)
        say(c, at(ma), axis - 0.15, str(ma) if ma else "today")
    c.segment((X0, axis), (X1, axis), color="ink", width=0.9)
    say(c, (X0 + X1) / 2, 0.10, "million years ago")
    crab(c, 0.52, H - 0.60, 1.12, color=tint("ink", 0.42))
    grey = dict(fill=tint("ink", 0.45), color=None, width=0)
    hot = dict(fill=SHADE, color="accent", width=1.0)
    rows = [(3.17, 300, 0, "way of growing stable", grey), (2.75, 150, 0, "general shape stable", grey)]
    for y, a, b, words, kw in rows:
        bar(c, a, b, y, **kw)
        say(c, at(b) - 0.03, y + 0.17, words, pos="left")
    y = 2.02
    bar(c, 500, 135, y, **hot)
    for k in range(28):
        x = at(500) + 0.105 * k
        if x + 0.09 < at(135):
            c.segment((x + 0.01, y - 0.055), (x + 0.09, y + 0.055), color="accent", width=0.7)
    say(c, at(500) + 0.02, y + 0.17, "whole genome copied three times", pos="right")
    tips = [1.86, 1.66, 1.46, 1.26]
    n2 = (at(75), tips[2])
    n1 = (at(135), (tips[0] + n2[1]) / 2)
    c.segment(n2, (X1, tips[2]), color="accent", width=1.6)
    for n, a, b in ((n2, (X1, tips[1]), (X1, tips[3])), (n1, (X1, tips[0]), n2)):
        c.path([a, (n[0], a[1]), (n[0], b[1]), b], color="accent", width=1.6)
    line(c, (n1[0] - 0.12, n1[1]), n1, color="accent", width=1.6)
    say(c, X1 + 0.07, tips[0], "America", pos="right")
    say(c, X1 + 0.07, tips[2], "Asia", pos="right")
    c.path([(X1 + 0.54, tips[1] + 0.04), (X1 + 0.59, tips[1] + 0.04), (X1 + 0.59, tips[3] - 0.04), (X1 + 0.54, tips[3] - 0.04)], color="muted", width=0.9)
    say(c, n1[0] - 0.18, n1[1], "the four living species part", pos="left")
    bar(c, 480, 0, 0.80, **grey)
    say(c, at(480), 0.97, "fossils of the group", pos="right")
