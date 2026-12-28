"""F4, Chapter 10, fig:summary. The chapter on one picture: the p value as the tail of the null distribution, the

line alpha you draw before you look, the two mistakes at that line, and the way a rare effect fills a journal with
false alarms.
"""

from _f4_10 import CODE, GAP, null_hist, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A single picture of the chapter. At the centre a mound-shaped null distribution with both tails shaded,"
       " labelled the p value is the tail share if the treatment does nothing. A vertical line cuts off each tail,"
       " labelled the line alpha you draw before you look. To one side a small two-by-two grid marks the two"
       " mistakes, a false alarm and a missed effect. Below, a short tree splits a box of tests into true hits and"
       " false alarms, labelled a rare effect means many significant results are false. A banner across the top"
       " reads what the p value is, and is not.")

W, H = w(0.9), 3.4
SZ = "footnotesize"


def mini_grid(c, x, y, s=0.29):
    """The grid of the truth against the decision, its lower left corner at (x, y), with the two mistakes shaded: top
    left the false alarm, bottom right the missed effect."""
    for i in (0, 1):
        for j in (0, 1):
            c.rounded_rect(x + i * s, y + j * s, x + (i + 1) * s, y + (j + 1) * s, 0.01, color="mutedtext", width=0.9,
                           fill=tint("accent", 0.7) if i != j else None)
    c.text((x + s, y + 2 * s + 0.16), "two mistakes", size=SZ)
    c.text((x - 0.08, y + 1.5 * s), "false alarm", pos="left", size=SZ, color="accent", gap=0)
    c.text((x + 2 * s + 0.08, y + 0.5 * s), "missed effect", pos="right", size=SZ, color="accent", gap=0)


def mini_tree(c, x, y):
    """A box of tests with its top at y that splits into hits and false alarms."""
    c.rounded_rect(x - 0.36, y - 0.24, x + 0.36, y, 0.03, color="mutedtext", width=0.9)
    c.text((x, y - 0.12), "tests", size=SZ)
    for dx, col, lab in ((-0.4, "ink", "hits"), (0.4, "accent", "false")):
        c.segment((x + dx * 0.4, y - 0.24), (x + dx, y - 0.5), color="muted", width=1.0)
        c.point((x + dx, y - 0.52), r=2.2, color=col)
        c.text((x + dx, y - 0.68), lab, size=SZ, color=col)
    c.text((x, y - 0.95), "a rare effect:", size=SZ)
    c.text((x, y - 1.12), "many are false", size=SZ, color="accent")


@figure("f4-10-summary", size=(W, H), alt=ALT)
def summary(c):
    c.view(0, W, 0, H)
    c.rounded_rect(0.05, H - 0.29, W - 0.05, H - 0.03, 0.05, color="muted", width=0.9, fill=tint("ink", 0.94))
    c.text((W / 2, H - 0.16), "what the p value is, and is not", size=SZ)

    yb = 1.88
    xof = null_hist(c, 0.45, yb, 0.125, 0.98)
    for v in (-GAP, GAP):
        c.segment((xof(v), yb), (xof(v), yb + 1.05), color="ink", width=1.3)
    c.text((xof(GAP) + 0.1, yb + 0.86), r"the line $\alpha$,", pos="right", size=SZ, gap=0)
    c.text((xof(GAP) + 0.1, yb + 0.69), "set before you look", pos="right", size=SZ, color="mutedtext", gap=0)
    c.text((W / 2, yb - 0.17), "the p value is the tail share if the treatment does nothing", size=SZ, color="accent")

    mini_grid(c, 1.0, 0.5)
    mini_tree(c, 3.72, 1.38)
