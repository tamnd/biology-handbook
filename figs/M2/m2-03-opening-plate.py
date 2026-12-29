"""M2, Chapter 3, fig:m2-03-opening-plate. A candle and a person, each under a glass dome with its share of air."""

from _m2_03 import candle, dome, inch, lines, sitter
from bhb.figlib import figure


@figure("m2-03-opening-plate", size=(5.29, 2.75),
        alt="A drawing in two halves. Left: a burning candle under a glass dome. Right: a person sits on a stool under a"
            " larger glass dome. In both domes one arrow brings oxygen from the air to the candle or the person, and one"
            " arrow carries carbon dioxide and water back into the air.")
def draw(c):
    inch(c)
    c.path([(0.0, 0.0), (5.2, 0.0)], color="ink", width=1.6)
    dome(c, 1.10, 0.0, 1.90, 1.75)
    dome(c, 3.75, 0.0, 2.70, 2.35)
    candle(c, 1.10, 0.02)
    sitter(c, 3.62, 0.02)
    # into the flame and out of it
    c.label((0.42, 0.52), r"\mathrm{O_2}", pos="center")
    c.spline([(0.54, 0.60), (0.72, 0.74), (0.95, 0.80)], color="series1", width=1.3, arrow="->")
    c.spline([(1.18, 1.10), (1.27, 1.30), (1.42, 1.34), (1.55, 1.18)], color="muted", width=1.3, arrow="->")
    lines(c, (1.60, 0.98), r"\(\mathrm{CO_2}\)|\(\mathrm{H_2O}\)")
    # into the person and out of it
    c.label((2.80, 1.62), r"\mathrm{O_2}", pos="center")
    c.spline([(2.93, 1.65), (3.20, 1.62), (3.62, 1.44)], color="series1", width=1.3, arrow="->")
    c.spline([(3.62, 1.36), (3.35, 1.24), (3.10, 1.22), (2.90, 1.08)], color="muted", width=1.3, arrow="->")
    lines(c, (2.78, 0.88), r"\(\mathrm{CO_2}\)|\(\mathrm{H_2O}\)")
    c.text((1.10, -0.16), "a candle", pos="center")
    c.text((3.75, -0.16), "a person", pos="center")
