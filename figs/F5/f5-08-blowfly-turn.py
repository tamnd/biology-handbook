"""F5, Chapter 8, fig:f5-08-blowfly-turn (03-blowflies-in-a-cage.md). One turn of the swing in the four steps of
mech:f5-08-blowfly-turn: a cage, the liver in it, and what is on the way."""

from _f5_08 import CODE, blowfly, w, words  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 4           # one panel for each step of mech:f5-08-blowfly-turn
FEW = [(0.42, 0.95, 20), (1.62, 1.12, 150)]
MANY = [(0.3, 1.18, 40), (0.62, 1.24, -30), (0.98, 1.2, 80), (1.32, 1.25, 10), (1.7, 1.2, 130), (0.32, 0.86, -60),
        (0.68, 0.93, 160), (1.38, 0.94, 20), (1.72, 0.86, 100), (1.05, 0.93, -20)]
OLD = [(0.45, 1.15, 40), (1.05, 1.2, 170), (1.6, 1.0, -30)]
STEPS = [(FEW, 9, "few flies, many eggs"), (MANY, 9, "the crowd comes out"), (MANY, 0, "a crowd, few eggs"),
         (OLD, 0, "deaths, nobody new")]


@figure("f5-08-blowfly-turn", size=(w(1), 3.5), panels=PANELS, cols=2,
        alt="Four drawings of a cage with the same lump of liver. Panel a: two flies, and nine pupae in the tray below."
            " Panel b: ten flies and arrows from the tray into the cage. Panel c: ten flies and an empty tray. Panel d:"
            " three flies and an empty tray.")
def turn(cs):
    for i, (c, (who, young, name)) in enumerate(zip(cs, STEPS)):
        c.view(0, 2.5, 0.02, 1.55)
        c.rounded_rect(0.08, 0.5, 2.0, 1.48, 0.05, color="ink", width=1.0, fill="white")
        for x, y, a in who:
            blowfly(c, x, y, 0.21, angle=a, width=0.4)
        # the liver, the same in each cage
        c.polygon([(0.88, 0.56), (0.93, 0.68), (1.05, 0.72), (1.2, 0.69), (1.26, 0.58), (1.2, 0.54), (0.95, 0.53)],
                  fill=tint("ink", 0.35), color="ink", width=0.7)
        # the tray with the young stages
        c.path([(0.08, 0.34), (0.12, 0.1), (1.96, 0.1), (2.0, 0.34)], width=1.0)
        for k in range(young):
            x = 0.3 + 0.185 * k
            c.rounded_rect(x - 0.05, 0.14, x + 0.05, 0.2, 0.029, color="ink", width=0.6, fill=tint("accent", 0.6))
        if i == 1:
            for x in (0.5, 1.6):
                c.segment((x, 0.28), (x, 0.62), color="accent", width=1.1, arrow="->")
        if i == 0:
            c.text((2.06, 0.98), "\\strut cage", pos="right", gap=0, color="mutedtext")
            c.text((2.06, 0.22), "\\strut young", pos="right", gap=0, color="mutedtext")
            c.text((1.3, 0.66), "\\strut liver", pos="right", gap=0, color="mutedtext")
        c.caption = name
