"""C1, Chapter 9, fig:two-stations (03-the-chloroplast.md). Two stations run one loop in opposite directions: the
chloroplast builds sugar from light, water and carbon dioxide; the mitochondrion burns sugar back to carbon dioxide
and water and makes ATP. Only sunlight is added from outside. A schematic, not to scale."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import figure, tint
from _c1_09 import ATP, FLOW, GREEN, INNER, chloroplast, mito, sunbeam, turns_in


CODE = "C1"


@figure("c1-09-two-stations", size=(4.9, 2.1),
        alt="Two boxes joined into a loop by two arrows. The left box is a chloroplast, marked: light plus water plus "
            "carbon dioxide give sugar plus oxygen. The right box is a mitochondrion, marked: sugar plus oxygen give "
            "carbon dioxide plus water plus ATP. An arrow of sugar and oxygen runs from the chloroplast to the "
            "mitochondrion; an arrow of carbon dioxide and water runs back. Sunlight enters only the chloroplast.")
def two_stations(c):
    inches(c, 4.9, 2.1)
    y, w, h = 0.86, 1.62, 1.16
    left, right = 0.86, 3.92
    for x, col, name, a, b in ((left, GREEN, "chloroplast", r"\text{light + water + CO}_2", r"\text{give sugar + oxygen}"),
                               (right, INNER, "mitochondrion", r"\text{sugar + oxygen give}", r"\text{CO}_2\text{ + water + ATP}")):
        c.rounded_rect(x - w / 2, y - h / 2, x + w / 2, y + h / 2, 0.1, color=col, width=1.4, fill=tint(col, 0.93))
        c.text((x, y + 0.02), name, pos="center", color=col)
        c.label((x, y - 0.2), a, pos="center")
        c.label((x, y - 0.4), b, pos="center")
    chloroplast(c, (left, y + 0.33), 0.62, 0.3, [(-0.15, 0, 0.12), (0.03, 0, 0.12), (0.19, 0, 0.1)], n=3, step=0.055, width=0.7)
    mito(c, (right, y + 0.33), 0.62, 0.26, turns_in(5), width=0.7)
    c.arrow((left + w / 2 + 0.04, y + 0.22), (right - w / 2 - 0.04, y + 0.22), color=FLOW, width=1.6)
    c.text(((left + right) / 2, y + 0.22), "sugar + oxygen", pos="above")
    c.arrow((right - w / 2 - 0.04, y - 0.22), (left + w / 2 + 0.04, y - 0.22), color=FLOW, width=1.6)
    c.label(((left + right) / 2, y - 0.22), r"\text{CO}_2\text{ + water}", pos="below")
    sunbeam(c, (left - 0.35, 1.94), (left - 0.15, y + h / 2 + 0.04))
    c.text((left - 0.02, 1.8), "sunlight", pos="right", color="wall")
    c.arrow((right, y + h / 2 + 0.03), (right, 1.8), color=ATP, width=1.4)
    c.text((right + 0.05, 1.72), "ATP", pos="right", color=ATP)
