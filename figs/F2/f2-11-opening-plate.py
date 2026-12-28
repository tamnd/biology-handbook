"""F2, Chapter 11, fig:opening-plate. A drop of dye spreading in water, and never gathering back."""

from _f2_11 import CLOUD, CODE, DYE, EVEN, PALE, glass, rim, w
from bhb.figlib import figure

WIDE, HIGH, PITCH = 1.3, 1.6, 1.85


@figure("f2-11-opening-plate", size=(w(1), 3.2),
        alt="Three glasses of water in a row, read left to right, with a time arrow beneath them pointing right. In"
            " the first glass a single drop of dark dye has newly fallen and sits as a tight blob near the top. In"
            " the second glass the dye has spread into a loose cloud. In the third glass the dye has spread evenly,"
            " so the whole glass is one pale, even colour. A curved arrow above the row, pointing from right back to"
            " left, is crossed out, with a note that the even colour never gathers itself back into a drop.")
def opening_plate(c):
    for i in range(3):
        glass(c, i * PITCH, 0, WIDE, HIGH, **({"water": EVEN} if i == 2 else {}))
    c.spline([(-0.12, 1.06), (-0.02, 1.2), (0.1, 1.18), (0.16, 1.05), (0.08, 0.93), (-0.06, 0.93)], closed=True, fill=DYE,
             color=None)
    cloud = [(-0.42, 0.72), (-0.36, 1.0), (-0.16, 1.18), (0.08, 1.14), (0.32, 1.17), (0.44, 0.92), (0.36, 0.68), (0.4, 0.46),
             (0.16, 0.36), (-0.04, 0.24), (-0.22, 0.38), (-0.38, 0.5)]
    for s, colour in ((1.0, PALE), (0.72, "#b19bc9"), (0.45, CLOUD)):
        c.spline([(PITCH + s * a + (1 - s) * 0.02, 0.78 + s * (b - 0.78) + (1 - s) * 0.2) for a, b in cloud], closed=True,
                 fill=colour, color=None)
    for i in range(3):
        rim(c, i * PITCH, 0, WIDE, HIGH)
    c.arrow((-0.6, -0.2), (2 * PITCH + 0.6, -0.2), width=1.1)
    c.text((PITCH, -0.23), "time", pos="below")
    c.spline([(2 * PITCH, 1.72), (1.6 * PITCH, 2.02), (PITCH, 2.12), (0.4 * PITCH, 2.02), (0, 1.72)], color="accent", width=1.3,
             arrow="->")
    for s in (-1, 1):
        c.segment((PITCH - 0.12, 2.12 - s * 0.12), (PITCH + 0.12, 2.12 + s * 0.12), color="accent", width=1.8)
    c.text((PITCH, 2.28), "the even colour never gathers back into a drop", pos="above", color="accent")
