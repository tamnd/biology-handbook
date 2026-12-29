"""F5, Chapter 7, fig:f5-07-opening-plate. Two families of bacteria in one liquid, one on and one off, for three
divisions. After Novick and Weiner [novick1957]; the drawing shows no measured numbers.
"""

from _f5_07 import CODE, rod, w  # noqa: F401
from bhb.figlib import figure, tint


def tree(c, x, full):
    ys = (1.82, 1.4, 0.98, 0.56)
    pos = [[x], [x - 0.6, x + 0.6], [x - 0.9, x - 0.3, x + 0.3, x + 0.9],
           [x - 1.05 + 0.3 * i for i in range(8)]]
    for n in range(3):
        for i, a in enumerate(pos[n]):
            for b in pos[n + 1][2 * i:2 * i + 2]:
                c.segment((a, ys[n] - 0.07), (b, ys[n + 1] + 0.07), color="muted", width=0.6)
    for n in range(4):
        for a in pos[n]:
            rod(c, a, ys[n], full)


@figure("f5-07-opening-plate", size=(w(1), 2.45), aspect="equal",
        alt="Two family trees of bacteria side by side in one box marked the same liquid. On the left, marked on, a"
            " filled bacterium divides into two, four and eight filled ones. On the right, marked off, an empty one"
            " divides into two, four and eight empty ones.")
def opening_plate(c):
    W = w(1)
    c.view(0, W, 0, 2.45)
    c.rounded_rect(0.03, 0.03, W - 0.03, 2.06, 0.12, color="muted", width=0.6, fill=tint("water", 0.9))
    for x, full, a, b in ((1.4, True, "had a strong signal", "on"), (W - 1.4, False, "never had a strong signal", "off")):
        c.text((x, 2.3), "\\strut " + a, pos="center")
        c.segment((x, 2.19), (x, 1.92), color="ink", width=0.7, arrow="->")
        tree(c, x, full)
        c.text((x - 0.95, 1.82), "\\strut " + b, pos="center", color="accent" if full else "ink", size="large")
    c.text((W / 2, 0.24), "\\strut the same liquid, the same genes", pos="center")
