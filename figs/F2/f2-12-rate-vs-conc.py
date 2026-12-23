"""F2, Chapter 12, fig:rate-vs-conc. Rate against concentration for zero, first and second order."""

from _f2_12 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-12-rate-vs-conc", size=(w(0.85), 2.9), aspect="auto",
        alt="A graph of reaction rate up the page against the concentration of a reactant along the page. Three lines"
            " start at the origin region. A flat horizontal line is marked zero order, rate does not change. A"
            " straight sloping line through the origin is marked first order, rate doubles when concentration doubles."
            " An upward-bending curve is marked second order, rate goes up fourfold when concentration doubles. Two"
            " dotted guide lines show that at twice the concentration the first-order rate is twice as high and the"
            " second-order rate is four times as high.")
def rate_vs_conc(c):
    c.axes(0, 2.2, 0, 4.4, xlabel=r"[\mathrm{A}]", ylabel=r"\text{rate}")
    # zero order: flat
    c.path([(0, 1.0), (2.1, 1.0)], color="muted", width=1.2)
    c.text((2.1, 1.0), "zero order", pos="right", size="footnotesize", color="mutedtext")
    # first order: straight through origin
    c.path([(0, 0), (2.0, 2.0)], color="accent", width=1.3)
    c.text((2.05, 2.0), "first order", pos="right", size="footnotesize", color="accent")
    # second order: parabola rate = conc^2
    c.function(lambda x: x * x, 0, 2.0, n=120, color="ink", width=1.3)
    c.text((2.05, 4.0), "second order", pos="right", size="footnotesize", color="ink")
    # dotted guides at twice the concentration, x = 1 to x = 2
    for xg in (1.0, 2.0):
        c.segment((xg, 0), (xg, xg * xg), color="light", width=0.6, dash="dotted")
    c.segment((0, 1.0), (1.0, 1.0), color="light", width=0.6, dash="dotted")
    c.segment((0, 2.0), (2.0, 2.0), color="light", width=0.6, dash="dotted")
    c.segment((0, 4.0), (2.0, 4.0), color="light", width=0.6, dash="dotted")
    c.text((0.5, 4.1), "double the concentration", pos="center", size="footnotesize", color="mutedtext")
