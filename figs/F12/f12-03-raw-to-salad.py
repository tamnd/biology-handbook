"""F12, Chapter 3, fig:f12-03-raw-to-salad (05-hands-boards-and-raw-meat.md). The way of microbes from a raw chicken to a salad, and how it is closed."""

from _f12_03 import board, bowl, chicken, dot, hand, knife, lettuce, put, say, tap, w, washing
from bhb.figlib import figure

PANELS = 4           # one panel for each step of mech:f12-03-raw-to-salad
W, H = w(1), 1.98
PW = W / PANELS


@figure("f12-03-raw-to-salad", size=(W, H), aspect="equal",
        alt="Four panels. Panel a, raw meat: a raw chicken on a board, with coloured dots on it. Panel b, hands and board: a hand, a knife and a board, each with some of the "
            "dots. Panel c, salad: a bowl of lettuce with dots on the leaves. Panel d, the way is closed: hands under a running tap, and two boards, one with the chicken "
            "and one with the lettuce; no dots on the lettuce.")
def way(c):
    c.view(0, W, 0, H)
    for i, t in enumerate(["(a)~raw meat", "(b)~hands and board", "(c)~salad", "(d)~way closed"]):
        c.rounded_rect(PW * i + 0.03, 0.30, PW * (i + 1) - 0.03, H - 0.02, 0.07, color="muted", width=0.8, fill="white")
        say(c, PW * (i + 0.5), 0.14, t)
    # a
    x = PW * 0.5
    board(c, x, 0.78, 1.10)
    chicken(c, put(x - 0.03, 0.78, 1.0))
    for u, v in ((-0.36, 0.17), (-0.26, 0.33), (-0.12, 0.41), (0.04, 0.42), (0.10, 0.08), (-0.10, 0.08), (0.22, 0.24), (-0.30, 0.07), (0.33, 0.28), (-0.04, 0.30), (0.14, 0.17)):
        dot(c, x + u, 0.78 + v)
    # b
    x = PW * 1.5
    hand(c, put(x - 0.16, 1.36, 0.80))
    for u, v in ((-0.24, 0.42), (-0.07, 0.42), (0.10, 0.38), (0.26, 0.20), (-0.08, 0.12), (-0.46, 0.11), (0.08, -0.10), (-0.10, -0.20)):
        dot(c, x - 0.16 + 0.80 * u, 1.36 + 0.80 * v)
    knife(c, put(x + 0.36, 1.32, 0.80, 90))
    for u, v in ((0.40, -0.02), (0.37, 0.12), (0.34, 0.24)):
        dot(c, x + u, 1.32 - v)
    board(c, x, 0.56, 1.06)
    for u in (-0.38, -0.15, 0.08, 0.30):
        dot(c, x + u, 0.575)
    # c
    x = PW * 2.5
    lettuce(c, put(x, 1.02, 0.98))
    bowl(c, x, 1.02, 1.06, 0.46)
    for u, v in ((-0.34, 0.14), (-0.16, 0.30), (0.03, 0.38), (0.20, 0.25), (0.35, 0.12), (0.0, 0.12)):
        dot(c, x + u, 1.02 + v)
    # d
    x = PW * 3.5
    tap(c, x - 0.05, 1.70, 0.34, water=0.52)
    washing(c, x - 0.05, 1.34, 0.56, 0.9)
    board(c, x - 0.29, 0.60, 0.54)
    chicken(c, put(x - 0.31, 0.60, 0.48), 0.8)
    for u, v in ((-0.18, 0.08), (-0.08, 0.17), (0.0, 0.06), (0.08, 0.12)):
        dot(c, x - 0.31 + u, 0.60 + v, 0.024)
    board(c, x + 0.31, 0.60, 0.50)
    lettuce(c, put(x + 0.31, 0.62, 0.48), 0.8)
