"""F12, Chapter 2, fig:f12-02-apple-halves (section 3). Two halves of one apple at four times, plain and with lemon juice."""

from _f12_02 import apple_half, put, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.72
XS = [1.18, 2.32, 3.46, 4.60]
TIMES = ["at once", "30 minutes", "1 hour", "4 hours"]
PLAIN = [0.96, 0.80, 0.60, 0.42]
LEMON = [0.96, 0.96, 0.94, 0.84]


@figure("f12-02-apple-halves", size=(W, H), aspect="equal",
        alt="Eight apple halves in two rows and four columns. The columns are: at once, 30 minutes, 1 hour, 4 hours. In the upper row, without lemon, the cut "
            "face goes from nearly white to pale brown, then to brown and to dark brown. In the lower row, with lemon, the face stays nearly white in the "
            "first three columns and is a little darker in the last.")
def halves(c):
    c.view(0, W, 0, H)
    for x, words in zip(XS, TIMES, strict=True):
        say(c, x, H - 0.12, words)
    for y, words, shades in ((1.80, "plain", PLAIN), (0.58, "lemon", LEMON)):
        say(c, 0.02, y, words, pos="right")
        for x, s in zip(XS, shades, strict=True):
            apple_half(c, put(x, y, 1.02), tint("accent", s))
