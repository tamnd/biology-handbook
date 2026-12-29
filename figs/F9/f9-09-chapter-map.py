"""F9, Chapter 9, the map: six sections in three columns, the claim, the law, the people."""

from _f9_09 import CODE, arrow, box, w  # noqa: F401
from bhb.figlib import figure

COLS = [
    ("the claim", ("1  A word and", "its friends"), ("2  A family chart", "with errors")),
    ("the law", ("3  The case of", "Carrie Buck"), ("4  The German", "law of 1933")),
    ("the people", ("5  Scientists who", "took part"), ("6  The voices", "against it")),
]


@figure("f9-09-chapter-map", size=(w(1), 2.6), aspect="equal",
        alt="Six boxes in three columns, joined by arrows from left to right. Column one, the claim: section 1, a word "
            "and its friends, and section 2, a family chart with errors. Column two, the law: section 3, the case of "
            "Carrie Buck, and section 4, the German law of 1933. Column three, the people: section 5, scientists who "
            "took part, and section 6, the voices against it.")
def chapter_map(c):
    for i, (head, a, b) in enumerate(COLS):
        x0 = i * 3.7
        c.region([(x0, 0), (x0 + 3.1, 0), (x0 + 3.1, 4.3), (x0, 4.3)], color="accent", k=0.9)
        c.text((x0 + 1.55, 3.95), "\\strut " + head, pos="center", size="footnotesize", color="accent", math=False)
        box(c, x0 + 0.15, 2.0, x0 + 2.95, 3.45, a)
        box(c, x0 + 0.15, 0.2, x0 + 2.95, 1.65, b)
        if i < 2:
            arrow(c, (x0 + 3.16, 1.83), (x0 + 3.64, 1.83), color="ink")
