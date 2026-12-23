"""F2, Chapter 9, fig:across-scales. Five rising steps, from one strike to the whole atmosphere. At every scale the
partial pressure of oxygen decides."""

import math

from _f2_09 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint


def one_strike(c, x, y):
    c.segment((x - 0.2, y + 0.18), (x - 0.2, y - 0.18), color="ink", width=1.0)
    c.point((x + 0.12, y), color="muted", r=1.8)
    c.segment((x + 0.12, y), (x - 0.16, y), color="accent", width=0.7, arrow="->")


def many(c, x, y):
    c.rounded_rect(x - 0.22, y - 0.18, x + 0.22, y + 0.18, 0.04, color="ink", width=0.8)
    for dx, dy in ((-0.1, 0.05), (0.08, 0.1), (-0.04, -0.09), (0.12, -0.04), (-0.13, -0.02)):
        c.point((x + dx, y + dy), color="muted", r=1.3)


def breath(c, x, y):
    c.circle((x, y), 0.17, color="ink", width=0.8, fill=tint("water", 0.7))
    c.point((x, y), color="accent", r=1.6)
    c.label((x, y - 0.3), r"p_{\mathrm{O}_2}", pos="below", size="footnotesize", color="accent")


def red_cell(c, x, y):
    c.circle((x, y), 0.18, color="protein", width=0.9, fill=tint("protein", 0.5))
    for dx, dy in ((-0.06, 0.04), (0.06, 0.04), (0.0, -0.07)):
        c.point((x + dx, y + dy), color="accent", r=1.3)


def atmosphere(c, x, y):
    c.polygon([(x - 0.24, y - 0.2), (x + 0.24, y - 0.2), (x + 0.05, y + 0.22)],
              fill=tint("ink", 0.85), color="ink", width=0.8)
    c.rounded_rect(x - 0.3, y - 0.2, x - 0.18, y + 0.22, 0.02, color="muted", width=0.7)
    for k, yy in enumerate((-0.14, -0.04, 0.08, 0.16)):
        c.point((x - 0.24, y + yy), color="muted", r=max(1.5 - 0.3 * k, 0.6))


STEPS = [
    (one_strike, ["one strike"], "almost nothing"),
    (many, ["many strikes"], "a pressure"),
    (breath, ["a breath"], "a partial pressure"),
    (red_cell, ["the blood"], "fills to a saturation"),
    (atmosphere, ["the atmosphere"], "the share stays 1/5"),
]


@figure("f2-09-across-scales", size=(w(1), 3.0), aspect="auto",
        alt="A ladder of five rising steps, left to right. Step one, a single molecule striking a wall, almost"
            " nothing. Step two, a box of flying molecules, their strikes making a pressure. Step three, a breath"
            " into a lung, with the oxygen partial pressure marked. Step four, a red blood cell with haemoglobin"
            " filling to a saturation. Step five, the atmosphere as a column against a mountain, the share of oxygen"
            " staying one fifth. Along the bottom: at every scale, the partial pressure decides.")
def across_scales(c):
    for i, (icon, title, note) in enumerate(STEPS):
        x = 1.0 + i * 2.3
        base = 0.4 + i * 0.5
        c.rounded_rect(x - 0.9, base - 0.25, x + 0.9, base, 0.06, color="muted", width=0.7, fill=tint("ink", 0.92))
        icon(c, x, base + 0.75)
        for k, line in enumerate(title):
            c.text((x, base + 1.3 + 0.3 * k), line, pos="center", size="footnotesize")
        c.text((x, base - 0.45), note, pos="below", size="footnotesize", color="mutedtext")
    c.text((5.5, -0.5), "at every scale, the partial pressure decides \u2192", pos="below",
           size="footnotesize", color="accent")
