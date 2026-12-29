"""M2, Chapter 9, fig:m2-09-lab-cups. An example with made-up numbers, the ones of the table in the lab."""

from collections import Counter

from _m2_09 import BACK, MARK, inch, lines, tint
from bhb.figlib import figure

ROWS = [("warm", 0.92, [4, 4, 4, 6, 6]), ("room", 0.54, [8, 10, 10, 10, 12]), ("ice", 0.16, [24, 26, 28, 28, 28])]
TIMES = [2, 4, 6, 8, 10, 12, 14]
BLUE, RED, YELLOW = "#22357E", "#A34A4A", "#E9B64A"
# the colour of a drop: blue at first, red shortly before the blue is gone, then the colour of iodine
PLATE = {"warm": [RED] + [YELLOW] * 6, "room": [BLUE, BLUE, RED, RED] + [YELLOW] * 3, "ice": [BLUE] * 7}


@figure("m2-09-lab-cups", size=(5.29, 2.3), panels=2, ratios=(1.0, 1.0),
        alt="Left, a plate with three rows of drops from 2 to 14 minutes. The warm row turns yellow first, the room row"
            " later, and the ice row stays blue. Right, a dot graph of the time until the blue is gone: about 5 minutes"
            " in the warm bath, 10 in the room and 27 on ice.")
def draw(plate, dots):
    for c in (plate, dots):
        inch(c)
        for p in ((-0.48, -0.36), (2.04, 1.24)):
            c.circle(p, 0.001, color="white", width=0.1, layer=BACK)
        for name, y, _ in ROWS:
            lines(c, (-0.10, y), name, pos="left", gap=0)
    x = [0.12 + 0.28 * k for k in range(7)]
    plate.rounded_rect(-0.05, -0.04, 1.97, 1.12, 0.12, fill="white", color="ink", width=1.0, layer=BACK)
    for name, y, _ in ROWS:
        for q, color in zip(x, PLATE[name], strict=True):
            plate.circle((q, y), 0.095, fill=tint(color, 0.12), color="ink", width=0.6, layer=MARK)
    for q, t in zip(x, TIMES, strict=True):
        plate.label((q, -0.07), str(t), pos="below")
    lines(plate, (0.96, -0.26), "minutes", pos="below", gap=0)
    k = 1.9 / 30
    dots.segment((0, -0.04), (30 * k, -0.04), width=0.9)
    for t in (0, 10, 20, 30):
        dots.segment((t * k, -0.04), (t * k, -0.08), width=0.7)
        dots.label((t * k, -0.09), str(t), pos="below")
    lines(dots, (15 * k, -0.26), "minutes", pos="below", gap=0)
    for _, y, data in ROWS:
        dots.segment((0, y - 0.13), (30 * k, y - 0.13), color="light", width=0.5, layer=BACK)
        for t, n in Counter(data).items():
            for i in range(n):
                dots.circle((t * k, y - 0.085 + 0.105 * i), 0.048, fill=tint("series1", 0.45), color="ink", width=0.6, layer=MARK)
    plate.caption, dots.caption = "one day, a drop every 2 minutes", "until the blue is gone, 5 days"
