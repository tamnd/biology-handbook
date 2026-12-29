"""A2, Chapter 1, fig:a2-01-chapter-map. The seven sections in three groups, with a small picture in each box."""

from _a2_01 import BONES, FAINT, GREY, dome, donor_form, head, say, sheet, star, trunk, w
from _a2_body import TONE, Body
from bhb.figlib import figure

W, H = w(1), 3.5
BH = 1.16


def group(c, x0, y0, x1, y1, name):
    sheet(c, x0, y0, x1, y1, fill=FAINT, color="muted", width=0.7)
    head(c, (x0 + x1) / 2, y1 - 0.14, name)


def box(c, x, y, wide, n, words):
    """A white box with its lower left corner at (x, y), a number and one line of words at its foot. Gives the middle of the free room."""
    sheet(c, x, y, x + wide, y + BH)
    c.circle((x + 0.15, y + BH - 0.15), 0.10, fill="accent", color=None)
    say(c, x + 0.15, y + BH - 0.15, n, color="white")
    say(c, x + wide / 2, y + 0.13, words)
    return x + wide / 2, y + 0.26


@figure("a2-01-chapter-map", size=(W, H), aspect="equal", alt="A map with seven numbered boxes in three groups. Words: 1 where is it, 2 words of direction, 3 planes. Rooms and systems: 4 rooms, 5 eleven systems. Seeing: 6 without a knife, 7 whose bodies. Arrows lead from the first group to the other two. Each box holds a small picture.")
def chart(c):
    c.view(0, W, 0, H)
    group(c, 0.02, 1.92, W - 0.02, 3.46, "words for places")
    group(c, 0.02, 0.05, 2.58, 1.59, "rooms and systems")
    group(c, 2.71, 0.05, W - 0.02, 1.59, "how we see and know")
    m, y = box(c, 0.14, 1.99, 1.58, "1", "where is it?")
    b = Body(c, at=(m, y + 0.02), s=1.72 / 1000, about=(0, 985))
    trunk(c, b, 985, 1475, width=0.8)
    star(c, *b.p(82, 1150), 0.09)
    m, y = box(c, 1.86, 1.99, 1.58, "2", "words of direction")
    b = Body(c, at=(m, y), s=0.86 / 1719)
    b.draw("surface/skin", fill=TONE["skin"], width=0.7)
    c.path([(m - 0.30, y + 0.10), (m - 0.30, y + 0.80)], color="accent", width=1.6, arrow="<->")
    c.path([(m + 0.24, y + 0.68), (m + 0.62, y + 0.68)], color="accent", width=1.6, arrow="<->")
    m, y = box(c, 3.58, 1.99, 1.58, "3", "three planes")
    for u, view in ((-0.30, "front"), (0.34, "side")):
        b = Body(c, view=view, at=(m + u, y), s=0.86 / 1719)
        b.draw("surface/skin", fill=TONE["skin"], width=0.7)
    c.path([(m - 0.30, y - 0.02), (m - 0.30, y + 0.89)], color="accent", width=1.4)
    c.path([(m + 0.08, y + 0.56), (m + 0.62, y + 0.56)], color="accent", width=1.4)
    m, y = box(c, 0.12, 0.12, 1.13, "4", "rooms")
    b = Body(c, at=(m + 0.02, y + 0.02), s=1.36 / 1000, about=(0, 830))
    b.draw("skeleton/hip-bone", fill=TONE["bone"], width=0.6)
    b.draw("belly/small-intestine", fill=TONE["gut"], width=0.5)
    b.draw("belly/liver", fill=TONE["liver"], width=0.5)
    b.draw("chest/lung", fill=TONE["air"], width=0.5)
    b.draw("chest/heart", fill=TONE["blood"], width=0.5)
    dome(b)
    m, y = box(c, 1.35, 0.12, 1.13, "5", "eleven systems")
    b = Body(c, at=(m - 0.17, y), s=0.84 / 1719)
    b.draw(*BONES, fill=TONE["bone"], width=0.3)
    b = Body(c, at=(m + 0.27, y), s=0.84 / 1719)
    b.draw("surface/skin", fill=TONE["skin"], color="muted", width=0.5)
    b.draw("nerves/brain", "nerves/spinal-cord", fill=TONE["nerve"], width=0.4)
    m, y = box(c, 2.81, 0.12, 1.13, "6", "without a knife")
    b = Body(c, view="cut", at=(m, y + 0.38), s=0.98 / 292, about=(0, 26))
    b.draw("cut-belly/body", fill=GREY, width=0.8)
    b.draw("cut-belly/kidney-right", "cut-belly/kidney-left", "cut-belly/liver", "cut-belly/transverse-colon", fill=FAINT, color=None)
    b.draw("cut-belly/vertebra", "cut-belly/ribs", fill="white", width=0.4)
    m, y = box(c, 4.04, 0.12, 1.13, "7", "whose bodies?")
    donor_form(c, m + 0.05, y + 0.44, 1.05)
    c.path([(1.30, 1.90), (1.30, 1.62)], width=1.6, arrow="->")
    c.path([(3.98, 1.90), (3.98, 1.62)], width=1.6, arrow="->")
