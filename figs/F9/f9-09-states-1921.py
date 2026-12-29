"""F9, Chapter 9: sterilisations under state laws in the United States up to 1 January 1921, from the table of
Laughlin [@laughlin1922]. 3,233 people in all.
"""

from _f9_09 import CODE, w  # noqa: F401
from bhb.figlib import figure

ROWS = [("California", 2558), ("Nebraska", 155), ("Oregon", 127), ("Indiana", 120), ("Wisconsin", 76), ("Kansas", 54),
        ("Iowa", 49), ("New York", 42), ("Connecticut", 27), ("North Dakota", 23), ("five others", 2)]
assert sum(n for _, n in ROWS) == 3233


@figure("f9-09-states-1921", size=(w(1), 3.3), aspect="equal",
        alt="Horizontal bars for the number of people sterilised under state laws up to 1 January 1921. California "
            "2,558, Nebraska 155, Oregon 127, Indiana 120, Wisconsin 76, Kansas 54, Iowa 49, New York 42, "
            "Connecticut 27, North Dakota 23, five others together 2. The bar of California is almost four "
            "times as long as all the others together.")
def bars(c):
    unit = 7.0 / 2558
    for i, (name, n) in enumerate(ROWS):
        y = -i * 0.52
        c.text((-0.12, y), "\\strut " + name, pos="left", size="footnotesize", math=False)
        c.polygon([(0, y - 0.16), (n * unit, y - 0.16), (n * unit, y + 0.16), (0, y + 0.16)], color="ink", width=0.6,
                  fill="accent" if i == 0 else "muted")
        c.text((n * unit + 0.1, y), "\\strut " + f"{n:,}", pos="right", size="footnotesize", math=False)
    c.segment((0, 0.32), (0, -(len(ROWS) - 1) * 0.52 - 0.32), color="ink", width=0.9)
