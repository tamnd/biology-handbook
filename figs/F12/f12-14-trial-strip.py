"""F12, Chapter 14, fig:f12-14-trial-strip (03-medicines-drawn-by-lot.md). A fair trial in four steps, with the counts of the polio trial of 1954 (Meier 1972)."""

from _f12_14 import GREY, PALE, RED, coin, pawn, say, vial, w
from bhb.figlib import figure

W, H = 2.55, 1.18
VACCINE, SALT = 57 / 200745 * 1e5, 142 / 201229 * 1e5
assert round(VACCINE) == 28 and round(SALT) == 71


def six(c, x, y, fill, s=0.34, gap=0.15):
    for i in range(6):
        pawn(c, x + gap * (i - 2.5), y, s, fill=fill)


@figure("f12-14-trial-strip", size=(w(1), 2.95), aspect="equal", panels=4, cols=2,
        alt="Four panels. Panel a: a group of twelve children in a row, all the same. Panel b: a coin in the middle, and arrows to two groups of six. "
            "Panel c: two bottles that look the same, with the code numbers 27 and 58, one above each group. "
            "Panel d: at the end of the summer, two bars: vaccine 28, salt water 71, for each 100,000 children.")
def draw(a, b, c, d):
    for p, words in zip((a, b, c, d), ("parents say yes", "the lot decides", "nobody knows", "count at the end"), strict=True):
        p.view(0, W, 0, H)
        p.caption = words
    for i in range(12):
        pawn(a, W / 2 + 0.195 * (i - 5.5), 0.36, 0.46, fill=PALE)
    coin(b, W / 2, 0.92, 0.20)
    for k in (-1, 1):
        b.arrow((W / 2 + 0.24 * k, 0.84), (W / 2 + 0.60 * k, 0.56), color="ink", width=1.5)
        for p in (b, c):
            six(p, W / 2 + 0.66 * k, 0.10, PALE)
        vial(c, W / 2 + 0.66 * k, 0.53, 0.62, "27" if k < 0 else "58")
    for y, v, words, fill in ((0.80, VACCINE, "vaccine", GREY), (0.36, SALT, "salt water", RED)):
        say(d, 0.80, y, words, pos="left")
        d.polygon([(0.84, y - 0.13), (0.84 + 0.0185 * v, y - 0.13), (0.84 + 0.0185 * v, y + 0.13), (0.84, y + 0.13)], fill=fill, color="ink", width=0.9)
        say(d, 0.88 + 0.0185 * v, y, str(round(v)), pos="right")
    d.segment((0.84, 0.14), (0.84, 1.02), color="ink", width=1.0)
