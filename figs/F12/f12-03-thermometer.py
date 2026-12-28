"""F12, Chapter 3, fig:f12-03-thermometer (04-what-heat-does.md). A thermometer from the freezer to boiling water, with what happens to microbes at each height."""

import numpy as np

from _f12_03 import DARK, GREY, box, dot, head, oval, rect, say, scatter, view, w
from bhb.figlib import figure, tint

W, H = w(1), 3.60
XT = 1.62
XV = 5.05
ZONE = tint("accent", 0.86)


def at(t):
    return 0.34 + (t + 20) * 0.0252


@figure("f12-03-thermometer", size=(W, H), aspect="equal",
        alt="A tall thermometer from minus 20 to 100 degrees Celsius. Things of the kitchen stand on the left, what happens to microbes on the right, with a round view at the edge. "
            "Minus 18, freezer: growth stops, many live on. 0 to 5, refrigerator: growth is slow. 5 to 60, a coloured band, the danger zone: many kinds grow well; a June day in Ha Noi, 26 "
            "to 34, lies inside it. Above 60, food kept hot: growth stops. 70, middle of cooked food: nearly all dangerous microbes die. 100, boiling water: some spores and toxins remain.")
def scale(c):
    c.view(0, W, 0, H)
    rect(c, 0.02, at(5), W - 0.02, at(60), fill=ZONE, color=None)
    c.polygon(box(XT, (at(-22) + at(106)) / 2, 0.085, (at(106) - at(-22)) / 2, 0.084), fill="white", color="ink", width=1.3)
    c.circle((XT, at(-25)), 0.15, fill=DARK, color="ink", width=1.2)
    c.path([(XT, at(-25)), (XT, at(70))], color=DARK, width=5.0)
    for t in range(-10, 101, 10):
        c.path([(XT + 0.085, at(t)), (XT + (0.17 if t % 20 == 0 else 0.13), at(t))], color="ink", width=0.8)
    marks = [(-18, "freezer", "−18 °C", "growth stops, many live on"), (0.5, "refrigerator", "0 to 5 °C", "growth is slow"),
             (30, "June day in Ha Noi", "26 to 34 °C", "many kinds grow well"), (63.5, "food kept hot", "above 60 °C", "growth stops"),
             (71.5, "middle of cooked food", "70 °C", "nearly all dangerous ones die"), (100, "boiling water", "100 °C", "some spores, toxins remain")]
    x = XT + 1.24
    for t, thing, number, words in marks:
        say(c, XT - 0.20, at(t), thing, pos="left")
        head(c, XT + 0.24, at(t), number, pos="right")
        say(c, x, at(t), words, pos="right")
    head(c, x, at(47), "danger zone, 5 to 60 °C", pos="right")
    for t, r, n, alive in ((-18, 0.18, 7, 7), (0.5, 0.18, 9, 9), (30, 0.30, 60, 60), (76, 0.18, 9, 1), (100, 0.18, 9, 1)):
        view(c, XV - (0.10 if r > 0.2 else 0), at(t), r)
        for i, (u, v) in enumerate(scatter(n, r - 0.04, seed=21 + n)):
            p = (XV - (0.10 if r > 0.2 else 0) + u, at(t) + v)
            if i < alive:
                dot(c, *p, 0.024)
            else:
                c.polygon(oval(*p, 0.021, n=16), fill="white", color=GREY, width=0.7)
