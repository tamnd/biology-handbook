"""A2, Chapter 16, fig:a2-16-breath-route (section 1). One breath of oxygen from the mouth to a muscle of the thigh, and carbon dioxide on the way back, on the shared outlines of the body."""

import numpy as np

from _a2_16 import AIR, GREY, head, line, say, w
from _a2_body import TONE, Body
from bhb.figlib import figure, tint

W, H = w(1), 3.55
ROWS = [("1", "oxygen from one breath", "21 mL", "75 mL"), ("2", "oxygen in a litre of blood", "200 mL", "200 mL"), ("3", "blood in a minute", "5 L", "20 L"),
        ("4", "oxygen pressure in the fibre", "34 mmHg", "3 mmHg"), ("5", "oxygen left in a litre", "150 mL", "50 mL"), ("6", "carbon dioxide in a breath", "17 mL", "68 mL")]


@figure("a2-16-breath-route", size=(W, H), aspect="equal",
        alt="The outline of a man from the front, from the head to the knees, with the lungs, the heart and the muscles of the front of one thigh. A red line runs "
            "from the mouth (1) into a lung (2), to the heart (3) and down to the thigh (4). A blue line runs back from the thigh by a vein (5) to the heart and the "
            "lung and out of the mouth (6). A table beside it gives each number at rest and in a run. 1, oxygen from one breath: 21 and 75 mL. 2, oxygen in a litre "
            "of blood: 200 and 200 mL. 3, blood in a minute: 5 and 20 L. 4, oxygen pressure in the fibre: 34 and 3 mmHg. 5, oxygen left in a litre: 150 and 50 mL. "
            "6, carbon dioxide in a breath: 17 and 68 mL.")
def route(c):
    c.view(0, W, 0, H)
    s = 3.45 / 1250
    b = Body(c, view="front", at=(0.95, 0.0), s=s, about=(0, 475))
    b.draw("surface/skin", fill=TONE["skin"], width=0.8)
    b.draw("muscles/quadriceps", side="left", fill=TONE["meat"], width=0.6)
    b.draw("chest/lung", fill=AIR, width=0.6)
    b.draw("chest/trachea", fill="white", width=0.6)
    b.draw("chest/heart", fill=tint("energy", 0.62), width=0.7)
    red, blue = "accent", tint("dna", 0.10)
    p = b.p
    line(c, p(-6, 1560), p(-8, 1440), p(-22, 1370), p(-85, 1310), color=red, width=2.0)
    line(c, p(-85, 1310), p(-40, 1290), p(28, 1255), color=red, width=2.0)
    line(c, p(28, 1255), p(20, 1330), p(-2, 1300), p(8, 1100), p(40, 960), p(95, 850), p(110, 700), color=red, width=2.0)
    line(c, p(138, 700), p(122, 850), p(70, 965), p(34, 1100), p(42, 1210), color=blue, width=2.0)
    line(c, p(42, 1210), p(75, 1270), p(95, 1330), p(40, 1395), p(10, 1440), p(9, 1560), color=blue, width=2.0)
    for k, u, v in (("1", -45, 1560), ("2", -110, 1340), ("3", 58, 1240), ("4", 124, 672), ("5", 178, 850), ("6", 50, 1560)):
        q = p(u, v)
        c.circle(q, 0.085, fill="white", color="ink", width=0.8)
        c.text(q, k)
    x = 2.02
    y = 3.22
    head(c, 4.28, y, "at rest"); head(c, 4.93, y, "in a run")
    c.segment((x, y - 0.17), (W - 0.02, y - 0.17), width=0.8)
    for i, (k, words, rest, run) in enumerate(ROWS):
        yy = y - 0.40 - 0.41 * i
        c.circle((x + 0.09, yy), 0.085, fill="white", color=red if i < 4 else blue, width=1.4)
        c.text((x + 0.09, yy), k)
        say(c, x + 0.20, yy, words, pos="right")
        say(c, 4.28, yy, rest); say(c, 4.93, yy, run)
    y = 0.36
    c.segment((x, y), (x + 0.32, y), color=red, width=2.0); say(c, x + 0.36, y, "oxygen", pos="right")
    c.segment((x + 1.15, y), (x + 1.47, y), color=blue, width=2.0); say(c, x + 1.51, y, "carbon dioxide", pos="right")
