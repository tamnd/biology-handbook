"""F2, Chapter 11, fig:two-spontaneous. Two spontaneous changes: one gives heat out, one takes heat in."""

from _f2_11 import CODE, heat_wave, w  # noqa: F401
from bhb.figlib import figure


def pouch(c, x, y, label):
    c.rounded_rect(x - 0.7, y - 0.55, x + 0.7, y + 0.55, 0.18, color="ink", width=0.9, fill="light")
    c.text((x, y), label, pos="center", size="footnotesize", color="ink")


@figure("f2-11-two-spontaneous", size=(w(0.9), 3.0), aspect="auto",
        alt="Two panels side by side. The left panel shows a hand warmer, a small pouch of iron powder, with wavy"
            " heat arrows leaving it into the surroundings and a plus sign for heat out, marked iron rusts,"
            " exothermic, and below it the words goes by itself. The right panel shows an instant cold pack, a pouch"
            " of salt and water, with wavy heat arrows entering it from the surroundings and a minus sign for heat"
            " taken in, marked salt dissolves, endothermic, and below it the words goes by itself. A line between"
            " the panels asks: both run by themselves, so heat out cannot be the whole reason.")
def two_spontaneous(c):
    xl, xr = 2.2, 6.2
    yp = 1.9
    # left: hand warmer, heat out
    pouch(c, xl, yp, "iron\npowder")
    for ang_x in (-1.0, 0.0, 1.0):
        heat_wave(c, xl + 0.7 * ang_x * 0.4, yp + 0.6, xl + ang_x, yp + 1.2, color="accent", amp=0.05)
    c.text((xl, yp + 1.35), "heat out", pos="center", size="footnotesize", color="accent")
    c.text((xl, yp - 0.8), "iron rusts, exothermic", pos="center", size="footnotesize", color="ink")
    c.text((xl, yp - 1.1), "goes by itself", pos="center", size="footnotesize", color="mutedtext")
    # right: cold pack, heat in
    pouch(c, xr, yp, "salt\nand water")
    for ang_x in (-1.0, 0.0, 1.0):
        heat_wave(c, xr + ang_x, yp + 1.2, xr + 0.7 * ang_x * 0.4, yp + 0.6, color="muted", amp=0.05)
    c.text((xr, yp + 1.35), "heat in", pos="center", size="footnotesize", color="muted")
    c.text((xr, yp - 0.8), "salt dissolves, endothermic", pos="center", size="footnotesize", color="ink")
    c.text((xr, yp - 1.1), "goes by itself", pos="center", size="footnotesize", color="mutedtext")
    # dividing line and question
    c.segment((4.2, 0.6), (4.2, 3.0), color="light", width=0.8)
    c.text((4.2, 0.25), "both run by themselves: heat out is not the whole reason", pos="center",
           size="footnotesize", color="ink")
