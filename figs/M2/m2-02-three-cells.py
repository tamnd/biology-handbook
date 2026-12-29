"""M2, Chapter 2, fig:m2-02-three-cells (section 4). The standard value and the real value side by side, in three cells."""

from _m2_02 import RT37, STANDARD, Plot, inch, lines, math, say, tint, w
from bhb.figlib import figure

W, H = w(1), 3.35
P = Plot((0.50, 0.32, 5.2, 2.52), (0, 3), (-66, 0))
# ATP, ADP and phosphate in mmol/L: the table of section 4
CELLS = [(r"human|red cell\strut", 2.25, 0.25, 1.65), (r"calf muscle|at rest\strut", 8.2, 0.01593, 3.96), (r"\textit{Escherichia coli}|on glucose\strut", 9.6, 0.56, 20.0)]
WIDE = 0.27


@figure("m2-02-three-cells", size=(W, H), aspect="equal",
        alt="A bar chart of free energy that falls below a zero line. For each of three cells there are two bars. The pale bar is the standard value, 30.5 kilojoules per "
            "mole below zero, the same three times. The full bar is the value in the cell: 52.7 for the human red cell, 60.9 for the resting calf muscle, 47.9 for the "
            "bacterium. A bracket on each full bar marks the extra part that comes from the mixture.")
def three_cells(c):
    c.view(0, W, 0, H)
    inch(c)
    for y in range(-60, 1, 20):
        a = P(0, y)
        c.path([a, (a[0] - 0.05, a[1])], color="ink", width=0.8)
        c.label((a[0] - 0.05, a[1]), f"{y}", pos="left", gap=3)
    say(c, 0.06, 3.21, "free energy change, kJ/mol", pos="right", gap=0)
    for k, (words, atp, adp, pi) in enumerate(CELLS):
        value = STANDARD + RT37 * math.log(adp * pi / atp / 1000)
        for x, y, fill in ((k + 0.27, STANDARD, tint("accent", 0.72)), (k + 0.27 + WIDE, value, "accent")):
            a, b = P(x - WIDE / 2, 0), P(x + WIDE / 2, y)
            c.polygon([a, (b[0], a[1]), b, (a[0], b[1])], fill=fill, color="white", width=0.8)
            c.label(((a[0] + b[0]) / 2, b[1]), f"{y:.1f}", pos="below", gap=3)
        # the part that the mixture adds
        x = P(k + 0.27 + 1.5 * WIDE, 0)[0] + 0.05
        u, v = P(0, STANDARD)[1], P(0, value)[1]
        c.path([(x, u), (x + 0.06, u), (x + 0.06, v), (x, v)], color="ink", width=0.9)
        c.label((x + 0.10, (u + v) / 2), f"{value - STANDARD:.1f}", pos="right", gap=0)
        lines(c, (P(k + 0.27 + WIDE / 2, 0)[0], 2.57), words, pos="above", gap=0)
    c.path([P(0, 0), P(3, 0)], color="ink", width=1.2)
    c.path([P(0, 0), P(0, -66)], color="ink", width=1.0)
    c.path([P(0, STANDARD), P(3, STANDARD)], color="ink", width=0.8, dash="dashed")
    y = 0.12
    for x, fill, words in ((0.9, tint("accent", 0.72), "standard value"), (2.45, "accent", "in the cell")):
        c.polygon([(x, y - 0.05), (x + 0.16, y - 0.05), (x + 0.16, y + 0.05), (x, y + 0.05)], fill=fill, color="white", width=0.4)
        say(c, x + 0.23, y, words, pos="right", gap=0)
