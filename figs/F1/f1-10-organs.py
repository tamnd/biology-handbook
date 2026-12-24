"""F1, Chapter 10, fig:organs. Where a resting person's power goes, two ways: the share of the total in watts, and

the power for each kilogram of the organ. Values gathered by Elia [elia1992].
"""

from _f1_10 import CODE, w  # noqa: F401
from bhb.figlib import figure

X0, X1 = 42, 92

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


def _panel(c, rows, vmax, ytop, ystep, title, dark):
    def X(v):
        return X0 + (v / vmax) * (X1 - X0)

    ybase = ytop - ystep * len(rows) - 3
    c.segment((X0, ybase), (X1, ybase), color="ink", width=1.0)
    c.text(((X0 + X1) / 2, ytop + 5), title, pos="above", size="footnotesize")
    for i, (name, value, label) in enumerate(rows):
        y = ytop - i * ystep
        fill = "ink" if name == dark else "white"
        width = 1.5 if fill == "ink" else 1.1
        c.rounded_rect(X0, y - 2.6, max(X(value), X0 + 0.5), y + 2.6, 1.1, color="ink", width=width, fill=fill)
        c.text((X0 - 2, y), name, pos="left", size="footnotesize")
        c.text((X(value) + 1.2, y), label, pos="right", size="footnotesize", color="mutedtext")


@figure("f1-10-organs", size=(w(0.85), 3.0), aspect="auto",
        alt="Two horizontal bar panels for a resting adult. The top panel, share of the resting power in watts, has"
            " liver and brain at about seventeen watts, muscle about eighteen, heart and kidneys together about"
            " twelve, and the rest of the body about sixteen. The bottom panel, power for each kilogram of the organ,"
            " has heart and kidney tallest at about twenty-one watts a kilogram, brain about twelve, liver about ten,"
            " muscle under one and fat about one fifth. A small hot organ and a large cool one can take the same share"
            " of the total.")
def organs(c):
    _panel(c, SHARE, 20.0, 95, 9, "share of resting power (W)", dark="brain")
    _panel(c, PERKG, 22.0, 44, 7, "power for each kilogram (W/kg)", dark="heart")
