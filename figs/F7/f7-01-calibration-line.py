"""F7, Chapter 1, fig:f7-01-calibration-line. Two bands read back from a line of known samples, and ten blanks."""

from _f7_01 import CODE, CUT, KNOWN, SLOPE, frame, inch, mean, say, sd  # noqa: F401
from bhb.figlib import figure

BLANKS = (3, 6, 2, 5, 4, 7, 3, 5, 1, 4)
HIGH = 2.3


@figure(
    "f7-01-calibration-line",
    size=(5.33, 3.15),
    alt=(
        "Panel a: band units against nanograms of protein X, with five known samples on a rising straight line. Dashed "
        "paths go from a band of 100 to the line and down to 19 nanograms, and from 297 to 59 nanograms. A thick bar at "
        "each foot shows the interval of about 3 nanograms to each side. Panel b: ten blanks between 1 and 7 band units, "
        "a dashed line at 7.0, the limit of the blank, and a solid line at 10.0, the limit of detection."
    ))
def calibration(c):
    inch(c)
    at = frame(c, 0, 0, 2.75, HIGH, (0, 90), (0, 450), (0, 20, 40, 60, 80), (0, 100, 200, 300, 400))
    c.segment(at(0, CUT), at(88, CUT + 88 * SLOPE), color="ink", width=1.1)
    for u, v in KNOWN:
        c.point(at(u, v), r=2.6)
    for signal, half in ((100, 3.2), (297, 3.1)):
        x = (signal - CUT) / SLOPE
        c.polyline([at(0, signal), at(x, signal), at(x, 0)], color="series1", width=1.0, dash="dashed")
        c.segment(at(x - half, 0), at(x + half, 0), color="series1", width=4.0)
        c.text((at(x, 0)[0] + 0.06, 0.2), f"${x:.0f}$", pos="right", color="series1", gap=0)
    c.text((0.26, at(0, 297)[1]), "$297$", pos="above", color="series1", gap=2)
    c.text((0.2, at(0, 100)[1]), "$100$", pos="above", color="series1", gap=2)
    say(c, 1.375, -0.34, "protein X (ng)")
    say(c, -0.36, HIGH + 0.16, "(a) band", pos="right", gap=0)
    # ten blanks
    x0, wide = 3.4, 1.54
    b = frame(c, x0, 0, wide, HIGH, (0, 11), (0, 12), (), (0, 2, 4, 6, 8, 10, 12))
    top = mean(BLANKS) + 1.645 * sd(BLANKS)
    far = top + 1.645 * sd(BLANKS)
    for k, v in enumerate(BLANKS):
        c.point(b(k + 1, v), color="ink", hollow=True, r=2.4)
    c.segment(b(0, top), b(11, top), color="series1", width=1.1, dash="dashed")
    c.segment(b(0, far), b(11, far), color="series1", width=1.5)
    say(c, x0 + 0.08, b(0, top)[1] + 0.12, "limit of the blank", pos="right", gap=0)
    say(c, x0 + 0.08, b(0, far)[1] + 0.12, "limit of detection", pos="right", gap=0)
    say(c, x0 + wide / 2, -0.18, "ten blanks")
    say(c, x0 - 0.3, HIGH + 0.16, "(b) band", pos="right", gap=0)
