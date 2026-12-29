"""A2, Chapter 10, fig:a2-10-pressure-and-area (section 5). Pressure, total area and speed along the vessels. The areas are the values in the table of the section; the speeds are 5 L/min divided by them."""

from _a2_10 import PALE, log_axis, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.60
# two lines for each station. An empty group {} makes a line its own key, and "~" is an empty line that Vietnamese fills
STATIONS = (("aorta", "~"), ("small", "arteries"), ("arterioles", "~{}"), ("capillaries", ""), ("venules", "~{}{}"), ("small{}", "veins"), ("great", "veins{}"))
AREA = (2.5, 20, 40, 2500, 250, 80, 8)               # cm2
FLOW = 5000 / 60                                     # mL/s
AREA_WORDS = ("2.5", "20", "40", "2,500", "250", "80", "8")
SPEED_WORDS = ("33", "4.2", "2.1", "0.03", "0.33", "1.0", "10")
PRESSURE = [(0.0, 93), (0.5, 93), (1.2, 91), (2.0, 85), (2.3, 70), (2.7, 45), (3.0, 35), (3.5, 25), (4.0, 17), (4.6, 12), (5.4, 7), (6.2, 3), (7.0, 1)]
X0, DX = 0.62, 0.658


def x(k):
    return X0 + DX * k


def axis(c, y0, y1, ticks, name):
    c.segment((X0, y0), (x(7), y0), color="ink", width=0.8)
    c.segment((X0, y0), (X0, y1), color="ink", width=0.8)
    for y, words in ticks:
        c.segment((X0 - 0.05, y), (X0, y), color="ink", width=0.8)
        c.text((X0 - 0.08, y), words, pos="left")
    say(c, X0 + 0.02, y1 + 0.13, name, pos="right")


@figure("a2-10-pressure-and-area", size=(W, H), aspect="equal",
        alt="Three graphs, one above the other, with the same stations from left to right: aorta, small arteries, arterioles, capillaries, venules, small veins, great veins. "
            "Top: the pressure is about 93 millimetres of mercury in the aorta, 85 at the arterioles, falls to 35 at the entry of the capillaries, 17 at the venules and "
            "close to 0 in the great veins. Middle: the total area is 2.5 square centimetres in the aorta, 40 in the arterioles, 2,500 in the capillaries, 250 in the "
            "venules and 8 in the great veins, on a scale where each step is ten times. Bottom: the speed is 33 centimetres a second in the aorta, 0.03 in the "
            "capillaries and 10 in the great veins, on the same kind of scale.")
def three(c):
    c.view(0, W, 0, H)
    c.polygon([(x(3), 0.36), (x(4), 0.36), (x(4), 3.40), (x(3), 3.40)], fill=PALE, color=None)
    # pressure
    y0, y1 = 2.62, 3.34
    axis(c, y0, y1, [(y0, "0"), (y0 + 0.5 * (y1 - y0), "50"), (y1, "100")], "pressure in mmHg")
    p = [(x(k), y0 + v / 100 * (y1 - y0)) for k, v in PRESSURE]
    c.path(sh.spline(p, 8), color="series5", width=2.2)
    for k, v, du, dv in ((0.5, 93, 0, -0.14), (2, 85, 0.10, 0.10), (3, 35, 0.12, 0.09), (4, 17, 0.10, 0.10)):
        q = (x(k), y0 + v / 100 * (y1 - y0))
        c.circle(q, 0.035, fill="series5", color="ink", width=0.6)
        c.text((q[0] + du, q[1] + dv), str(v))
    # area and speed
    for (y0, y1), lo, hi, values, words, colour, name in (
            ((1.52, 2.20), 1, 10000, AREA, AREA_WORDS, "series1", "total area in cm²"),
            ((0.42, 1.10), 0.01, 100, [FLOW / a for a in AREA], SPEED_WORDS, "series2", "speed in cm a second")):
        ticks = [(1, "1"), (100, "100"), (10000, "10,000")] if hi > 1000 else [(0.01, "0.01"), (1, "1"), (100, "100")]
        axis(c, y0, y1, [(log_axis(v, lo, hi, y0, y1), t) for v, t in ticks], name)
        q = [(x(k + 0.5), log_axis(v, lo, hi, y0, y1)) for k, v in enumerate(values)]
        c.path(q, color=colour, width=1.8)
        for k, (pt, t) in enumerate(zip(q, words, strict=True)):
            c.circle(pt, 0.035, fill=colour, color="ink", width=0.6)
            c.text((pt[0], pt[1] + (-0.13 if t == "33" else 0.12)), t)
    for k, name in enumerate(STATIONS):
        for j, words in enumerate(name):
            if words:
                say(c, x(k + 0.5), 0.27 - 0.15 * j, words)
