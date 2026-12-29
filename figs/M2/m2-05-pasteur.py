"""M2, Chapter 5, fig:m2-05-pasteur. The sugar that yeast uses for one gram of itself, in five vessels of Pasteur."""

from _m2_05 import CRUST, flask, inch, lines, tint
from bhb.figlib import figure

ROWS = [("flat basin,|much air", 1.04 / 0.127, "basin"), ("thin layer,|some air", 10 / 0.44, "thin"), ("flask with|a little air", 150 / 1.970, "flask"),
        ("flask|without air", 145.4 / 1.638, "flask"), ("without air,|three months", 45 / 0.255, "flask")]


@figure("m2-05-pasteur", size=(5.30, 3.00),
        alt="A bar chart with five bars, each with a small drawing of its vessel: grams of sugar used for one gram of dry"
            " yeast. Flat basin with much air, 8. Thin layer with some air, 23. Flask with a little air, 76. Flask"
            " without air, 89. Flask without air for three months, 176.")
def draw(c):
    inch(c)
    x0, k, step = 1.78, 3.05 / 180, 0.50
    for t in (0, 50, 100, 150):
        c.path([(x0 + k * t, -4 * step - 0.24), (x0 + k * t, -4 * step - 0.20)], color="ink", width=0.7)
        c.label((x0 + k * t, -4 * step - 0.26), f"{t}", pos="below", size="footnotesize", gap=1, tick=True)
    for i, (word, v, kind) in enumerate(ROWS):
        y = -i * step
        lines(c, (0.90, y), word, pos="left", align="right", gap=0)
        air = i < 3
        c.path([(x0, y - 0.13), (x0 + k * v, y - 0.13), (x0 + k * v, y + 0.13), (x0, y + 0.13)], closed=True, color="series1" if air else "series2",
               width=0.9, fill=tint("series1", 0.70) if air else tint("series2", 0.45))
        c.label((x0 + k * v, y), f"{v:.0f}", pos="right", gap=4)
        if kind == "flask":
            flask(c, (1.32, y - 0.20), w=0.30, level=0.70)
        else:
            d = 0.05 if kind == "basin" else 0.07
            c.path([(1.06, y - 0.06), (1.58, y - 0.06), (1.58, y - 0.06 + d), (1.06, y - 0.06 + d)], closed=True, fill=tint(CRUST, 0.55), color=None)
            c.path([(1.06, y + 0.08), (1.06, y - 0.06), (1.58, y - 0.06), (1.58, y + 0.08)], color="ink", width=1.0)
    c.path([(x0, 0.24), (x0, -4 * step - 0.24), (x0 + 3.05, -4 * step - 0.24)], color="ink", width=0.8)
    lines(c, (x0 + 1.5, -4 * step - 0.44), "grams of sugar for one gram of dry yeast", pos="below", gap=0)
