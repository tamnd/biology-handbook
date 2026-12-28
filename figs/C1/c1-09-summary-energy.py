"""C1, Chapter 9, fig:summary-energy (summary.md). The whole chapter as one loop. Sunlight enters a chloroplast, which
builds sugar from water and carbon dioxide; the sugar goes to a mitochondrion, which burns it back to carbon dioxide
and water and makes ATP; the ATP is spent on the work of the cell. Carbon dioxide and water return to the chloroplast,
closing the loop. Not to scale."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import figure, tint
from _c1_09 import ATP, FLOW, GREEN, INNER, chloroplast, mito, sunbeam, turns_in


CODE = "C1"


@figure("c1-09-summary-energy", size=(4.9, 2.95),
        alt="A single loop. Sunlight enters a chloroplast on the left, which turns water and carbon dioxide into"
            " sugar and oxygen. An arrow of sugar and oxygen leads to a mitochondrion on the right, which turns"
            " sugar and oxygen into carbon dioxide, water and ATP. From the mitochondrion, ATP flows to a row of"
            " small icons of work: a pump, a motor, a builder. The carbon dioxide and water return to the"
            " chloroplast, closing the loop.")
def summary_energy(c):
    inches(c, 4.9, 2.95)
    y, w, h = 1.72, 1.62, 1.16
    left, right = 0.86, 3.92
    for x, col, name, a, b in ((left, GREEN, "chloroplast", r"\text{water + CO}_2\text{ give}", r"\text{sugar + oxygen}"),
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
    sunbeam(c, (left - 0.35, y + 1.08), (left - 0.15, y + h / 2 + 0.04))
    c.text((left - 0.02, y + 0.94), "sunlight", pos="right", color="wall")
    # The ATP goes out and pays for the work of the cell.
    row = 0.3
    c.arrow((right, y - h / 2 - 0.03), (right, row + 0.2), color=ATP, width=1.6)
    c.text((right + 0.05, 0.84), "ATP", pos="right", color=ATP)
    for x, name in ((right - 1.7, "pump"), (right - 0.85, "motor"), (right, "builder")):
        c.rounded_rect(x - 0.36, row - 0.16, x + 0.36, row + 0.16, 0.06, color="ink", width=1.0, fill=tint(ATP, 0.88))
        c.text((x, row), name, pos="center")
    c.segment((right, 0.62), (right - 1.7, 0.62), color=ATP, width=1.6)
    for x in (right - 1.7, right - 0.85):
        c.arrow((x, 0.62), (x, row + 0.2), color=ATP, width=1.6)
    c.text((0.05, row), "the work of the cell", pos="right", color=ATP, gap=0)
