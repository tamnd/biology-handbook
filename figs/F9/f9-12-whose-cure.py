"""F9, Chapter 12, fig:f9-12-whose-cure (06-whose-cure-is-it.md). The judgement of the authors on four stories."""

from _f9_12 import FAINT, head, rect, say, verdict, w
from bhb.figlib import figure

W, H = w(1), 2.35
COLS = (2.38, 3.52, 4.62)
ROWS = [("smallpox, Boston", ("half", "empty", "empty")), ("bark, Andes", ("empty", "open", "empty")), (r"\textit{qinghao}, China", ("half", "open", "half")),
        ("malaria, Vietnam", ("empty", "open", "full"))]


@figure("f9-12-whose-cure", size=(W, H), aspect="equal",
        alt="A table with four rows and three columns. Rows: smallpox, Boston; bark, Andes; qinghao, China; malaria, Vietnam. Columns: first knowers named, asked, had a share. "
        "A full circle means yes, a half circle means in part, an empty circle means no, and a question mark means that our sources do not say. Boston: half, empty, empty. "
        "Andes: empty, question mark, empty. China: half, question mark, half. Vietnam: empty, question mark, full.")
def whose_cure(c):
    c.view(0, W, 0, H)
    top, step = 1.86, 0.36
    say(c, 0.10, H - 0.16, "The first knowers", pos="right")
    for x, t in zip(COLS, ("were named", "were asked", "had a share")):
        head(c, x, H - 0.16, t)
    c.segment((0.06, top + 0.18), (W - 0.06, top + 0.18), color="ink", width=1.1)
    for k, (name, marks) in enumerate(ROWS):
        y = top - step * k
        if k % 2:
            rect(c, 0.06, y - step / 2, W - 0.06, y + step / 2, fill=FAINT, color=None)
        say(c, 0.10, y, name, pos="right")
        for x, m in zip(COLS, marks):
            verdict(c, x, y, m)
    c.segment((0.06, top - 3.5 * step), (W - 0.06, top - 3.5 * step), color="ink", width=1.1)
    for x, m, t in ((0.18, "full", "yes"), (1.00, "half", "in part"), (2.06, "empty", "no"), (2.90, "open", "our sources do not say")):
        verdict(c, x, 0.24, m, r=0.08)
        say(c, x + 0.14, 0.24, t, pos="right")
