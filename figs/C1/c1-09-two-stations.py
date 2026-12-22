"""C1, Chapter 9, fig:two-stations (03-the-chloroplast.md). Two stations run one loop in opposite directions: the
chloroplast builds sugar from light, water and carbon dioxide; the mitochondrion burns sugar back to carbon dioxide
and water and makes ATP. Only sunlight is added from outside. A schematic, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_09 import ATP, FLOW, GREEN, INNER, sunbeam

CODE = "C1"


def station(c, cx, cy, w, h, color, title, line1, line2):
    c.rounded_rect(cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2, 0.14,
                   color=color, width=1.6, fill=tint(color, 0.9))
    c.text((cx, cy + 0.42), title, pos="center", color=color)
    c.text((cx, cy + 0.06), line1, pos="center")
    c.text((cx, cy - 0.24), line2, pos="center")


@figure("c1-09-two-stations", size=(4.8, 2.6),
        alt="Two boxes joined into a loop by two arrows. The left box is a chloroplast, marked: light plus water plus "
            "carbon dioxide give sugar plus oxygen. The right box is a mitochondrion, marked: sugar plus oxygen give "
            "carbon dioxide plus water plus ATP. An arrow of sugar and oxygen runs from the chloroplast to the "
            "mitochondrion; an arrow of carbon dioxide and water runs back. Sunlight enters only the chloroplast.")
def two_stations(c):
    w, h = 1.9, 1.3
    xl, xr = 0.0, 3.2
    station(c, xl, 0.0, w, h, GREEN, "chloroplast", "light + water + CO2", "give sugar + oxygen")
    station(c, xr, 0.0, w, h, INNER, "mitochondrion", "sugar + oxygen give", "CO2 + water + ATP")
    c.arrow((xl + w / 2, 0.3), (xr - w / 2, 0.3), color=FLOW, width=1.6, label=r"\text{sugar + oxygen}",
            pos="above", at=0.5)
    c.arrow((xr - w / 2, -0.3), (xl + w / 2, -0.3), color=FLOW, width=1.6, label=r"\text{CO2 + water}",
            pos="below", at=0.5)
    sunbeam(c, (xl - 1.3, 1.25), (xl - 0.35, 0.55), color="wall")
    c.text((xl - 1.0, 1.35), "sunlight", pos="above", color="wall")
    c.circle((xr + w / 2 + 0.35, 0.55), 0.12, fill=tint(ATP, 0.3), color=ATP, width=1.0)
    c.text((xr + w / 2 + 0.35, 0.55), "ATP", pos="right", color=ATP)
