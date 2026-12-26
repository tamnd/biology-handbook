"""F4, Chapter 10, fig:truth-decision. The truth against your decision. The two shaded boxes are the two mistakes: a

false alarm when you call a dead treatment significant, and a missed effect when you call a live treatment not
significant.
"""

from _f4_10 import CODE, cell, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A two-by-two table. The two columns are the unseen truth: no real effect on the left, a real effect on the"
       " right. The two rows are your decision from the p value: call it significant in the top row, call it not"
       " significant in the bottom row. The top-left box, no real effect but called significant, is shaded and"
       " labelled type one error, a false alarm. The bottom-right box, a real effect but called not significant, is"
       " shaded and labelled type two error, a missed effect. The top-right box, a real effect called significant,"
       " reads correct, a hit. The bottom-left box, no effect called not significant, reads correct. A note under the"
       " table reads a tighter line cuts false alarms but misses more real effects.")

X1, X2, X3 = 2.4, 5.0, 7.6          # column edges of the two data columns
Y1, Y2, Y3 = 5.4, 3.3, 1.2          # row edges of the two data rows
SZ = "scriptsize"


@figure("f4-10-truth-decision", size=(w(0.9), 3.4), aspect="auto", alt=ALT)
def truth_decision(c):
    c.text((5.0, 6.2), "the truth (you cannot see it)", pos="center", size="footnotesize")
    c.text(((X1 + X2) / 2, Y1 + 0.2), "no real effect", pos="above", size=SZ, color="mutedtext")
    c.text(((X2 + X3) / 2, Y1 + 0.2), "a real effect", pos="above", size=SZ, color="mutedtext")
    c.text((X1 - 0.2, (Y1 + Y2) / 2), "call it", pos="left", size=SZ, color="mutedtext")
    c.text((X1 - 0.2, (Y1 + Y2) / 2 - 0.35), "significant", pos="left", size=SZ, color="mutedtext")
    c.text((X1 - 0.2, (Y2 + Y3) / 2), "call it not", pos="left", size=SZ, color="mutedtext")
    c.text((X1 - 0.2, (Y2 + Y3) / 2 - 0.35), "significant", pos="left", size=SZ, color="mutedtext")

    cell(c, X1, Y2, X2, Y1, [("type I error", SZ, "accent"), ("a false alarm", SZ, "mutedtext")], shade="accent")
    cell(c, X2, Y2, X3, Y1, [("correct", SZ, "ink"), ("a hit", SZ, "mutedtext")])
    cell(c, X1, Y3, X2, Y2, [("correct", SZ, "ink"), ("rightly quiet", SZ, "mutedtext")])
    cell(c, X2, Y3, X3, Y2, [("type II error", SZ, "accent"), ("a missed effect", SZ, "mutedtext")], shade="accent")

    c.text((5.0, 0.55), "a tighter line cuts false alarms but misses more real effects",
           pos="center", size=SZ, color="mutedtext")
