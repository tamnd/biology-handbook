"""L5, Chapter 4, fig:l5-04-summary (summary.md). When and where, each with its error, lead to a record for a stranger."""

import numpy as np

from _l5_04 import PALE, clock, lines, pin, w
from bhb.figlib import figure, tint

W, H = w(1), 3.55


def card(c, x, y, wide, high, words, fill="white", color="ink"):
    c.rounded_rect(x - wide / 2, y - high / 2, x + wide / 2, y + high / 2, 0.06, color=color, width=0.9, fill=fill)
    lines(c, x, y + 0.165 * (len(words) - 1) / 2, words)


@figure("l5-04-summary", size=(W, H), aspect="equal",
        alt="A diagram from the top to the bottom. Two boxes at the top: when, with year, month, day, 24 hours, beginning and"
            " end, offset; where, with place in words, latitude, longitude, datum. Under each box a second one: how sure is the"
            " time, with the gap between looks and the error of the clock; how sure is the point, with a radius in metres."
            " Arrows lead down from both to a red box: a record that a stranger can use.")
def summary(c):
    c.view(0, W, 0, H)
    left, right = 1.45, 3.85
    card(c, left, 2.92, 2.1, 0.95, [r"\textbf{when}", "year, month, day", "24 hours, beginning and end", "offset of the clock"])
    card(c, right, 2.92, 2.1, 0.95, [r"\textbf{where}", "the place in words", "latitude, longitude", "datum"])
    card(c, left, 1.67, 2.1, 0.78, [r"\textbf{how sure is the time?}", "gap between two looks", "error of the clock"], fill=PALE)
    card(c, right, 1.67, 2.1, 0.78, [r"\textbf{how sure is the point?}", "a radius in metres"], fill=PALE)
    card(c, 2.65, 0.42, 2.9, 0.62, [r"\textbf{a record that a stranger can use}", "and can go back to"], fill=tint("accent", 0.88), color="accent")
    for x in (left, right):
        c.arrow((x, 2.42), (x, 2.09), color="ink")
    c.arrow((left + 0.3, 1.25), (2.1, 0.77), color="ink")
    c.arrow((right - 0.3, 1.25), (3.2, 0.77), color="ink")
