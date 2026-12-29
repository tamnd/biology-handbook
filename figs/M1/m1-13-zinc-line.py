"""M1, Chapter 13, fig:m1-13-zinc-line. Zinc against activity in the samples of Keilin and Mann (1940)."""

from _m1_13 import ENZ, SUB, Graph, inch, tint
from bhb.figlib import figure

CATTLE = ((14.3, 0.0024), (133, 0.027), (500, 0.12), (833, 0.155), (1000, 0.162), (1375, 0.20), (1666, 0.264),
          (1825, 0.295), (2222, 0.32), (2220, 0.33))
SHEEP, PIG = (2380, 0.34), (667, 0.125)


@figure("m1-13-zinc-line", size=(4.7, 2.75),
        alt="A graph. Across: activity of one milligram, from 0 to 2,500 units. Up: zinc in percent of the dry mass,"
            " from 0 to 0.4. Ten dark dots for cattle and one ring for sheep and one square for pig lie close to a"
            " straight line that starts near zero and ends at 0.33 percent at 2,220 units.")
def draw(c):
    inch(c)
    g = Graph(c, 3.9, 1.85, (0, 2500), (0, 0.4), xticks=[0, 500, 1000, 1500, 2000, 2500], yticks=[0, 0.1, 0.2, 0.3, 0.4],
              xlabel="activity of one milligram (units)", ylabel="zinc (percent of the dry mass)")
    c.path([g(0, 0), g(2220, 0.33)], color="muted", width=1.1)
    for p in CATTLE:
        c.circle(g(*p), 0.042, fill=SUB, color=SUB, width=0.6)
    c.circle(g(*SHEEP), 0.050, fill="white", color=ENZ, width=1.3)
    x, y = g(*PIG)
    c.path([(x - 0.045, y - 0.045), (x + 0.045, y - 0.045), (x + 0.045, y + 0.045), (x - 0.045, y + 0.045)], closed=True,
           color="series2", width=0.9, fill=tint("series2", 0.4))
    c.text(g(*SHEEP) + (0.02, 0.05), "sheep", pos="above", size="small", gap=1, color=ENZ)
    c.text((x - 0.05, y + 0.05), "pig", pos="above left", size="small", gap=1, color="series2")
    c.text(g(1700, 0.215), "cattle", pos="right", size="small", gap=1, color=SUB)
