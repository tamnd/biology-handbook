"""F2, Chapter 10, fig:calorimeter. A simple coffee-cup calorimeter."""

from _f2_10 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-10-calorimeter", size=(w(0.8), 3.1), aspect="auto",
        alt="A cross-section of a simple coffee-cup calorimeter. An insulated cup holds water, drawn as a shaded"
            " region. A lid sits on top. A thermometer dips through the lid into the water, its scale marked. A"
            " stirrer also dips in. A label points to the water and reads known mass m. A label on the thermometer"
            " reads temperature rise delta T. Below the cup the equation q equals m times c sub p times delta T is"
            " written.")
def calorimeter(c):
    # the cup: two walls for insulation
    c.path([(1.2, 2.6), (1.2, 0.9), (3.6, 0.9), (3.6, 2.6)], color="ink", width=1.0)
    c.path([(1.45, 2.6), (1.45, 1.12), (3.35, 1.12), (3.35, 2.6)], color="muted", width=0.7)
    # water
    c.region([(1.5, 1.15), (3.3, 1.15), (3.3, 2.25), (1.5, 2.25)], color="muted", k=0.72)
    # the lid
    c.path([(1.05, 2.6), (3.75, 2.6)], color="ink", width=1.2)
    # thermometer
    c.segment((2.1, 3.3), (2.1, 1.5), color="ink", width=0.9)
    c.point((2.1, 1.5), color="accent", r=2.2)
    for yy in (1.9, 2.3, 2.7):
        c.segment((2.1, yy), (2.22, yy), color="ink", width=0.6)
    # stirrer
    c.segment((3.0, 3.2), (3.0, 1.5), color="ink", width=0.8)
    c.segment((2.85, 1.5), (3.15, 1.5), color="ink", width=0.8)
    # labels
    c.label((3.4, 1.7), "m", pos="right", size="footnotesize", color="ink")
    c.text((3.55, 1.7), "known mass", pos="right", size="footnotesize", color="mutedtext")
    c.label((2.0, 3.0), r"\Delta T", pos="left", size="footnotesize", color="accent")
    c.label((2.4, 0.45), r"q = m\,c_p\,\Delta T", pos="center", size="footnotesize", color="ink")
