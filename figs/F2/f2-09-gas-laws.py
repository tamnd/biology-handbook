"""F2, Chapter 9, fig:gas-laws. The three ties inside the one ideal gas law, in three small panels: Boyle (p against
V), Charles (V against T) and Avogadro (equal volumes, equal numbers)."""

from _f2_09 import CODE, scatter, w  # noqa: F401
from bhb.figlib import figure, tint


def mini_axes(c, ox, oy, xlab, ylab):
    c.segment((ox, oy), (ox, oy + 3.0), color="ink", width=0.9, arrow="->")
    c.segment((ox, oy), (ox + 3.0, oy), color="ink", width=0.9, arrow="->")
    c.text((ox - 0.15, oy + 3.0), ylab, pos="left", size="footnotesize")
    c.text((ox + 3.0, oy - 0.15), xlab, pos="below", size="footnotesize")


@figure("f2-09-gas-laws", size=(w(0.95), 2.6), aspect="auto",
        alt="Three small panels showing the ties inside the ideal gas law. First, pressure against volume at fixed"
            " temperature, a curve that falls: double the pressure and the volume halves. Second, volume against"
            " temperature in kelvin at fixed pressure, a straight line through the origin. Third, two boxes of equal"
            " size at the same pressure and temperature, each holding the same number of dots though the dots are of"
            " different kinds.")
def gas_laws(c):
    # panel 1: Boyle, p against V, a falling curve
    mini_axes(c, 0.6, 0.8, "V", "p")
    boyle = [(0.9, 3.4), (1.2, 2.3), (1.6, 1.5), (2.2, 1.0), (3.0, 0.75), (3.6, 0.65)]
    c.spline(boyle, color="accent", width=1.3)
    c.text((2.1, 0.2), "fix T (Boyle)", pos="below", size="footnotesize", color="mutedtext")

    # panel 2: Charles, V against T, a line through the origin
    mini_axes(c, 4.8, 0.8, "T", "V")
    c.segment((4.8, 0.8), (7.6, 3.5), color="accent", width=1.3)
    c.text((6.2, 0.2), "fix p (Charles)", pos="below", size="footnotesize", color="mutedtext")

    # panel 3: Avogadro, two equal boxes with equal numbers of different dots
    for bx, col in ((9.2, "ink"), (10.7, "accent")):
        c.rounded_rect(bx - 0.5, 1.4, bx + 0.5, 2.8, 0.05, color="ink", width=0.9)
        for x, y in scatter((bx - 0.38, 1.55, bx + 0.38, 2.65), 5, seed=3):
            c.point((x, y), color=col, r=1.6)
    c.text((9.95, 0.9), "same V, p, T", pos="below", size="footnotesize", color="mutedtext")
    c.text((9.95, 0.2), "equal numbers (Avogadro)", pos="below", size="footnotesize", color="mutedtext")
