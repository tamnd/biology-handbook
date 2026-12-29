"""L1, Chapter 5, fig:l1-05-life-lines. Seven lives on one axis of time with equal steps for equal ratios. Animals: age
of the female at maturity and record age in AnAge build 15 (data/L1/mammal-lives for the mammals; great tit 365 d and
15.4 yr). Thale cress: 6 to 8 weeks (Kramer 2015). Black bamboo: 120 years (Yamada et al. 2023)."""

import math

from _l1_05 import CODE, bat, cress, mammals, mouse, say, tit, w  # noqa: F401
from bhb.figlib import figure, tint

YEAR = 365.25


def rows():
    m = {r["common_name"]: r for r in mammals()}

    def of(name):
        return m[name]["age"], m[name]["life"] * YEAR
    return [("thale cress", 49, None), ("house mouse", *of("House mouse")),
            ("little brown bat", *of("Little brown bat")), ("great tit", 365, 15.4 * YEAR),
            ("human", *of("Human")), ("bowhead whale", *of("Bowhead whale")), ("black bamboo", 120 * YEAR, None)]


@figure("l1-05-life-lines", size=(w(1), 3.2), aspect="auto",
        alt="Seven bars on an axis of time from one week to three hundred years, with equal steps for equal"
            " ratios. Each bar is pale up to the age at which the female can breed and dark from there to the"
            " record age. Thale cress, about seven weeks, and black bamboo, 120 years, end with a coloured dot:"
            " they breed once and die. House mouse: 42 days and 4 years. Little brown bat: 210 days and 34 years."
            " Great tit: 1 and 15 years. Human: 13 and 122 years. Bowhead whale: 22 and 211 years.")
def life_lines(c):
    x0, x1 = math.log10(7), math.log10(300 * YEAR)
    c.view(x0 - 1.35, x1 + 0.12, -1.95, 6.9)
    for days, words in ((7, "1 week"), (30.4, "1 month"), (YEAR, "1 year"), (10 * YEAR, "10 years"),
                        (100 * YEAR, "100 years")):
        x = math.log10(days)
        c.segment((x, -0.55), (x, 6.6), color="light", width=0.6)
        say(c, x, -0.55, words, pos="below", gap=2, color="mutedtext")
    for k, (name, ripe, end) in enumerate(rows()):
        y = 6 - k
        a = math.log10(ripe)
        c.polygon([(x0, y - 0.24), (a, y - 0.24), (a, y + 0.24), (x0, y + 0.24)], fill=tint("ink", 0.85), color="ink",
                  width=0.7)
        if end is None:
            c.point((a, y), color="accent", r=3.6)
        else:
            b = math.log10(end)
            c.polygon([(a, y - 0.24), (b, y - 0.24), (b, y + 0.24), (a, y + 0.24)], fill=tint("ink", 0.25), color="ink",
                      width=0.7)
        say(c, x0, y, name, pos="left", gap=4)
    y = -1.62
    c.polygon([(x0 - 0.9, y - 0.18), (x0 - 0.7, y - 0.18), (x0 - 0.7, y + 0.18), (x0 - 0.9, y + 0.18)],
              fill=tint("ink", 0.85), color="ink", width=0.7)
    say(c, x0 - 0.68, y, "not yet breeding", pos="right", gap=2)
    c.polygon([(x0 + 0.85, y - 0.18), (x0 + 1.05, y - 0.18), (x0 + 1.05, y + 0.18), (x0 + 0.85, y + 0.18)],
              fill=tint("ink", 0.25), color="ink", width=0.7)
    say(c, x0 + 1.07, y, "adult, to the record age", pos="right", gap=2)
    c.point((x0 + 2.95, y), color="accent", r=3.6)
    say(c, x0 + 3.0, y, "breeds once and dies", pos="right", gap=2)
