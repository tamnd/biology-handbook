"""L5, Chapter 2, fig:l5-02-bad-page (05-a-page-for-rain-and-hurry.md). The same morning as l5-02-good-page, noted badly,
with the questions that the page cannot answer. Made up. Our own drawing."""

from _l5_02 import CODE, LINE, PAPER, lines, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.2
X0, X1 = 0.05, 2.95


@figure("l5-02-bad-page", size=(W, H), aspect="equal",
        alt="A drawn notebook page of the same morning. It reads: Saturday. Nice weather, at the usual corner with M. Lots of"
            " sparrows and some pigeons as always! Then a cuckoo flew past. Must go now. On the right stand five questions, each"
            " tied to a line of the page: which year; which corner, and who is M.; how many, in what time; what did you see of it; no cat, or not"
            " looked.")
def bad_page(c):
    c.view(0, W, 0, H)
    c.polygon([(X0, 0.07), (X1, 0.07), (X1, H - 0.05), (X0, H - 0.05)], fill=PAPER, color="ink", width=0.9)
    rows = [(1.95, ["Saturday. Nice weather,"], ["which year?"]), (1.6, ["at the usual corner with M."], ["which corner? who is M.?"]),
            (1.25, ["Lots of sparrows and some", "pigeons as always!"], ["how many, in what time?"]),
            (0.73, ["Then a cuckoo flew past."], ["what did you see of it?"]), (0.35, ["Must go now."], ["no cat, or not looked?"])]
    for y, page, ask in rows:
        lines(c, X0 + 0.12, y, page, pos="right")
        c.segment((X1 - 0.12, y), (X1 + 0.3, y), color="accent", width=0.9)
        c.circle((X1 - 0.12, y), 0.025, color=None, fill="accent", n=12)
        c.text((X1 + 0.36, y), "\\strut " + ask[0], pos="right", color="accent")
