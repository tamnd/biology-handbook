"""C1, Chapter 9, fig:summary-energy (summary.md). The whole chapter as one loop. Sunlight enters a chloroplast, which
builds sugar from water and carbon dioxide; the sugar goes to a mitochondrion, which burns it back to carbon dioxide
and water and makes ATP; the ATP is spent on the work of the cell. Carbon dioxide and water return to the chloroplast,
closing the loop. Not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_09 import ATP, FLOW, GREEN, INNER, sunbeam

CODE = "C1"


def station(c, cx, cy, w, h, color, title, line1, line2):
    c.rounded_rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 0.14,
                   color=color, width=1.6, fill=tint(color, 0.9))
    c.text((cx, cy + 0.4), title, pos="center", color=color)
    c.text((cx, cy + 0.04), line1, pos="center")
    c.text((cx, cy - 0.26), line2, pos="center")


@figure("c1-09-summary-energy", size=(5.08, 2.8),
        alt="A single loop. Sunlight enters a chloroplast on the left, which turns water and carbon dioxide into sugar "
            "and oxygen. An arrow of sugar leads to a mitochondrion on the right, which turns sugar and oxygen into "
            "carbon dioxide, water and ATP. From the mitochondrion, ATP flows to a row of small icons of work: a pump, "
            "a motor, a builder. The carbon dioxide and water return to the chloroplast, closing the loop.")
def summary_energy(c):
    w, h = 1.9, 1.3
    xl, xr = 0.0, 3.3
    station(c, xl, 0.0, w, h, GREEN, "chloroplast", "water + CO2 give", "sugar + oxygen")
    station(c, xr, 0.0, w, h, INNER, "mitochondrion", "sugar + oxygen give", "CO2 + water + ATP")
    c.arrow((xl + w / 2, 0.3), (xr - w / 2, 0.3), color=FLOW, width=1.6, label=r"\text{sugar}", pos="above", at=0.5)
    c.arrow((xr - w / 2, -0.3), (xl + w / 2, -0.3), color=FLOW, width=1.6, label=r"\text{CO2 + water}",
            pos="below", at=0.5)
    sunbeam(c, (xl - 1.2, 1.2), (xl - 0.3, 0.5), color="wall")
    c.text((xl - 0.9, 1.3), "sunlight", pos="above", color="wall")
    # ATP spent on a row of work icons
    yb = -1.5
    c.arrow((xr, -h / 2), (xr, yb + 0.25), color=ATP, width=1.6, label=r"\text{ATP}", pos="right", at=0.5)
    icons = [(xr - 0.8, "pump"), (xr, "motor"), (xr + 0.8, "builder")]
    for ix, name in icons:
        c.rounded_rect(ix - 0.28, yb - 0.25, ix + 0.28, yb + 0.25, 0.06, color="ink", width=1.0,
                       fill=tint(ATP, 0.85))
        c.text((ix, yb), name, pos="center")
