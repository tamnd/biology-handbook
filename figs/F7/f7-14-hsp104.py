"""F7, Chapter 14, fig:f7-14-hsp104. Three peptides of Hsp104 in six cultures, an example with made-up numbers."""

from _f7_14 import BLUE, CODE, HSP, Plot, inch, say  # noqa: F401
from bhb.figlib import figure

W, H = 5.29, 3.0


@figure(
    "f7-14-hsp104",
    size=(W, H),
    alt=(
        "Height of a peak divided by Pgk1, on an axis with steps of ten from 5 to 300, for three peptides of Hsp104. Each has three open points at 25 degrees and three full points at 37 degrees, with a bar at the mean. "
        "ILDSALVTAAQLAK goes from 60 to 182, VIGATTNNEYR from 24 to 74, EASLQEELEPLR from 9 to 25. The three peptides stand at different heights, and the step up is nearly the same in each."
    ))
def peptides(c):
    inch(c, W, H)
    f = Plot(c, (0.62, 0.72, 5.1, 2.62), (0, 3), (5, 300), logy=True)
    f.axes([], [10, 100], "", "height of the peak divided by Pgk1")
    for t in (5, 20, 50, 200):
        y = f(0, t)[1]
        c.segment((0.62, y), (0.585, y), width=0.6)
        c.label((0.57, y), f"{t}", pos="left", tick=True)
    for k, (name, cool, warm) in enumerate(HSP):
        for x, data, full in ((k + 0.28, cool, False), (k + 0.72, warm, True)):
            for i, v in enumerate(data):
                c.point(f(x + 0.055 * (i - 1), v), color=BLUE, r=2.8, hollow=not full)
            m = sum(data) / 3
            c.segment(f(x - 0.12, m), f(x + 0.12, m), width=1.2)
        a, b = sum(cool) / 3, sum(warm) / 3
        c.arrow(f(k + 0.43, a * 1.06), f(k + 0.57, b * 0.94), color="muted", width=1.0)
        say(c, f(k + 0.5, 5)[0], 0.53, name)
    c.point((1.35, 0.17), color=BLUE, r=2.8, hollow=True)
    say(c, 1.45, 0.17, "25~°C", pos="right")
    c.point((2.95, 0.17), color=BLUE, r=2.8)
    say(c, 3.05, 0.17, "37~°C", pos="right")
