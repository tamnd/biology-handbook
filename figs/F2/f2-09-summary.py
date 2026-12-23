"""F2, Chapter 9, fig:summary. Four panels that trace one breath to the blood: the gas and its law, the air as a
column, the split into partial pressures, and the filling of the blood along the saturation curve."""

import math

from _f2_09 import CODE, scatter, w  # noqa: F401
from bhb.figlib import figure, tint


def panel_gas(c, x, y):
    c.rounded_rect(x - 0.7, y - 0.5, x + 0.7, y + 0.5, 0.06, color="ink", width=0.9)
    for px, py in scatter((x - 0.55, y - 0.35, x + 0.55, y + 0.35), 8, seed=5):
        c.point((px, py), color="muted", r=1.3)
    c.label((x, y - 0.85), r"pV = nRT", pos="below", size="footnotesize", color="accent")


def panel_column(c, x, y):
    c.polygon([(x - 0.4, y - 0.5), (x + 0.3, y + 0.5), (x + 0.7, y - 0.5)], fill=tint("ink", 0.85),
              color="ink", width=0.8)
    c.rounded_rect(x - 0.6, y - 0.5, x - 0.46, y + 0.5, 0.02, color="muted", width=0.7)
    for k, yy in enumerate((-0.4, -0.2, 0.05, 0.3)):
        c.point((x - 0.53, y + yy), color="muted", r=max(1.5 - 0.3 * k, 0.6))
    c.text((x, y - 0.85), "a third at the top", pos="below", size="footnotesize", color="accent")


def panel_mixture(c, x, y):
    for bx in (x - 0.35, x + 0.35):
        c.rounded_rect(bx - 0.28, y - 0.45, bx + 0.28, y + 0.45, 0.05, color="ink", width=0.8)
    for px, py in scatter((x - 0.6, y - 0.3, x - 0.12, y + 0.3), 6, seed=2):
        c.point((px, py), color="accent" if (px * 13) % 1 < 0.2 else "ink", r=1.3)
    for px, py in scatter((x + 0.12, y - 0.3, x + 0.6, y + 0.3), 3, seed=4):
        c.point((px, py), color="ink", r=1.3)
    c.text((x, y - 0.85), "share stays 1/5", pos="below", size="footnotesize", color="accent")


def panel_curve(c, x, y):
    pts = [(x - 0.55 + 1.1 * t / 12, y - 0.4 + 0.8 / (1 + math.exp(-(t - 5) * 1.0))) for t in range(13)]
    c.spline(pts, color="accent", width=1.2)
    c.point((x + 0.5, y + 0.38), color="ink", r=1.6)
    c.point((x - 0.2, y - 0.05), color="muted", r=1.6)
    c.text((x, y - 0.85), "98 at sea, 57 at summit", pos="below", size="footnotesize", color="accent")


PANELS = [panel_gas, panel_column, panel_mixture, panel_curve]


@figure("f2-09-summary", size=(w(0.95), 2.6), aspect="auto",
        alt="Four panels that trace one breath to the blood. First, a box of flying molecules with the ideal gas law"
            " p V equals n R T. Second, a column of air against a mountain, the pressure a third at the summit."
            " Third, two boxes of mixed gas, the oxygen share one fifth at both heights. Fourth, an S-shaped"
            " saturation curve, the blood near full at the sea value and only about half full at the summit value."
            " Below: the partial pressure of oxygen decides.")
def summary(c):
    for i, panel in enumerate(PANELS):
        x = 1.6 + i * 2.9
        panel(c, x, 1.7)
    c.text((6.0, 0.1), "the partial pressure of oxygen decides", pos="below", size="footnotesize", color="mutedtext")
