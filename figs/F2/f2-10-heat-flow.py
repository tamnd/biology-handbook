"""F2, Chapter 10, fig:heat-flow. Heat crossing the line, out for exothermic and in for endothermic."""

from _f2_10 import CODE, heat_wave, w  # noqa: F401
from bhb.figlib import figure


def box(c, x):
    c.rounded_rect(x - 0.7, 1.4, x + 0.7, 2.8, 0.12, color="ink", width=1.0, fill="white")
    c.text((x, 2.1), "system", pos="center", size="footnotesize", color="ink")


@figure("f2-10-heat-flow", size=(w(0.9), 2.6), aspect="auto",
        alt="Two boxes, each marked system with the surroundings outside. In the left box, an exothermic reaction,"
            " wavy arrows of heat leave the box into the surroundings, and the surroundings are marked warmer. A note"
            " says the system loses energy, heat is negative. In the right box, an endothermic reaction, wavy arrows"
            " of heat enter the box from the surroundings, and the surroundings are marked cooler. A note says the"
            " system gains energy, heat is positive.")
def heat_flow(c):
    xl, xr = 2.2, 6.6
    for x in (xl, xr):
        box(c, x)
        c.text((x, 3.5), "surroundings", pos="center", size="footnotesize", color="mutedtext")
    # left: heat leaving the box
    heat_wave(c, xl + 0.75, 2.5, xl + 1.75, 2.9)
    heat_wave(c, xl + 0.75, 1.7, xl + 1.75, 1.3)
    c.text((xl, 0.9), "exothermic", pos="center", size="footnotesize", color="ink")
    c.text((xl, 0.5), "heat out, negative", pos="center", size="footnotesize", color="mutedtext")
    c.text((xl + 1.9, 3.0), "warmer", pos="center", size="footnotesize", color="accent")
    # right: heat entering the box
    heat_wave(c, xr + 1.75, 2.9, xr + 0.75, 2.5)
    heat_wave(c, xr + 1.75, 1.3, xr + 0.75, 1.7)
    c.text((xr, 0.9), "endothermic", pos="center", size="footnotesize", color="ink")
    c.text((xr, 0.5), "heat in, positive", pos="center", size="footnotesize", color="mutedtext")
    c.text((xr + 1.9, 3.0), "cooler", pos="center", size="footnotesize", color="accent")
