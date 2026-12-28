"""F2, Chapter 12, fig:rate-vs-conc. Rate against concentration for zero, first and second order."""

from _f2_12 import CODE, frame, w
from bhb.figlib import figure

X, Y = 1.5, 0.52            # inches for the starting concentration and for its rate


@figure("f2-12-rate-vs-conc", size=(w(0.85), 2.9),
        alt="A graph of reaction rate up the page against the concentration of a reactant along the page. Three lines"
            " start at the origin region. A flat horizontal line is marked zero order, rate does not change. A"
            " straight sloping line through the origin is marked first order, rate doubles when concentration doubles."
            " An upward-bending curve is marked second order, rate goes up fourfold when concentration doubles. Two"
            " dotted guide lines show that at twice the concentration the first-order rate is twice as high and the"
            " second-order rate is four times as high.")
def rate_vs_conc(c):
    frame(c, 2.25 * X, 4.5 * Y, None, "rate")
    c.label((2.25 * X, 0), r"[\mathrm{A}]", pos="right")
    for v in (1, 2):
        c.text((v * X, -0.03), str(v), pos="below")
        c.path([(v * X, 0), (v * X, v * v * Y)], color="muted", width=0.8, dash="dotted")
    for v in (1, 2, 4):
        c.text((-0.03, v * Y), str(v), pos="left")
        c.path([(0, v * Y), (min(v, 2) * X, v * Y)], color="muted", width=0.8, dash="dotted")
    c.path([(0, Y), (2.12 * X, Y)], color="muted", width=1.4)
    c.path([(0, 0), (2 * X, 2 * Y)], color="ink", width=1.4)
    c.curve([(0.05 * i * X, (0.05 * i) ** 2 * Y) for i in range(41)])
    c.text((2.14 * X, Y), "zero order", pos="right", color="muted")
    c.text((2.04 * X, 2 * Y), "first order", pos="right")
    c.text((2.04 * X, 4 * Y), "second order", pos="right", color="accent")
    c.arrow((X, -0.3), (2 * X, -0.3), width=1.0)
    c.text((1.5 * X, -0.32), "double the concentration", pos="below")
