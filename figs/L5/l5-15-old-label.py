"""L5, Chapter 15, fig:l5-15-old-label (03-what-an-old-label-knows.md). An old museum label read line by line. The label and its data are invented."""

from _l5_15 import CODE, OLD, head, mark, say, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 2.75
INK = "membrane"
ROWS = [("No. 412", "leads to a notebook page"), (r"\textit{Eremophila alpestris}, male", "what"),
        ("stubble field, 3 miles W. of the mill", "where"), ("4 Feb. 1907", "when"), ("Coll. J. D.", "who")]


@figure("l5-15-old-label", size=(W, H), aspect="equal",
        alt="A drawn museum label with a string, in brown ink, and beside it six notes. 1, number 412: leads to a page of a notebook. 2, Eremophila alpestris, male: what. "
            "3, stubble field, 3 miles west of the mill: where. 4, 4 February 1907: when. 5, collected by J. D.: who. 6, a second, newer slip, checked 1996, M. K.: the name "
            "was looked at again.")
def old_label(c):
    c.view(0, W, 0, H)
    x0, x1, y0, y1 = 0.42, 3.36, 0.72, H - 0.04
    c.path([(0.02, H - 0.30), (0.10, 1.90), (0.30, 1.62), (0.50, (y0 + y1) / 2)], color="ink", width=1.2)
    c.path([(0.02, 1.10), (0.16, 1.38), (0.32, 1.55), (0.50, (y0 + y1) / 2)], color="ink", width=1.2)
    c.polygon([(x0 + 0.14, y0), (x1, y0), (x1, y1), (x0 + 0.14, y1), (x0, y1 - 0.18), (x0, y0 + 0.18)], fill=OLD, color="ink", width=1.2)
    c.circle((0.51, (y0 + y1) / 2), 0.05, fill="white", color="ink", width=1.0)
    for k, (words, note) in enumerate(ROWS):
        y = y1 - 0.22 - 0.375 * k
        say(c, x0 + 0.24, y, words, pos="right", color=INK)
        c.segment((x0 + 0.24, y - 0.13), (x1 - 0.12, y - 0.13), color=INK, width=0.5)
        c.segment((x1 + 0.05, y), (x1 + 0.17, y), color="ink", width=0.9)
        mark(c, x1 + 0.28, y, k + 1)
        say(c, x1 + 0.42, y, note, pos="right") if k else [say(c, x1 + 0.42, y + 0.09 - 0.18 * i, s, pos="right") for i, s in enumerate(("leads to a", "notebook page"))]
    s0, s1, t0, t1 = 0.95, 3.36, 0.06, 0.50
    c.polygon([(s0, t0), (s1, t0), (s1, t1), (s0, t1)], fill="white", color="ink", width=1.0)
    say(c, s0 + 0.12, (t0 + t1) / 2, "checked 1996, M. K.", pos="right")
    c.path([(0.51, (y0 + y1) / 2 - 0.05), (0.60, 0.62), (0.82, 0.36), (s0 + 0.02, 0.28)], color="ink", width=0.9)
    c.segment((s1 + 0.05, 0.28), (s1 + 0.17, 0.28), color="ink", width=0.9)
    mark(c, s1 + 0.28, 0.28, 6)
    say(c, s1 + 0.42, 0.37, "name looked", pos="right")
    say(c, s1 + 0.42, 0.19, "at again", pos="right")
