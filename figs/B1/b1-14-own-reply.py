"""B1, Chapter 14, fig:b1-14-own-reply (04-harm-from-the-microbe-and-from-the-body.md). Two kinds of mice, with endotoxin only and with living bacteria."""

from _b1_14 import SHADE, box, head, say, w
from bhb.figlib import figure
from bhb.figlib import bio
from bhb.figlib.tikz import BACK

W, H = w(1), 2.75
X = (1.48, 3.38, W - 0.02)
Y = (0.02, 1.13, 2.24)


@figure("b1-14-own-reply", size=(W, H), aspect="equal",
        alt="A table of four fields with a mouse in each. The columns are: mice that sense endotoxin, and mice that do not sense it. The rows are: only endotoxin, no living bacteria, "
            "and living bacteria. Endotoxin only: the sensing mouse is ill, the other mouse is well. Living bacteria: the sensing mouse holds them off in most cases, the other mouse "
            "falls ill far more easily.")
def reply(c):
    c.view(0, W, 0, H)
    for k, (one, two) in enumerate((("mice that sense", "endotoxin"), ("mice that do not", "sense endotoxin"))):
        x = (X[k] + X[k + 1]) / 2
        head(c, x, H - 0.12, one)
        head(c, x, H - 0.31, two)
    rows = ((1, ("only endotoxin,", "no living bacteria"), ("ill", "well"), (True, False)),
            (0, ("living", "bacteria"), ("holds them off mostly", "falls ill far more easily"), (False, True)))
    for j, names, ends, ill in rows:
        y0, y1 = Y[j], Y[j + 1]
        for k, words in enumerate(names):
            say(c, X[0] - 0.08, (y0 + y1) / 2 + 0.10 - 0.19 * k, words, pos="left")
        for k in range(2):
            box(c, X[k], y0, X[k + 1], y1, fill=SHADE if ill[k] else "white", color="muted", width=0.9, layer=BACK)
            x = (X[k] + X[k + 1]) / 2
            bio.mouse(c, (x - 0.62, y0 + 0.36), long=0.70)
            say(c, x, y0 + 0.17, ends[k])
