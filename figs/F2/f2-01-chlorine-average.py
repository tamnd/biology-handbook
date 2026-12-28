"""F2, Chapter 1, fig:chlorine-average. The two isotopes of chlorine and their weighted average, 35.5.

Abundances from the open text (flowers2019): chlorine-35 about 76 percent, chlorine-37 about 24 percent.
"""

from _f2_01 import CODE, w  # noqa: F401
from _f2_kit import Part
from bhb.figlib import figure, tint

A, B = 34.0, 38.0                       # the range of the number line
AVG = 35.48


@figure("f2-01-chlorine-average", size=(w(0.85), 2.5),
        alt="A number line of mass from 34 to 38. Two bars stand on it: a tall bar at mass 35 labelled 76 percent for"
            " chlorine-35, and a shorter bar at mass 37 labelled 24 percent for chlorine-37. A dashed line stands at"
            " 35.5, between the two bars but closer to the 35 bar, labelled the relative atomic mass. An arrow shows"
            " that the average leans towards the taller, more common bar.")
def chlorine_average(c):
    c = Part(c, k=0.42)
    c.number_line(A, B, step=1.0, y=0.0)
    for mass, pct, h in [(35, "76\\%", 2.6), (37, "24\\%", 0.82)]:
        x = mass
        c.polygon([(x - 0.22, 0), (x + 0.22, 0), (x + 0.22, h), (x - 0.22, h)],
                  fill=tint("plastid", 0.55), color="ink", width=0.9)
        c.text((x - (0.12 if mass == 35 else 0), h + 0.28), f"chlorine-{mass}", pos="center", size="footnotesize")
        c.text((x - (0.12 if mass == 35 else 0), h + 0.72), pct, pos="center", size="footnotesize")
    c.segment((AVG, 0), (AVG, 3.9), color="accent", width=1.1, dash="dashed")
    c.text((AVG + 0.04, 3.7), "relative atomic mass, 35.5", pos="right", color="accent")
    c.arrow((36.4, 3.05), (AVG + 0.08, 3.05), color="muted", width=0.9)
    c.text((36.45, 3.05), "the average leans to 35", pos="right", color="muted")
