"""G2, Chapter 12, fig:g2-12-worm-stages. Which programme the larva runs at each stage, and whether LIN-14 protein is there."""

from _g2_12 import PLUM, inch, lines, say, worm
from bhb.figlib import figure, tint

ROWS = [
    ("normal worm", ("1", "2", "3", "4", "adult"), (1, 0, 0, 0, 0)),
    ("without lin-4", ("1", "1", "1", "1", "1"), (1, 1, 1, 1, 1)),
    ("without lin-14", ("2", "3", "4", "adult", "adult"), (0, 0, 0, 0, 0)),
]


@figure(
    "g2-12-worm-stages",
    size=(5.29, 3.3),
    alt=(
        "A table of boxes. Above it five worms grow from left to right, the four larval stages and the adult. Row 1, normal worm: programmes 1, 2, 3, 4 and adult, "
        "with a plum dot for LIN-14 protein in the first box only. Row 2, without lin-4: programme 1 in all five boxes, with a plum dot in each. "
        "Row 3, without lin-14: programmes 2, 3, 4, adult, adult, with no dot."
    ))
def worm_stages(c):
    inch(c)
    w, x0 = 0.8, 1.55
    for i, (n, long) in enumerate((("1st", 0.3), ("2nd", 0.42), ("3rd", 0.52), ("4th", 0.62), ("later", 0.72))):
        x = x0 + i * w
        worm(c, x, 2.95, long, 0.05 + 0.02 * i, waves=1.2, amp=0.08)
        say(c, x, 2.6, n)
    say(c, 0.0, 2.6, "stage", pos="right", gap=0)
    for k, (name, progs, dots) in enumerate(ROWS):
        y = 2.1 - 0.68 * k
        name = name.replace("lin-4", r"\textit{lin-4}").replace("lin-14", r"\textit{lin-14}")
        lines(c, (0.0, y), name.replace("without ", "without|"), pos="right", align="left", gap=0)
        for i, (p, d) in enumerate(zip(progs, dots, strict=True)):
            x = x0 + i * w
            c.rounded_rect(x - 0.37, y - 0.25, x + 0.37, y + 0.25, 0.04, fill=tint("muted", 0.9 if p == "1" else 1.0) if p != "adult" else tint("wall", 0.75), color="ink", width=0.8)
            c.text((x, y + (0.08 if d else 0)), r"\smash{" + p + r"}\vphantom{H}")
            if d:
                c.circle((x, y - 0.12), 0.06, fill=PLUM, color="ink", width=0.8)
    c.circle((1.24, 0.2), 0.06, fill=PLUM, color="ink", width=0.8)
    c.text((1.35, 0.2), "LIN-14 protein is there", pos="right", gap=1)
