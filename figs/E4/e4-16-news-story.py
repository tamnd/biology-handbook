"""E4, Chapter 16, fig:e4-16-news-story (09-twenty-five-marks-and-a-news-story.md). An invented newspaper page with seven marks, and the rock of the find."""

import numpy as np

from _e4_16 import DARK, GREY, box, curve, line, number, oval, say, tint, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.5
GREEN = tint("plastid", 0.70)


def animal(c, x, y, s):
    """A made-up animal with many legs that looks to the left; only one piece of one leg is drawn in full line."""
    q = lambda p: np.asarray(p, float) * s + (x, y)                                  # noqa: E731
    for k in range(9):
        u = -0.36 + 0.095 * k
        for m, d in ((1, 0.0), (-1, 0.03)):
            leg = [(u + d, -0.02), (u + d - 0.05, -0.12), (u + d - 0.02, -0.24)]
            c.path(q(leg), color="plastid" if m > 0 else tint("plastid", 0.4), width=1.1, dash="dashed")
    for k in range(10, 0, -1):
        u = -0.42 + 0.095 * k
        r = 0.115 - 0.0008 * k * k
        c.polygon(q(oval(u, 0.03, 0.068, r)), fill=GREEN, color="plastid", width=0.8, dash="dashed")
    c.polygon(q(oval(-0.44, 0.045, 0.095, 0.115)), fill=GREEN, color="plastid", width=0.8, dash="dashed")
    c.polygon(q(oval(-0.475, 0.075, 0.02, 0.02)), fill="ink", color="ink", width=0.3)
    c.path(q(curve([(-0.50, 0.12), (-0.58, 0.20), (-0.68, 0.18)], 6)), color="plastid", width=1.0, dash="dashed")
    leg = sh.tube(curve([(0.115 - 0.095 + 0.0, -0.02), (-0.03, -0.12), (0.0, -0.24)], 6), np.full(13, 0.034))
    c.polygon(q(leg), fill=DARK, color="ink", width=1.2)
    return q((0.0, -0.24))


@figure("e4-16-news-story", size=(W, H), aspect="equal",
        alt="A drawn newspaper page, marked invented. The headline says: First animal on land found. Beside the text is a picture of a green, many-legged animal, of which only one small piece of leg is "
            "drawn in full line. Seven numbered marks sit at the headline, the age, the piece, the colour, the word ancestor, the purpose and the price. Beside the page, a column of rock shows the "
            "find above a bed of ash of 443.2 million years, with no dated bed above it.")
def news_story(c):
    c.view(0, W, 0, H)
    x0, x1, y0, y1 = 0.05, 3.62, 0.06, H - 0.05
    box(c, x0 + 0.05, y0 - 0.03, x1 + 0.05, y1 - 0.05, tint("muted", 0.6), color=None)
    box(c, x0, y0, x1, y1, "white", width=1.0)
    say(c, x0 + 0.12, y1 - 0.14, "The Varrel News", pos="right", color="mutedtext")
    say(c, x1 - 0.12, y1 - 0.14, "all of it invented", pos="left", color="mutedtext")
    line(c, (x0 + 0.12, y1 - 0.27), (x1 - 0.12, y1 - 0.27), width=0.8)
    say(c, x0 + 0.40, y1 - 0.50, "First animal on land found!", pos="right", size="large")
    number(c, x0 + 0.24, y1 - 0.50, 1, fill=tint("accent", 0.7))
    line(c, (x0 + 0.12, y1 - 0.72), (x1 - 0.12, y1 - 0.72), width=0.8)
    # the words of the story that carry a fault
    tx = x0 + 0.38
    for n, y, words in ((2, 2.45, ["exactly 443.2", "million years old"]), (5, 1.80, ["the ancestor of", "all insects"]), (6, 1.15, ["legs in order", "to escape"]), (7, 0.50, ["for sale"])):
        number(c, x0 + 0.24, y, n, fill=tint("accent", 0.7))
        say(c, tx, y, words, pos="right")
        g = y - 0.165 * (len(words) - 1) - 0.17
        for k in range(2 if n != 7 else 1):
            line(c, (x0 + 0.40, g - 0.09 * k), (x0 + (1.45, 1.20)[k], g - 0.09 * k), color=tint("muted", 0.45), width=1.6)
    # the picture
    a, b, d, e = 1.80, 3.50, 1.13, 2.55
    box(c, a, d, b, e, tint("membrane", 0.90), width=0.8)
    line(c, (a, 1.52), (b, 1.52), color="muted", width=0.8)
    foot = animal(c, 2.72, 1.81, 1.20)
    number(c, 2.35, 1.31, 3, fill=tint("accent", 0.7))
    line(c, (2.445, 1.33), (foot[0] - 0.03, foot[1] + 0.02), width=0.7)
    number(c, 3.10, 2.33, 4, fill=tint("accent", 0.7))
    line(c, (3.06, 2.245), (3.00, 1.98), width=0.7)
    for k, t in enumerate((3.45, 3.38, 3.45, 3.30, 3.42, 3.20, 2.7)):
        line(c, (a, 1.00 - 0.125 * k), (t, 1.00 - 0.125 * k), color=tint("muted", 0.45), width=1.6)
    # the rock of the find
    r0, r1 = 3.86, 4.30
    for lo, hi, tone in ((0.10, 0.80, tint("muted", 0.45)), (0.80, 0.94, tint("accent", 0.45)), (0.94, 2.75, tint("muted", 0.80))):
        box(c, r0, lo, r1, hi, tone, width=0.8)
    for y in (1.2, 1.45, 1.95, 2.2, 2.5):
        c.path(curve([(r0, y), (r0 + 0.15, y + 0.02), (r0 + 0.3, y - 0.015), (r1, y + 0.01)], 5), color="muted", width=0.6)
    c.polygon(sh.tube(curve([(4.00, 1.72), (4.07, 1.66), (4.17, 1.70)], 6), np.full(13, 0.045)), fill=DARK, color="ink", width=0.8)
    say(c, r1 + 0.05, 1.70, "the find", pos="right")
    say(c, r1 + 0.05, 0.87 + 0.0825, ["ash,", "443.2 million", "years"], pos="right")
    say(c, r1 + 0.05, 2.50, ["no dated", "bed above"], pos="right")
    say(c, (r0 + 5.24) / 2, H - 0.33, ["the rock of", "the find"])
