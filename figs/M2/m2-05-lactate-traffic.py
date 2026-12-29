"""M2, Chapter 5, fig:m2-05-lactate-traffic. Lactate and glucose in the blood of fasted mice, and where lactate goes."""

from _m2_05 import Graph, inch, lines, tint
from bhb.figlib import figure

FLUX = [("glucose", 150.9, 46.7), ("lactate", 374.4, 112.4)]  # nmol per gram of mouse and minute, Hui 2017


@figure("m2-05-lactate-traffic", size=(5.30, 2.60),
        alt="(a) A bar chart of the turnover in the blood of fasted mice, in nanomoles for each gram of mouse and"
            " minute. Glucose 151 with an error bar from 104 to 198; lactate 374 with an error bar from 262 to 487."
            " (b) A scheme with a band for the blood in the middle. Glucose from the blood enters a cell on the left,"
            " which makes lactate and sends it into the blood. A cell on the right takes lactate up and turns it"
            " into carbon dioxide in the citric acid cycle.")
def draw(c):
    inch(c)
    g = Graph(c, 1.55, 1.70, (0, 2), (0, 500), yticks=(0, 100, 200, 300, 400, 500), ylabel="nmol/(g min)", at=(0.36, 0.0))
    for i, (word, m, sd) in enumerate(FLUX):
        x = 0.5 + i
        col = "series1" if i == 0 else "series2"
        c.path([g(x - 0.28, 0), g(x + 0.28, 0), g(x + 0.28, m), g(x - 0.28, m)], closed=True, fill=tint(col, 0.55), color=col, width=1.0)
        c.path([g(x, m - sd), g(x, m + sd)], color="ink", width=1.0)
        for v in (m - sd, m + sd):
            c.path([g(x - 0.08, v), g(x + 0.08, v)], color="ink", width=1.0)
        lines(c, g(x, 0) - (0, 0.05), word, pos="below", gap=0, color=col)
    lines(c, (1.13, -0.42), "(a)~in the blood of mice", pos="below", gap=0)
    # two cells and the blood between them
    x0, x1, y0, y1 = 3.27, 3.93, -0.10, 1.95
    c.path([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], closed=True, fill=tint("series5", 0.88), color=None)
    for x in (x0, x1):
        c.path([(x, y0), (x, y1)], color="series5", width=1.0)
    for a, b in ((2.20, 3.12), (4.08, 5.24)):
        c.rounded_rect(a, 0.05, b, 1.75, 0.16, fill=tint("ink", 0.95), color="ink", width=1.0)
    lines(c, (3.60, 2.00), "blood", pos="above", gap=0, color="series5")
    lines(c, (3.60, 1.42), "glucose", pos="above", gap=1)
    c.spline([(3.55, 1.38), (3.15, 1.32), (2.72, 1.26), (2.66, 1.02)], color="series1", width=1.4, arrow="->")
    lines(c, (2.66, 0.93), "pyruvate", pos="center")
    c.arrow((2.66, 0.84), (2.66, 0.58), color="series2", width=1.4)
    lines(c, (2.66, 0.48), "lactate", pos="center")
    c.spline([(2.92, 0.46), (3.30, 0.52), (3.80, 0.52), (4.28, 0.46)], color="series2", width=2.4, arrow="->")
    lines(c, (3.60, 0.55), "lactate", pos="above", gap=1)
    lines(c, (4.55, 0.46), "lactate", pos="center")
    c.arrow((4.62, 0.56), (4.62, 0.84), color="series2", width=1.4)
    lines(c, (4.62, 0.93), "pyruvate", pos="center")
    c.arrow((4.62, 1.03), (4.62, 1.24), color="series2", width=1.4)
    c.circle((4.62, 1.45), 0.17, color="series2", width=1.3, fill="white")
    c.label((4.62, 1.45), r"\mathrm{CO_2}", pos="center")
    lines(c, (3.72, -0.42), "(b)~one cell sends, another burns", pos="below", gap=0)
