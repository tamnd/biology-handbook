"""A2, Chapter 8, fig:a2-08-thyroid-loop (section 4). The hypothalamus, the pituitary and the thyroid above one another, with a short and a long way back."""

from _a2_08 import GREY, PALE, closed, say, thyroid, w
from bhb.figlib import figure

W, H = w(1), 3.35
X = 2.05
YH, YP, YT, YC = 3.02, 2.12, 1.20, 0.22


@figure("a2-08-thyroid-loop", size=(W, H), aspect="equal",
        alt="Three organs one above the other: hypothalamus, pituitary, thyroid. An arrow with a plus sign and the letters TRH leads from the first to the second, "
            "and one with a plus sign and TSH from the second to the third. From the thyroid an arrow with T4 and T3 leads to a box with the words all cells of the "
            "body. On the right side two lines go back up from it, one to the pituitary and a longer one to the hypothalamus, each with a flat end and a minus sign.")
def loop(c):
    c.view(0, W, 0, H)
    c.polygon(closed([(X - 0.50, YH + 0.10), (X - 0.20, YH + 0.24), (X + 0.24, YH + 0.23), (X + 0.48, YH + 0.06), (X + 0.22, YH - 0.10), (X, YH - 0.22), (X - 0.24, YH - 0.10)]), fill=PALE, color="ink", width=1.0)
    c.polygon(closed([(X - 0.05, YP + 0.22), (X + 0.05, YP + 0.22), (X + 0.08, YP + 0.10), (X + 0.27, YP + 0.04), (X + 0.26, YP - 0.14), (X + 0.04, YP - 0.19), (X - 0.22, YP - 0.15), (X - 0.28, YP + 0.02), (X - 0.09, YP + 0.10)]), fill=GREY, color="ink", width=1.0)
    thyroid(c, X, YT, 0.82)
    c.rounded_rect(X - 0.95, YC - 0.17, X + 0.95, YC + 0.17, 0.07, fill="white", color="ink", width=1.0)
    say(c, X, YC, "all cells of the body")
    for y, words in ((YH, "hypothalamus"), (YP, "pituitary"), (YT, "thyroid")):
        say(c, X - 0.62, y, words, pos="left")
    for a, b, words in ((YH - 0.24, YP + 0.25, "TRH"), (YP - 0.21, YT + 0.38, "TSH"), (YT - 0.40, YC + 0.19, r"T\textsubscript{4}, T\textsubscript{3}")):
        c.arrow((X, a), (X, b), color="ink", width=2.0)
        y = (a + b) / 2 + 0.02
        if words[1] != "\\":
            say(c, X - 0.09, y, "$+$", pos="left")
            say(c, X + 0.07, y, words, pos="right")
        else:
            say(c, X - 0.09, y, words, pos="left")
    # the two ways back
    y = 0.62
    c.circle((X, y), 0.035, fill="accent", color=None, n=18)
    c.path([(X, y), (4.35, y), (4.35, YH), (X + 0.60, YH)], color="accent", width=1.7)
    c.path([(3.35, y), (3.35, YP), (X + 0.40, YP)], color="accent", width=1.7)
    c.circle((3.35, y), 0.035, fill="accent", color=None, n=18)
    for x, v in ((X + 0.60, YH), (X + 0.40, YP)):
        c.segment((x, v - 0.10), (x, v + 0.10), color="accent", width=2.4)
        say(c, x + 0.10, v + 0.12, "$-$", pos="right", color="accent")
    say(c, 3.42, 1.50, "short way", pos="right")
    say(c, 4.42, 1.50, "long way", pos="right")
