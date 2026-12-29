"""M2, Chapter 4, fig:m2-04-staircase. The free energy along glycolysis in a red cell and at standard conditions, for one
mole of glucose, worked out for 37 degrees from Minakami and Yoshikawa 1966. Steps 6 to 10 count twice."""

from _m2_04 import BACK, inch, tint
from bhb.figlib import figure

STEPS = ("1", "2", "3", "4, 5", "6, 7", "8", "9", "10")
CELL = (0, -39.9, -40.1, -66.0, -66.9, -69.3, -70.4, -73.0, -103.8)
STANDARD = (0, -21.4, -19.3, -37.1, -6.3, -33.7, -24.8, -30.1, -81.2)
STEEP = {0: "-40", 2: "-26", 7: "-31"}
W, H, LOW = 0.53, 2.45, 110


@figure("m2-04-staircase", size=(5.29, 3.2), alt="Two staircases of free energy from 0 to minus 110 kilojoules per mole"
        " of glucose: a full line for the red cell with three high steps, a dashed one for standard conditions.")
def draw(c):
    inch(c)
    k, width = H / LOW, 8.75 * W
    c.path([(0, 0), (0, -H), (width, -H)], color="ink", width=0.8)
    for v in range(0, 101, 20):
        c.path([(-0.05, -v * k), (0, -v * k)], color="ink", width=0.8)
        c.label((-0.07, -v * k), f"-{v}" if v else "0", pos="left", gap=0)
    c.text((-0.33, 0.12), "free energy, kJ per mole of glucose", pos="above right", size="small", gap=0)
    for i, name in enumerate(STEPS):
        x = (i + 0.75) * W
        if i in STEEP:
            c.path([(x - W / 2, 0), (x + W / 2, 0), (x + W / 2, -H), (x - W / 2, -H)], closed=True,
                   fill=tint("ink", 0.94), color=tint("ink", 0.94), width=0.1, layer=BACK)
        c.text((x, -H - 0.05), name, pos="below", gap=0)
    c.text((width / 2, -H - 0.22), "step", pos="below", size="small", gap=0)
    for values, color, line in ((STANDARD, "series2", {"dash": "dashed", "width": 1.3}), (CELL, "series1", {"width": 2.0})):
        pts = [(0, 0)]
        for i in range(8):
            x = (i + 0.75) * W
            pts += [(x, values[i] * k), (x, values[i + 1] * k)]
        c.path([*pts, (width, values[8] * k)], color=color, **line)
    for i, word in STEEP.items():
        x = (i + 0.75) * W
        c.label((x, (CELL[i] * 0.42 + CELL[i + 1] * 0.58) * k), word, pos="right" if i == 7 else "left", gap=0.07)
    c.text((4.45 * W, -78 * k), "in a red cell", pos="below", size="small", gap=0)
    c.text((4.95 * W, -16 * k), "standard conditions", pos="right", size="small", gap=0)
