"""F9, Chapter 13, fig:f9-13-one-donor (04-whose-genome-was-read.md). What the consent form expected, and the share in the draft of 2001."""

from _f9_13 import FAINT, RED, head, rect, say, w
from bhb.figlib import figure

W, H = w(0.9), 2.1
L, R = 0.10, W - 0.10


@figure("f9-13-one-donor", size=(W, H), aspect="equal",
        alt="Two horizontal bars of the same length, each for one whole sequence. In the upper bar, headed what the form expected, a small part of 10 percent is "
        "shaded and marked at most one donor. In the lower bar, headed the draft of 2001, a part of 74 percent is shaded and marked donor RP11, and the rest of"
        " 26 percent is marked all others.")
def one_donor(c):
    c.view(0, W, 0, H)
    for y, share, title, words, rest in ((1.36, 0.10, "What the form expected, 1997", r"at most 10\%: one donor", "many other donors"), (0.36, 0.74, "The draft of 2001", r"about 74\%: donor RP11", "all others")):
        head(c, L, y + 0.56, title, pos="right")
        x = L + share * (R - L)
        rect(c, L, y, R, y + 0.36, fill=FAINT, color="ink", width=1.0)
        rect(c, L, y, x, y + 0.36, fill=RED, color="ink", width=1.0)
        if share < 0.5:
            say(c, (x + R) / 2, y + 0.18, rest)
            say(c, L, y - 0.14, words, pos="right", color="accent")
        else:
            say(c, (L + x) / 2, y + 0.18, words)
            say(c, (x + R) / 2, y + 0.18, rest)
    for k in range(5):
        x = L + k * (R - L) / 4
        c.segment((x, 0.29), (x, 0.36), color="ink", width=0.9)
        say(c, x, 0.17, "%d" % (25 * k) + (r"\%" if k in (0, 4) else ""), pos={0: "right", 4: "left"}.get(k, "center"))
