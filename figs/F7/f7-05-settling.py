"""F7, Chapter 5, fig:f7-05-settling. The three forces on a grain of quartz, and three grains that sink."""

from _f7_05 import CODE, GLASS, SAND, WATER, inch, lines, say  # noqa: F401
from bhb.figlib import figure

QUARTZ, LIQUID = 2650, 1000
WEIGHT = 1.42
LIFT = WEIGHT * LIQUID / QUARTZ
DRAG = WEIGHT - LIFT
STEP = 0.235
EDGE = "#8B6B35"


@figure(
    "f7-05-settling",
    size=(5.29, 3.5),
    alt=(
        "Panel a: a round grain with a long arrow down, the weight, and two shorter arrows up, buoyancy and drag. "
        "Panel b: a column of water with three grains that started together. The smallest has sunk 1 step, the grain of "
        "twice the width 4 steps, and that of three times the width 9 steps."
    ))
def settling(c):
    inch(c)
    # (a) the forces: buoyancy and drag stand one on the other, as long as the weight
    x, y = 0.95, 1.86
    c.rounded_rect(0.05, 0.34, 2.15, 3.42, 0.05, fill=WATER, color=None)
    c.circle((x, y), 0.27, fill=SAND, color=EDGE, width=1.2)
    c.arrow((x, y), (x, y - WEIGHT), color="ink", width=2.2)
    c.arrow((x, y), (x, y + LIFT), color="series1", width=2.2)
    c.arrow((x, y + LIFT), (x, y + WEIGHT), color="series2", width=2.2)
    c.point((x, y), r=2.2)
    say(c, x + 0.12, y - 0.95, "weight", pos="right", gap=0)
    say(c, x + 0.12, y + 0.42, "buoyancy", pos="right", gap=0, color="series1")
    say(c, x + 0.12, y + 0.98, "drag", pos="right", gap=0, color="series2")
    say(c, 1.1, 0.13, "(a) three forces")
    # (b) three grains after the same time
    left, right, top = 3.02, 4.72, 2.86
    c.polygon([(left, 0.42), (right, 0.42), (right, top + 0.14), (left, top + 0.14)], fill=WATER, color=None, width=0)
    c.polyline([(left, top + 0.34), (left, 0.42), (right, 0.42), (right, top + 0.34)], color=GLASS, width=1.4)
    for n in (0, 1, 4, 9):
        v = top - n * STEP
        c.segment((left, v), (left + 0.07, v), color=GLASS, width=1.0)
        c.label((left - 0.03, v), str(n), pos="left", gap=1.5)
    lines(c, (2.72, top - 2.5 * STEP - 0.02), "steps|sunk", pos="left", align="right", gap=0)
    for k in (1, 2, 3):
        x = left + 0.37 + 0.5 * (k - 1)
        r = 0.047 * k
        v = top - STEP * k * k
        c.circle((x, top), r, color=EDGE, width=0.7, dash="densely dashed")
        c.segment((x, top - r - 0.01), (x, v + r + 0.01), color=EDGE, width=0.8, dash="dotted")
        c.circle((x, v), r, fill=SAND, color=EDGE, width=1.1)
        c.label((x, top + 0.29), str(k), pos="center")
    say(c, (left + right) / 2, top + 0.51, "width of the grain")
    say(c, (left + right) / 2, 0.13, "(b) three widths")
