"""F2, Chapter 10, fig:heat-flow. Heat crossing the line, out for exothermic and in for endothermic."""

from _f2_10 import CODE, heat_wave, w
from _f2_kit import lines
from bhb.figlib import figure, tint


def scene(c, x, out, colour, mark, name, note):
    """A system in its surroundings, with heat that flows out of it or into it."""
    c.rounded_rect(x - 1.08, 0, x + 1.08, 1.5, 0.08, color="muted", width=0.8, fill=tint(colour, 0.85))
    c.rounded_rect(x - 0.4, 0.3, x + 0.4, 0.9, 0.06, width=1.1, fill="white")
    c.text((x, 0.6), "system")
    c.text((x, 1.47), mark, pos="below", color="ink")
    for p, q in (((0.45, 0.6), (0.98, 0.6)), ((0.42, 0.88), (0.9, 1.12)), ((0.42, 0.32), (0.9, 0.08))):
        for s in (-1, 1):
            a, b = (x + s * p[0], p[1]), (x + s * q[0], q[1])
            heat_wave(c, *((a, b) if out else (b, a)))
    lines(c, (x, -0.06), name + r"\\" + note, pos="below")


@figure("f2-10-heat-flow", size=(w(0.9), 2.4),
        alt="Two boxes, each marked system with the surroundings outside. In the left box, an exothermic reaction,"
            " wavy arrows of heat leave the box into the surroundings, and the surroundings are marked warmer. A note"
            " says the system loses energy, heat is negative. In the right box, an endothermic reaction, wavy arrows"
            " of heat enter the box from the surroundings, and the surroundings are marked cooler. A note says the"
            " system gains energy, heat is positive.")
def heat_flow(c):
    scene(c, 0, True, "energy", "surroundings: warmer", "exothermic", r"the system loses energy,\\heat is negative")
    scene(c, 2.42, False, "water", "surroundings: cooler", "endothermic", r"the system gains energy,\\heat is positive")
