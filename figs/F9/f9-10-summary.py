"""F9, Chapter 10, fig:summary. The four stories of the chapter: who, what was missing, and what came after, with its
year [@dudley2024; @nra1974; @pcsbi2011; @hudson2013].
"""

from _f9_10 import CODE, box, w, words  # noqa: F401
from bhb.figlib import figure, tint

ROWS = [
    (("Anarcha, Lucy, Betsey", "1845 to 1849"), ("the right to refuse",), ("three figures in", "Montgomery, 2021")),
    (("600 men of Macon County", "1932 to 1972"), ("the truth, and a cure",), ("a law and a review", "board, 1974")),
    (("1,308 people in Guatemala", "1946 to 1948"), ("any question at all",), ("an apology, 2010",)),
    (("Henrietta Lacks", "1951"), ("a word to her", "or her family"), ("seats for the", "family, 2013")),
]
X = (0.08, 2.1, 3.75)
STEP = 0.52


@figure("f9-10-summary", size=(w(1), 3.0), aspect="equal",
        alt="A table of four rows and three columns. The columns are headed: who, what was missing, what came after. Row "
            "one, Anarcha, Lucy, Betsey, 1845 to 1849: the right to refuse; three figures in Montgomery, 2021. Row "
            "two, 600 men of Macon County, 1932 to 1972: the truth, and a cure; a law and a review board, 1974. Row "
            "three, 1,308 people in Guatemala, 1946 to 1948: any question at all; an apology, 2010. Row four, "
            "Henrietta Lacks, 1951: a word to her or her family; seats for the family, 2013. A line below reads: "
            "told, able to understand, free to refuse.")
def summary(c):
    base = 0.5
    top = base + 4 * STEP
    box(c, 0, top, 5.29, top + 0.32, fill=tint("ink", 0.9), width=1.0)
    for x, head in zip(X, ("who", "what was missing", "what came after")):
        words(c, x, top + 0.16, head)
    for k, row in enumerate(ROWS):
        y = top - STEP * (k + 0.5)
        box(c, 0, y - STEP / 2, 5.29, y + STEP / 2, color="muted", width=0.7)
        for j, lines in enumerate(row):
            words(c, X[j], y + 0.09 * (len(lines) - 1), lines, color="accent" if j == 1 else "ink", step=0.18)
    c.text((2.645, 0.17), "told, able to understand, free to refuse", pos="center", size="small")
