"""F11, Chapter 5, fig:how-many-markers. The chance of agreeing at all of k markers, for strangers and siblings."""

import math

from _f11_05 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

YLO = -14
S = math.log10(3 / 8)          # two strangers, one marker
F = math.log10(19 / 32)        # two full siblings, one marker
ALL = math.log10(1 / 8e9)      # one among all people


@figure("f11-05-how-many-markers", size=(w(1), 3.1), aspect="auto",
        alt="A graph: the count of markers from 0 to 30 along the bottom, and upright the chance of agreeing "
            "at all of them, from 1 down to 10 to the minus 14. A steep line, two strangers, ends at 1.7 "
            "times 10 to the minus 13. A flatter line, full siblings, ends at 1.6 times 10 to the minus 7. "
            "The steep line crosses a dashed level line, 1 in 8 thousand million, between 23 and 24 markers.")
def how_many_markers(c):
    for y in range(-2, YLO - 1, -2):
        c.segment((0, y), (30, y), color=tint("ink", 0.85), width=0.5)
    c.axes(0, 30, YLO, 0.6, xlabel=r"\text{markers}", ylabel=r"\text{chance}", xticks=(5, 10, 15, 20, 25, 30),
           yticks=(0, -2, -4, -6, -8, -10, -12, -14),
           yticklabels=("1", *(rf"10^{{{y}}}" for y in range(-2, -15, -2))), origin=(0, YLO))
    c.segment((0, ALL), (30, ALL), color="ink", width=1.2, dash="dashed")
    c.curve([(0, 0), (30, 30 * F)], color="muted", width=2.0)
    c.curve([(0, 0), (30, 30 * S)], color="series1", width=2.0)
    k = ALL / S
    c.point((k, ALL), color="ink", r=2.6)
    c.text((15.5, -2.35), "full siblings", pos="right", size="footnotesize", color="muted")
    c.text((13.2, -7.3), "two strangers", pos="left", size="footnotesize", color="series1")
    c.text((0.6, ALL + 0.55), "1 in 8 thousand million", pos="right", size="footnotesize")
    c.text((23.0, -11.0), "between 23 and 24", pos="left", size="footnotesize")
