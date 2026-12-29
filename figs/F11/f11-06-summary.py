"""F11, Chapter 6, fig:summary. A body and its heirs side by side, in five rows."""

from _f11_06 import CODE, STONE, VALUE, box, mid, w, words  # noqa: F401
from bhb.figlib import figure

ROWS = [("which cells", ("cells of the blood", "or the liver"), ("egg, sperm, embryo",)),
        ("who gets it", ("one person",), ("children,", "and their children")),
        ("who can say yes", ("the patient",), ("nobody yet,", "the parents decide")),
        ("the question", ("who can pay", "and who gets it"), ("may one do it,", "and who decides")),
        ("the law", ("approved", "treatments exist"), ("no country in the survey", "of 2020 permitted it"))]
X = (0.02, 1.27, 3.17, 5.27)


@figure("f11-06-summary", size=(w(1), 2.95), aspect="equal",
        alt="A table with the columns a body and heirs. Which cells: cells of the blood or the liver; egg, "
            "sperm, embryo. Who gets it: one person; children, and their children. Who can say yes: the "
            "patient; nobody yet, the parents decide. The main question: who can pay and who gets it; may one "
            "do it, and who decides. The law: approved treatments exist; no country in the survey of 2020 "
            "permitted it.")
def summary(c):
    h, y = 0.49, 2.56
    box(c, X[1], y, X[2], y + 0.32, fill=STONE)
    box(c, X[2], y, X[3], y + 0.32, fill=VALUE)
    mid(c, (X[1] + X[2]) / 2, y + 0.16, "a body")
    mid(c, (X[2] + X[3]) / 2, y + 0.16, "heirs")
    for name, body, heirs in ROWS:
        for i in range(3):
            box(c, X[i], y - h, X[i + 1], y, width=0.8)
        words(c, X[0] + 0.02, y - h / 2, name)
        mid(c, (X[1] + X[2]) / 2, y - h / 2, body)
        mid(c, (X[2] + X[3]) / 2, y - h / 2, heirs)
        y -= h
