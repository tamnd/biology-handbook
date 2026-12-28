"""L5, Chapter 2, fig:l5-02-summary (summary.md). The four parts of a page, and the question of a later reader that each part
answers."""

from _l5_02 import CODE, PAPER, RED, lines, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.95


@figure("l5-02-summary", size=(W, H), aspect="equal",
        alt="A page with four parts on the left, and a question for each part on the right. Head, when, where, sky, who, how, for: may I"
            " compare this day with another? Seen: what did the eye have? Guess, with sure, likely or unsure: may I doubt the name? Foot,"
            " a number, a zero or a slash: was there none, or did nobody look? Below the page an arrow leads to the words table, and two"
            " copies.")
def summary(c):
    c.view(0, W, 0, H)
    x0, x1, xs = 0.05, 2.6, 1.4
    c.polygon([(x0, 0.5), (x1, 0.5), (x1, H - 0.05), (x0, H - 0.05)], fill=PAPER, color="ink", width=0.9)
    c.segment((x0, 2.12), (x1, 2.12), color="muted", width=0.8)
    c.segment((x0, 1.1), (x1, 1.1), color="muted", width=0.8)
    c.segment((xs, 1.1), (xs, 2.12), color=RED, width=1.3)
    lines(c, x0 + 0.1, 2.7, ["\\textbf{HEAD}", "when, where, sky,", "who, how, for"], pos="right")
    lines(c, x0 + 0.1, 1.95, ["\\textbf{SEEN}", "time, count,", "marks"], pos="right")
    lines(c, xs + 0.1, 1.95, ["\\textbf{GUESS}", "a name; sure,", "likely, unsure"], pos="right")
    lines(c, x0 + 0.1, 0.92, ["\\textbf{FOOT}", "a number, 0 or /"], pos="right")
    ask = [(2.52, ["May I compare this day", "with another?"]), (1.9, ["What did the eye have?"]), (1.42, ["May I doubt the name?"]),
           (0.88, ["Was there none, or", "did nobody look?"])]
    for y, words in ask:
        c.segment((x1 + 0.06, y - 0.08 * (len(words) - 1)), (x1 + 0.3, y - 0.08 * (len(words) - 1)), color="accent", width=1.0)
        lines(c, x1 + 0.38, y, words, pos="right", color="accent")
    c.path([(1.3, 0.47), (1.3, 0.24)], color="accent", width=1.3, arrow="->")
    c.text((1.3, 0.12), "\\strut table, and two copies", color="ink")
