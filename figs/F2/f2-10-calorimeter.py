"""F2, Chapter 10, fig:calorimeter. A simple coffee-cup calorimeter."""

from _f2_10 import CODE, cup, thermometer, w
from _f2_kit import lines
from bhb.figlib import figure


@figure("f2-10-calorimeter", size=(w(0.8), 3.0),
        alt="A cross-section of a simple coffee-cup calorimeter. An insulated cup holds water, drawn as a shaded"
            " region. A lid sits on top. A thermometer dips through the lid into the water, its scale marked. A"
            " stirrer also dips in. A label points to the water and reads known mass m. A label on the thermometer"
            " reads temperature rise delta T. Below the cup the equation q equals m times c sub p times delta T is"
            " written.")
def calorimeter(c):
    cup(c, 0, 0, 1.6, 1.5)
    c.rounded_rect(-0.86, 1.51, 0.86, 1.6, 0.03, width=0.9, fill="light")
    thermometer(c, -0.3, 0.4, 1.75, marks=7)
    c.segment((0.3, 0.32), (0.3, 1.95), width=1.1)
    c.path([(0.16, 0.32), (0.44, 0.32)], width=2.0)
    c.path([(0.2, 1.95), (0.4, 1.95)], width=2.0)
    for y, x, words, colour in ((2.02, 0.42, "stirrer", "muted"), (1.555, 0.88, "lid", "muted"),
                                (0.8, 0.45, r"known mass $m$\\of water", "ink")):
        c.segment((x, y), (1.05, y), color="muted", width=0.6)
        lines(c, (1.07, y), words, pos="right", align="left", color=colour)
    c.segment((0.66, 0.2), (1.05, 0.2), color="muted", width=0.6)
    lines(c, (1.07, 0.2), "insulated cup", pos="right", align="left", color="muted")
    c.segment((-0.36, 1.95), (-0.62, 1.95), color="accent", width=0.6)
    lines(c, (-0.64, 1.95), r"temperature\\rise $\Delta T$", pos="left", align="right", color="accent")
    c.label((0, -0.12), r"q = m\,c_p\,\Delta T", pos="below")
