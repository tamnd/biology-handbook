"""F1, Chapter 10, fig:organs. Where a resting person's power goes, two ways: the share of the total in watts, and

the power for each kilogram of the organ. Values gathered by Elia [elia1992].
"""

from _f1_10 import CODE, w  # noqa: F401
from bhb.figlib import figure

X0, X1 = 1.25, 3.95             # inches
SHARE = [            # organ, watts of the resting total
    ("liver", 17.0, "17 W"),
    ("brain", 17.0, "17 W"),
    ("muscle", 18.0, "18 W"),
    ("heart + kidneys", 12.0, "12 W"),
    ("rest of body", 16.0, "16 W"),
]
PERKG = [            # organ, watts for each kilogram of the organ
    ("heart", 21.0, "21"),
    ("kidney", 21.0, "21"),
    ("brain", 12.0, "12"),
    ("liver", 10.0, "10"),
    ("muscle", 0.6, "0.6"),
    ("fat", 0.2, "0.2"),
]


STEP = 0.19


def _panel(c, rows, vmax, top, title, dark):
    """One bar chart whose title is at the height top; the unit of the canvas is one inch."""
    c.text(((X0 + X1) / 2, top), "\\strut " + title, pos="center", size="footnotesize")
    for i, (name, value, label) in enumerate(rows):
        y = top - 0.24 - i * STEP
        x = X0 + (value / vmax) * (X1 - X0)
        c.polygon([(X0, y - 0.06), (x, y - 0.06), (x, y + 0.06), (X0, y + 0.06)], color="ink", width=0.9,
                  fill="ink" if name == dark else "white")
        c.text((X0 - 0.08, y), "\\strut " + name, pos="left", size="footnotesize", gap=0)
        c.text((x + 0.07, y), "\\strut " + label, pos="right", size="footnotesize", color="mutedtext", gap=0)
    c.segment((X0, top - 0.13), (X0, top - 0.24 - (len(rows) - 0.4) * STEP), color="ink", width=1.0)


@figure("f1-10-organs", size=(w(0.85), 3.0), aspect="equal",
        alt="Two bar charts, one above the other, for a resting adult. The upper chart, share of resting power"
            " in watts, has bars for liver and brain at about seventeen watts each, resting muscle at about"
            " eighteen, heart and kidneys together about twelve, and the rest of the body about sixteen. The"
            " lower chart, power for each kilogram of the organ, has heart and kidney longest at about twenty"
            " watts a kilogram, brain and liver at about ten, resting muscle under one, and fat about one fifth."
            " The two charts disagree on which organ matters, because a small hot organ takes a large share"
            " while a large cool one takes little for its size.")
def organs(c):
    _panel(c, SHARE, 22.0, 2.88, "share of resting power (W)", dark="brain")
    _panel(c, PERKG, 22.0, 1.47, "power for each kilogram (W/kg)", dark="heart")
