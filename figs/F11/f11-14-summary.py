"""F11, Chapter 14, fig:summary. The three questions of policy with their four parts."""

from _f11_14 import CODE, box, mid, w  # noqa: F401
from bhb.figlib import figure, tint

HEADS = ["", "what it is", "why people worry", "who decides", "what is open"]
XS = [0.02, 0.86, 1.98, 3.1, 4.14, 5.27]
ROWS = [
    (["mirror", "life"], ["cells that do", "not exist, all", "of the other", "hand"], ["defences might", "not notice", "them"],
     ["scientists,", "funders,", "advisers"], ["how wide the", "fence should", "be"]),
    (["orders", "of DNA"], ["a look at who", "orders, and", "what"], ["one order", "could be", "meant for harm"],
     ["firms first,", "then states"], ["what is fair", "to a small", "laboratory"]),
    (["AI for", "biology"], ["programs that", "answer", "everyone"], ["nobody sees", "who is asking"],
     ["makers first,", "then states"], ["who tests,", "and who", "publishes"]),
]
H = [0.8, 0.66, 0.66]


@figure("f11-14-summary", size=(w(1), 3.1), aspect="equal",
        alt="A table of three rows and four columns. The columns are headed: what it is, why people worry, who decides, "
            "what is open. Row one, mirror life: cells that do not exist, all of the other hand; defences might not "
            "notice them; scientists, funders, advisers; how wide the fence should be. Row two, orders of DNA: a look at "
            "who orders, and what; one order could be meant for harm; firms first, then states; what is fair to a small "
            "laboratory. Row three, AI for biology: programs that answer everyone; nobody sees who is asking; makers "
            "first, then states; who tests, and who publishes. A line below reads: Can it be called back? Who would "
            "notice? Who may change the rule?")
def summary(c):
    y = 3.05
    box(c, XS[1], y - 0.28, XS[5], y, fill=tint("ink", 0.85), width=0.9)
    for k in range(1, 5):
        mid(c, (XS[k] + XS[k + 1]) / 2, y - 0.14, HEADS[k])
    y -= 0.28
    for row, h in zip(ROWS, H):
        box(c, XS[0], y - h, XS[1], y, fill=tint("ink", 0.85), width=0.9)
        for k in range(5):
            if k:
                box(c, XS[k], y - h, XS[k + 1], y, width=0.7, fill="white")
            mid(c, (XS[k] + XS[k + 1]) / 2, y - h / 2, row[k])
        y -= h
    box(c, 0.02, 0.05, 5.27, 0.42, fill=tint("series5", 0.86), width=1.0)
    mid(c, 2.645, 0.235, "Can it be called back?  Who would notice?  Who may change the rule?")
