"""F6, Chapter 15, fig:f6-15-three-languages (06-one-analysis-three-languages.md). Equal steps on equal lines.

The program text is cut from examples/F6/c15three: main.go, slope.py and slope.R.
"""

import os

from _f6_15 import PALE, STONE, WOOD, code, fit, birds, head, rect, say, sheet, w
from bhb.figlib import figure, tint

W, H = w(1), 3.50
HERE = os.path.join(os.path.dirname(__file__), "..", "..", "examples", "F6", "c15three")
STEPS = [("csv.NewReader(file)", "pd.read_csv(...)", "read_csv(...)"),
         ('row[f] == "NA"', "birds.dropna(...)", "!is.na(flipper)"),
         ("fitLine(flipper, mass)", "np.polyfit(...)", r"lm(mass \textasciitilde\ flipper, ...)")]
for step in STEPS:
    for name, words in zip(("main.go", "slope.py", "slope.R"), step, strict=True):
        with open(os.path.join(HERE, name), encoding="utf8") as file:
            assert words.replace(r"\textasciitilde\ ", "~ ").split("...")[0].rstrip(")") in file.read(), words
assert round(fit([b[1:] for b in birds()])[0], 2) == 49.69
COL = (1.60, 3.04, 4.47)
ROW = (2.62, 1.86, 1.10, 0.36)


@figure("f6-15-three-languages", size=(W, H), aspect="equal",
        alt="A table with four rows and three columns with the heads Go, Python and R. At the left a small picture stands for "
            "each step. Row one, a sheet with rows: the table is read, with csv.NewReader, pd.read_csv or read_csv. Row two, "
            "a table with one crossed row: the holes are left out. Row three, a line through points: the line is fitted, with "
            "fitLine, np.polyfit or lm. Row four: the answer is 49.69 in each column.")
def three_languages(c):
    c.view(0, W, 0, H)
    for x, name in zip(COL, ("Go", "Python", "R"), strict=True):
        head(c, x, 3.34, name)
    for i, y in enumerate(ROW):
        if i % 2 == 0:
            rect(c, 0.02, y - 0.36, W - 0.02, y + 0.36, fill=PALE, color=None)
    for y, step in zip(ROW, STEPS, strict=False):
        for x, words in zip(COL, step, strict=True):
            code(c, x, y, words.replace("_", r"\_"))
    for x in COL:
        c.rounded_rect(x - 0.36, ROW[3] - 0.15, x + 0.36, ROW[3] + 0.15, 0.05, fill=WOOD, color="ink", width=0.9)
        code(c, x, ROW[3], "49.69")
    u = 0.42
    # read
    sheet(c, u - 0.17, ROW[0] - 0.12, 0.34, 0.42, lines=3, fold=0.08)
    say(c, u, ROW[0] - 0.24, "read")
    # leave out the holes
    for j in range(3):
        v = ROW[1] + 0.18 - 0.13 * j
        rect(c, u - 0.22, v, u + 0.22, v + 0.13, fill="white" if j != 1 else STONE, width=0.8)
    c.segment((u - 0.28, ROW[1] + 0.115), (u + 0.28, ROW[1] + 0.115), color="accent", width=1.8)
    say(c, u, ROW[1] - 0.24, "no holes")
    # fit
    a, b = u - 0.24, ROW[2] - 0.10
    c.segment((a, b), (a + 0.50, b), color="ink", width=0.9)
    c.segment((a, b), (a, b + 0.42), color="ink", width=0.9)
    for p, q in ((0.08, 0.06), (0.14, 0.17), (0.24, 0.15), (0.30, 0.29), (0.42, 0.30)):
        c.circle((a + p, b + q), 0.024, n=14, fill=tint("ink", 0.35), color=None)
    c.segment((a + 0.03, b + 0.04), (a + 0.47, b + 0.38), color="accent", width=1.6)
    say(c, u, ROW[2] - 0.24, "fit")
    say(c, u, ROW[3] + 0.10, "g for")
    say(c, u, ROW[3] - 0.08, "1 mm")
