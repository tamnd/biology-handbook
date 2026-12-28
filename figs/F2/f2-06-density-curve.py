"""F2, Chapter 6, fig:density-curve. The density of water against temperature (flowers2019): a curve that rises to a
peak near 4 degrees Celsius and then falls, with ice marked as a point well below the liquid."""

from _f2_06 import CODE, WATER, w
from bhb.figlib import figure, tint

# temperature (°C), density (kg/m^3), pure water at ordinary pressure (flowers2019)
DATA = [(0, 999.84), (2, 999.94), (4, 999.97), (6, 999.94), (8, 999.85), (10, 999.70)]


def X(t):
    return 0.2 + 0.31 * t


def Y(d):
    """Inches up the axis for the densities of the liquid, from 999.6 to 1000.0."""
    return 0.55 + (d - 999.6) * 3.4


@figure("f2-06-density-curve", size=(w(0.8), 2.7),
        alt="A graph. The horizontal axis is temperature in degrees Celsius from 0 to 10. The vertical axis is density"
            " in kilograms per cubic metre, over a narrow range near 1000. The curve rises from 0 degrees to a peak at"
            " about 4 degrees, then falls gently as temperature rises further. A dotted vertical line marks the peak at"
            " about 4 degrees Celsius. A separate point below the curve marks ice at 0 degrees, well below the liquid,"
            " labelled ice is lighter still.")
def density_curve(c):
    # the axes; the vertical one is broken, because the ice lies far below the liquid
    c.arrow((0, 0), (3.6, 0), width=1.0)
    c.segment((0, 0), (0, 0.4), width=1.0)
    c.arrow((0, 0.47), (0, 2.1), width=1.0)
    for y in (0.4, 0.47):
        c.segment((-0.06, y - 0.03), (0.06, y + 0.03), width=1.0)
    for t in (0, 2, 4, 6, 8, 10):
        c.tick((X(t), 0), (0, 1))
        c.text((X(t), -0.03), str(t), pos="below", gap=1.5)
    for d in (999.7, 999.8, 999.9, 1000.0):
        c.tick((0, Y(d)), (1, 0))
        c.text((-0.03, Y(d)), f"{d:.1f}", pos="left")
    c.label((1.8, -0.2), r"T\ (^{\circ}\mathrm{C})", pos="below")
    c.label((0, 2.12), r"\rho\ (\mathrm{kg/m^3})", pos="above", gap=1)
    # the liquid, with its peak near 4 °C
    c.spline([(X(t), Y(d)) for t, d in DATA], color=WATER, width=1.5)
    for t, d in DATA:
        c.circle((X(t), Y(d)), 0.03, fill=WATER, color=None)
    c.segment((X(4), 0), (X(4), Y(999.97)), color="muted", width=0.8, dash="dotted")
    c.label((X(4), Y(999.97) + 0.03), r"\approx 4\,^{\circ}\mathrm{C}", pos="above")
    # ice, well below the liquid
    c.circle((X(0), 0.18), 0.05, fill=tint(WATER, 0.6), color=WATER, width=1.0)
    c.text((X(0) + 0.07, 0.18), "ice is lighter still", pos="right")
