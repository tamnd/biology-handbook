"""M2, Chapter 9, fig:m2-09-cori-cycle. The round of carbon between muscle and liver, with a mark on carbon 1."""

import numpy as np
from _m2_09 import BACK, BLOOD, SUGAR, chain, inch, lines, tint
from _m2_map import coin
from bhb.figlib import figure

FLOW = {"color": BLOOD, "width": 1.6, "arrow": "->"}


def coins(c, x, y, n, sign, rows=1):
    per = n // rows
    c.label((x, y), sign, pos="center")
    for k in range(n):
        i, j = k % per, k // per
        coin(c, (x + 0.16 + 0.17 * i, y + ((rows - 1) / 2 - j) * 0.18), 3, r=0.075, word=None)


@figure("m2-09-cori-cycle", size=(5.29, 3.2),
        alt="A ring that turns clockwise between a liver on the left and a muscle on the right, with four coins paid for"
            " one round. Above, the blood carries glucose, with carbon 1 orange. In the muscle it becomes two lactates and two coins are earned. Below, the"
            " blood carries lactate, one with an orange carbon 3. In the liver six coins are paid, and in the new"
            " glucose either carbon 1 or carbon 6 is orange.")
def draw(c):
    inch(c)
    c.rounded_rect(0.0, 0.55, 1.55, 2.62, 0.16, fill=tint("#9A4B2B", 0.88), color="#9A4B2B", width=1.0, layer=BACK)
    c.rounded_rect(3.98, 0.55, 5.24, 2.62, 0.16, fill=tint(BLOOD, 0.90), color=BLOOD, width=1.0, layer=BACK)
    lines(c, (0.775, 2.47), "liver")
    lines(c, (4.61, 2.47), "muscle")
    # blood
    q, r = np.radians(np.linspace(0, 90, 16)), 0.30
    turn = [(r * (1 - np.cos(t)), r * np.sin(t)) for t in q]  # up and to the right
    way = turn + [(3.835 - x, y) for x, y in turn[::-1]]
    c.path([(0.775 + x, 2.67 + y) for x, y in way], **FLOW)
    c.path([(4.61 - x, 0.50 - y) for x, y in way], **FLOW)
    lines(c, (2.76, 3.05), "blood", pos="above", gap=0, color=BLOOD)
    lines(c, (2.76, 0.12), "blood", pos="below", gap=0, color=BLOOD)
    # what the blood carries
    chain(c, (2.26, 2.70), 6, pitch=0.2, hot=(1,))
    lines(c, (2.76, 2.55), "glucose", pos="below", gap=0)
    chain(c, (2.02, 0.47), 3, pitch=0.2, hot=(3,))
    chain(c, (3.10, 0.47), 3, pitch=0.2)
    lines(c, (2.76, 0.62), "two lactates", pos="above", gap=0)
    lines(c, (2.76, 1.66), "one round", pos="above", gap=0)
    coins(c, 2.35, 1.49, 4, "-")
    # muscle: down
    c.path([(4.61, 2.26), (4.61, 0.72)], color=SUGAR, width=1.6, arrow="->")
    coins(c, 4.76, 1.49, 2, "+")
    # liver: up
    c.path([(0.775, 0.72), (0.775, 1.46)], color=SUGAR, width=1.6, arrow="->", dash="dashed")
    coins(c, 0.89, 1.06, 6, "-", rows=2)
    lines(c, (0.775, 2.13), "new glucose", pos="above", gap=0)
    chain(c, (0.275, 2.02), 6, pitch=0.2, hot=(1,))
    lines(c, (0.775, 1.82), "or")
    chain(c, (0.275, 1.62), 6, pitch=0.2, hot=(6,))
