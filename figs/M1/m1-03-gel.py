"""M1, Chapter 3, fig:m1-03-gel. A drawing of a gel with SDS, and the line of its markers."""

import math

from _m1_03 import CODE, PALE, inch, say  # noqa: F401
from bhb.figlib import figure, tint

MARKERS = (100, 75, 50, 25, 10)
HIGH = 2.3  # inches for 70 mm of gel


def run(mass):
    """The distance in mm of a chain of this mass (in thousands) on the made-up gel."""
    return 62 - 54 * math.log10(mass / 10)


@figure(
    "m1-03-gel",
    size=(5.29, 3.1),
    alt=(
        "Panel a: a drawing of a gel with four lanes. The lane with markers has bands at 100, 75, 50, 25 and "
        "10 thousand. The extract has strong bands near 77, 45 and 28 thousand and a weaker one near 14 "
        "thousand. After the charge column there is one strong band near 14 thousand and two faint ones above "
        "it. After the size column there is only the band near 14 thousand. Panel b: a chart of the mass on a "
        "scale with equal steps for equal factors against the distance in millimetres. The five markers lie on "
        "a falling straight line. A dashed line leads from 53 millimetres to the line and to a mass of 14.7 "
        "thousand."
    ))
def gel(c):
    inch(c)

    def y(mm):
        return HIGH * (1 - mm / 70)

    c.rounded_rect(0, 0, 2.36, HIGH, 0.03, fill=PALE, color="ink", width=0.9)
    lanes = [
        ("markers", [(m, 2.0) for m in MARKERS]),
        ("extract", [(77, 3.6), (45, 5.4), (28, 3.4), (60, 0.9), (36, 0.9), (14.7, 2.0)]),
        ("charge", [(14.7, 5.0), (77, 0.8), (30, 0.8)]),
        ("size", [(14.7, 4.6)]),
    ]
    for k, (name, bands) in enumerate(lanes):
        x = 0.31 + 0.58 * k
        say(c, x, HIGH + 0.14, name)
        c.rounded_rect(x - 0.21, HIGH - 0.09, x + 0.21, HIGH - 0.03, 0.01, fill=tint("muted", 0.4), color=None)
        for mass, width in bands:
            c.segment((x - 0.19, y(run(mass))), (x + 0.19, y(run(mass))), color="ink" if k == 0 else "series1", width=width)
    for m in MARKERS:
        c.text((-0.03, y(run(m))), f"${m}$", pos="left")
    # (b) the line of the markers
    x0, wide = 3.2, 1.66

    def at(mm, mass):
        return x0 + wide * mm / 70, HIGH * (math.log10(mass) - 0.9) / 1.15

    c.arrow((x0, 0), (x0 + wide + 0.12, 0), width=0.7)
    c.arrow((x0, 0), (x0, HIGH), width=0.7)
    for mm in (0, 20, 40, 60):
        c.tick(at(mm, 10 ** 0.9), (0, 1))
        c.label(at(mm, 10 ** 0.9), f"{mm}", pos="below", gap=3, size="footnotesize", tick=True)
    for m in MARKERS:
        c.tick(at(0, m), (1, 0))
        c.label(at(0, m), f"{m}", pos="left", gap=3, size="footnotesize", tick=True)
    c.segment(at(5, 10 ** ((62 - 5) / 54 + 1)), at(66, 10 ** ((62 - 66) / 54 + 1)), color="ink", width=1.1)
    for m in MARKERS:
        c.point(at(run(m), m), r=2.4)
    c.polyline([at(53, 10 ** 0.9), at(53, 14.68), at(0, 14.68)], color="series1", width=1.0, dash="dashed")
    c.text((x0 + 0.62, at(0, 14.68)[1] + 0.02), "$14.7$", pos="above", color="series1")
    c.text((x0 + 0.08, HIGH + 0.04), "mass (thousands)", pos="above")
    c.text((x0 + wide / 2, -0.2), "distance (mm)", pos="below")
    say(c, 1.18, -0.3, "(a)")
    say(c, x0 - 0.3, -0.3, "(b)")
