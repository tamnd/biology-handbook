"""F5, Chapter 7, fig:f5-07-three-crossings. Making and loss in the model of one protein, with k = 125 per hour, a half
point of 100 copies and a loss of 0.5 per hour. The numbers are made up.
"""

from _f5_07 import CODE, G, STRONG, Plot, making, rests, w  # noqa: F401
from bhb.figlib import figure


@figure("f5-07-three-crossings", size=(w(0.95), 3.1), aspect="equal",
        alt="A graph of copies per hour against copies in the cell from 0 to 280. The loss is a dashed straight line"
            " from zero. The making is a solid S-shaped curve. They meet at filled points at 0 and 200 and at an open"
            " point at 50. A line below the graph has the same points, with arrows that lead away from 50 and towards"
            " 0 and 200.")
def three_crossings(c):
    c.view(0, w(0.95), 0, 3.1)
    pl = Plot(c, 0.5, 1.12, 3.75, 1.68, 0, 280, 0, 140)
    pl.axes((0, 50, 100, 150, 200, 250), (50, 100), "", "copies per hour")
    pl.line([(x, making(x, STRONG)) for x in range(0, 281, 2)], color="accent", width=1.4)
    pl.line([(0, 0), (280, G * 280)], color="ink", width=0.9, dash="dashed")
    c.text((pl.x(280) + 0.06, pl.y(140)), "\\strut loss", pos="right", gap=0)
    c.text((pl.x(280) + 0.06, pl.y(making(280, STRONG)) - 0.03), "\\strut making", pos="right", gap=0, color="accent")
    y = 0.6
    c.segment((pl.x(0), y), (pl.x(280), y), color="ink", width=0.6)
    r = [0.0] + [v for v in rests(0, STRONG) if v > 1]
    for v, h in zip(r, (False, True, False)):
        c.point(pl.p(v, G * v), color="ink", hollow=h, r=2.4)
        c.segment((pl.x(v), y + 0.06), (pl.x(v), pl.y(G * v) - 0.05), color="muted", width=0.4, dash="dotted") if v else None
        c.point((pl.x(v), y), color="ink", hollow=h, r=2.4)
    for a, b in ((37, 14), (80, 104), (146, 170), (262, 238)):
        c.segment((pl.x(a), y), (pl.x(b), y), color="ink", width=1.3, arrow="->")
    for v, t in zip(r, ("off", "border", "on")):
        c.text((pl.x(v), y - 0.17), "\\strut " + t, pos="center")
    c.text((pl.x(140), 0.12), "\\strut copies in the cell", pos="center")
