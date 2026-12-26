"""F4, Chapter 12, fig:contingency-table. The drug trial as a two by two table: rows the treatment arm, columns the
outcome, with the margin totals and the grand total at the edges.
"""

from _f4_12 import CODE, cell, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("A two by two contingency table for a drug trial. The rows are treated and untreated, the columns are lived"
       " and died. The inner cells read: treated and lived forty-five, treated and died five, untreated and lived"
       " thirty, untreated and died twenty. A margin column on the right gives the row totals, fifty for treated and"
       " fifty for untreated. A margin row below gives the column totals, seventy-five lived and twenty-five died."
       " The bottom right corner holds the grand total, one hundred. The treated row leans towards lived while the"
       " untreated row is more even, which the eye can see but cannot weigh.")

XS = [1.2, 2.7, 4.1, 5.5, 6.9]     # column boundaries
YS = [2.8, 3.6, 4.4, 5.2, 6.0]     # row boundaries, bottom to top

HEAD = tint("ink", 0.9)
MARG = tint("accent", 0.85)


def put(c, col, row, text, fill=None):
    cell(c, XS[col], YS[row], XS[col + 1], YS[row + 1], text, fill=fill)


@figure("f4-12-contingency-table", size=(w(0.9), 3.4), aspect="auto", alt=ALT)
def contingency_table(c):
    # header row (row index 3, the top)
    put(c, 0, 3, "", fill=HEAD)
    put(c, 1, 3, "lived", fill=HEAD)
    put(c, 2, 3, "died", fill=HEAD)
    put(c, 3, 3, "total", fill=HEAD)
    # treated row (row index 2)
    put(c, 0, 2, "treated", fill=HEAD)
    put(c, 1, 2, "45")
    put(c, 2, 2, "5")
    put(c, 3, 2, "50", fill=MARG)
    # untreated row (row index 1)
    put(c, 0, 1, "untreated", fill=HEAD)
    put(c, 1, 1, "30")
    put(c, 2, 1, "20")
    put(c, 3, 1, "50", fill=MARG)
    # margin row (row index 0, the bottom)
    put(c, 0, 0, "total", fill=HEAD)
    put(c, 1, 0, "75", fill=MARG)
    put(c, 2, 0, "25", fill=MARG)
    put(c, 3, 0, "100", fill=MARG)
    c.caption = "the drug trial as a two by two table"
