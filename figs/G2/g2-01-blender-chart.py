"""G2, Chapter 1, fig:g2-01-blender-chart (section 3). Figure 1 of the paper of 1952: what came off the cells in the blender. Points read from the printed figure."""

from _g2_01 import inch, say, w
from bhb.figlib import figure

W, H = w(1), 3.0
S35 = [(0, 5), (0.4, 43), (0.7, 58), (1.5, 73), (2, 76), (4, 79), (8, 81)]
P32 = [(0, 16), (2, 30), (4, 34), (8, 36)]
LIVE = [(0, 100), (0.4, 108), (0.7, 99), (1.5, 111), (2, 86), (4, 95), (8, 94)]


@figure("g2-01-blender-chart", size=(W, H), aspect="equal",
        alt="A line chart. Across: running time of the blender from 0 to 8 minutes. Up: percent, 0 to 120. Three lines. Sulfur-35 in the fluid rises fast from about 5 to 73 at 1.5 "
            "minutes and ends at 81. Phosphorus-32 in the fluid starts at 16, reaches 30 at 2 minutes and ends at 36. Infected bacteria that still give phages stay between 86 and 111 and end at 94.")
def chart(c):
    inch(c, W, H)
    x0, y0, wide, high = 0.52, 0.52, 3.10, 2.18

    def at(t, v):
        return x0 + wide * t / 8, y0 + high * v / 120

    for v in range(0, 121, 20):
        c.path([at(0, v), at(8, v)], color="light", width=0.4)
        c.label((x0 - 0.04, at(0, v)[1]), str(v), pos="left", size="footnotesize", tick=True)
    for t in range(0, 9, 2):
        c.path([at(t, 0), (at(t, 0)[0], y0 - 0.05)], color="ink", width=0.5)
        c.label((at(t, 0)[0], y0 - 0.05), str(t), pos="below", size="footnotesize", tick=True)
    c.path([at(0, 120), at(0, 0), at(8, 0)], color="ink", width=0.7)
    say(c, 0.0, H - 0.11, "percent", "right")
    say(c, at(4, 0)[0], 0.11, "minutes in the blender")
    for data, color, dash in ((LIVE, "ink", "dotted"), (S35, "protein", "solid"), (P32, "dna", "dashed")):
        c.path([at(*p) for p in data], color=color, width=1.5, dash=dash)
        for p in data:
            x, y = at(*p)
            if color == "ink":
                c.circle((x, y), 0.038, fill="white", color="ink", width=1.0)
            elif color == "protein":
                c.circle((x, y), 0.042, fill=color, color="white", width=0.5)
            else:
                c.path([(x - 0.038, y - 0.038), (x + 0.038, y - 0.038), (x + 0.038, y + 0.038), (x - 0.038, y + 0.038)], closed=True, fill=color, color="white", width=0.5)
    x = at(8, 0)[0] + 0.12
    for v, a, b, color in ((104, "infected bacteria that", "still give phages", "ink"), (75, r"${}^{35}$S in the fluid", "(coat)", "protein"), (36, r"${}^{32}$P in the fluid", "(DNA)", "dna")):
        y = at(0, v)[1]
        say(c, x, y + 0.095, a, "right", color=color)
        say(c, x, y - 0.095, b, "right", color=color)
