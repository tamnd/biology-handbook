"""F9, Chapter 12, fig:f9-12-record-chain (01-what-onesimus-told.md). From the word of Onesimus to the page of this book."""

from _f9_12 import FAINT, SHADE, head, lines, say, w
from bhb.figlib import figure

W, H = w(1), 2.45
WIDE = 1.10
X = (0.60, 1.96, 3.32, 4.68)
Y, LOW = 1.72, 0.42
STEPS = [
    (["tells, and", "shows his scar"], "Onesimus", "1706 to 1716", SHADE),
    (["writes a draft"], "Mather", "12 July 1716", "white"),
    (["prints the", "draft"], "Kittredge", "1912", "white"),
    ([], "this page", "2026", FAINT),
]


@figure("f9-12-record-chain", size=(W, H), aspect="equal",
        alt="Five boxes joined by arrows, from left to right. Onesimus tells and shows his scar, between 1706 and 1716. Mather writes a draft, 12 July 1716. From there one "
        "arrow goes to the print by Kittredge, 1912, and one goes down to a copy of the letter in London, from which a second arrow goes up to the print. The last box is "
        "this page, 2026. Under the first box stand the words: no page in his own hand. Under the second: one side speaks.")
def record_chain(c):
    c.view(0, W, 0, H)
    for k, (x, (words, who, when, fill)) in enumerate(zip(X, STEPS)):
        say(c, x, H - 0.12, when)
        c.rounded_rect(x - WIDE / 2, Y - 0.36, x + WIDE / 2, Y + 0.36, 0.05, fill=fill, color="ink", width=1.1)
        n = len(words)
        head(c, x, Y + 0.09 * n, who)
        lines(c, x, Y + 0.09 * n - 0.19, words, step=0.17)
        if k < 3:
            c.arrow((x + WIDE / 2 + 0.01, Y), (X[k + 1] - WIDE / 2 - 0.01, Y), color="ink", width=1.3)
    lines(c, X[0], Y - 0.50, ["no page in", "his own hand"], color="accent")
    lines(c, X[1] - 0.10, Y - 0.50, ["one side", "speaks"], color="accent")
    mid = (X[1] + X[2]) / 2
    c.rounded_rect(mid - 0.62, LOW - 0.27, mid + 0.62, LOW + 0.27, 0.05, fill="white", color="ink", width=1.1)
    lines(c, mid, LOW + 0.085, ["a copy of the", "letter, London"], step=0.17)
    c.arrow((X[1] + 0.40, Y - 0.37), (mid - 0.28, LOW + 0.29), color="ink", width=1.3)
    c.arrow((mid + 0.28, LOW + 0.29), (X[2] - 0.20, Y - 0.38), color="ink", width=1.3)
