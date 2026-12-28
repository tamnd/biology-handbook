"""L5, Chapter 16, fig:l5-16-one-minute (06-ask-first.md). Four questions in one minute, with three ends: leave, stay, go
closer."""

from _l5_16 import PALE, lines, tint, w
from bhb.figlib import figure

W, H = w(1), 3.5


def box(c, x0, x1, y, words, high=0.5, fill="white", color="ink"):
    c.rounded_rect(x0, y - high / 2, x1, y + high / 2, 0.06, color=color, width=0.9, fill=fill)
    lines(c, (x0 + x1) / 2, y + 0.165 * (len(words) - 1) / 2, words)


@figure("l5-16-one-minute", size=(W, H), aspect="equal",
        alt="A path of four questions from the top to the bottom, with the ends on the right. 1, does it show alarm? Yes leads to"
            " leave. 2, is it bound to this spot, with a nest, young or a roost? Yes leads to leave. 3, may you be here, and does the owner"
            " agree? No leads to leave. 4, would a step closer answer your question, and will it leave no mark? No leads to"
            " stay. Yes leads down to go closer, five steps, and a dashed line leads back up to question 1.")
def path(c):
    c.view(0, W, 0, H)
    x0, x1 = 0.55, 3.3
    ys = [3.2, 2.45, 1.7, 0.95]
    q = [["1~~Does it show alarm?"], ["2~~Is it bound to this spot:", "a nest, young, a roost?"], ["3~~May you be here, and", "does the owner agree?"],
         ["4~~Would a step closer answer", "your question and leave no mark?"]]
    for y, words in zip(ys, q):
        box(c, x0, x1, y, words)
    ends = [("yes", 0), ("yes", 1), ("no", 2), ("no", 3)]
    c.rounded_rect(4.1, 1.45, 5.18, 3.45, 0.06, color="accent", width=1.0, fill=tint("accent", 0.86))
    lines(c, 4.64, 2.62, [r"\textbf{leave}", "the way", "you came"])
    box(c, 4.1, 5.18, ys[3], [r"\textbf{stay}", "and look on"], fill=PALE)
    for word, k in ends:
        c.path([(x1, ys[k]), (4.1, ys[k])], color="accent" if k < 3 else "ink", width=1.1, arrow="->")
        c.text((3.68, ys[k] + 0.12), r"\strut " + word)
    mid = (x0 + x1) / 2
    for k, word in enumerate(("no", "no", "yes", "yes")):
        a = ys[k] - 0.25
        b = ys[k + 1] + 0.25 if k < 3 else 0.42
        c.path([(mid, a), (mid, b)], color="ink", width=1.1, arrow="->")
        c.text((mid + 0.1, (a + b) / 2 + 0.01), r"\strut " + word, pos="right")
    box(c, x0, x1, 0.21, [r"\textbf{go closer}, five steps, and ask again"], high=0.38, fill=PALE)
    c.path([(x0, 0.21), (0.2, 0.21), (0.2, ys[0]), (x0, ys[0])], color="mutedtext", width=1.0, dash="dashed", arrow="->")
