"""F12, Chapter 16, fig:f12-16-summary (summary.md). The seven questions, each with a small picture."""

import numpy as np

from _f12_16 import GREY, RED, SHADE, SOFT, balance, coin, cup, field, folk, say, sheet, w
from bhb.figlib import figure
from bhb.figlib.bio import mouse

W, H = w(1), 2.36


def who(c, x, y):
    mouse(c, at=(x - 0.56, y), long=0.42)
    folk(c, x + 0.36, y, 0.56, SHADE, 0.9)


def many(c, x, y):
    c.stipple(field(x - 0.50, y + 0.16, 2, 2, 0.11), 0.06, color="accent")
    c.stipple(field(x - 0.04, y, 9, 9, 0.062), 0.038, color=GREY)


def versus(c, x, y):
    (a, b), (d, e) = balance(c, x, y, 0.62, 0.05, 0.9)
    folk(c, a, b - 0.02, 0.22, RED, 0.7)
    folk(c, d, e - 0.02, 0.22, "white", 0.7)


def big(c, x, y):
    pts = field(x - 0.28, y, 10, 10, 0.056)
    c.stipple(pts[7:], 0.030, color=GREY)
    c.stipple(pts[:7], 0.042, color="accent")


def money(c, x, y):
    for k in range(4):
        coin(c, x, y + 0.20 + 0.055 * k, 0.21, 0.9)


def again(c, x, y):
    sheet(c, x - 0.56, y, 0.40, 0.54, lines=6, k=0.8)
    sheet(c, x + 0.16, y, 0.40, 0.54, lines=6, k=0.8)
    t = np.radians(np.linspace(35, 145, 24))
    p = np.stack([x + 0.36 * np.cos(t), y + 0.44 + 0.30 * np.sin(t)], axis=1)
    c.path(p[:-3], color="accent", width=1.6)
    c.arrow(p[-5], p[-1], color="accent", width=1.6)


def now(c, x, y):
    cup(c, x - 0.40, y, 1.6)
    c.segment((x + 0.24, y), (x + 0.24, y + 0.58), color="ink", width=2.0)
    c.polygon([(x + 0.12, y + 0.42), (x + 0.52, y + 0.42), (x + 0.60, y + 0.49), (x + 0.52, y + 0.56), (x + 0.12, y + 0.56)], fill=SOFT, color="ink", width=0.8)
    c.polygon([(x + 0.36, y + 0.22), (x - 0.02, y + 0.22), (x - 0.10, y + 0.29), (x - 0.02, y + 0.36), (x + 0.36, y + 0.36)], fill=SHADE, color="ink", width=0.8)


@figure("f12-16-summary", size=(W, H), aspect="equal",
        alt="Seven small pictures in two rows, each with its question. Top row: 1 who, a mouse and a person; 2 how many, a few dots beside many; 3 compared with what, a pair of scales; 4 how big, a "
            "square of dots with some coloured. Bottom row: 5 who paid, a coin; 6 who repeated it, two sheets with an arrow back; 7 what now, a cup and a signpost with two arms.")
def summary(c):
    c.view(0, W, 0, H)
    top = [("1  who?", who), ("2  how many?", many), ("3  compared with what?", versus), ("4  how big?", big)]
    low = [("5  who paid?", money), ("6  who repeated it?", again), ("7  what now?", now)]
    for row, y in ((top, 1.50), (low, 0.30)):
        n = len(row)
        for k, (words, icon) in enumerate(row):
            x = W * (k + 0.5) / n
            icon(c, x, y)
            say(c, x, y - 0.17, words)
    c.segment((0.10, 1.18), (W - 0.10, 1.18), color="light", width=0.8)
