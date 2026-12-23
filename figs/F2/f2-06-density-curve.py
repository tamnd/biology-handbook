"""F2, Chapter 6, fig:density-curve. The density of water against temperature (flowers2019): a curve that rises to a
peak near 4 degrees Celsius and then falls, with ice marked as a point well below the liquid."""

from _f2_06 import CODE, WATER, w  # noqa: F401
from bhb.figlib import figure, tint

# temperature (°C), density (kg/m^3), pure water at ordinary pressure (flowers2019)
DATA = [(0, 999.84), (2, 999.94), (4, 999.97), (6, 999.94), (8, 999.85), (10, 999.70)]

DMIN, DMAX = 999.65, 1000.00          # the window for the schematic vertical scale
Y0, Y1 = 1.0, 2.5                     # drawing heights for that window


def X(t):
    return 0.9 + t * 0.62


def Y(d):
    return Y0 + (d - DMIN) / (DMAX - DMIN) * (Y1 - Y0)


@figure("f2-06-density-curve", size=(w(0.8), 2.9), aspect="auto",
        alt="A graph. The horizontal axis is temperature in degrees Celsius from 0 to 10. The vertical axis is density"
            " in kilograms per cubic metre, over a narrow range near 1000. The curve rises from 0 degrees to a peak at"
            " about 4 degrees, then falls gently as temperature rises further. A dotted vertical line marks the peak at"
            " about 4 degrees Celsius. A separate point below the curve marks ice at 0 degrees, well below the liquid,"
            " labelled ice is lighter still.")
def density_curve(c):
    base = 0.9
    # axes
    c.segment((0.5, 0.15), (0.5, 2.75), color="ink", width=0.7)
    c.segment((0.5, base), (7.6, base), color="ink", width=0.8)
    # break on the y-axis: ice sits far below the liquid, not to scale
    c.segment((0.42, 0.62), (0.58, 0.72), color="ink", width=0.7)
    c.segment((0.42, 0.55), (0.58, 0.65), color="ink", width=0.7)
    # x ticks and labels
    for t, _ in DATA:
        c.tick((X(t), base), (0, 1), length=4.0)
        c.text((X(t), base - 0.05), str(t), pos="below", size="footnotesize", tick=True)
    c.label((6.9, base - 0.1), r"T\ (^{\circ}\mathrm{C})", pos="below", size="footnotesize")
    c.label((0.5, 2.8), r"\rho\ (\mathrm{kg/m^3})", pos="above", size="footnotesize")

    # the curve
    pts = [(X(t), Y(d)) for t, d in DATA]
    c.spline(pts, color=WATER, width=1.2)
    for p in pts:
        c.circle(p, 0.05, fill=WATER, color=WATER, width=0.4)

    # the peak near 4 °C
    peak = (X(4), Y(999.97))
    c.segment((peak[0], base), peak, color="muted", width=0.6, dash="dotted")
    c.label((peak[0], peak[1] + 0.08), r"\approx 4\,^{\circ}\mathrm{C}", pos="above", size="footnotesize",
            color="mutedtext")

    # ice, well below the liquid
    ice = (X(0), 0.3)
    c.circle(ice, 0.08, fill=tint(WATER, 0.45), color=WATER, width=0.8)
    c.text((ice[0] + 0.25, ice[1]), "ice is lighter still", pos="right", size="footnotesize", color="mutedtext")
