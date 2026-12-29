"""F6, Chapter 10, fig:f6-10-all-penguins (04-all-points-of-the-penguins.md). The 342 penguins as points."""

from _f6_10 import birds, mark, say, w
from bhb.figlib import figure

W, H = w(1), 3.55
X0, X1, Y0, Y1 = 163.0, 239.0, 1980.0, 6980.0
SX, SY = (X1 - X0) / W, (Y1 - Y0) / H


@figure("f6-10-all-penguins", size=(W, H), aspect="auto",
        alt="A scatter plot of 342 penguins. To the right the flipper length from 170 to 235 mm, upwards the body mass from "
            "2,500 to 6,500 g. Blue circles for 151 Adelie and brown squares for 68 Chinstrap penguins form one cloud at "
            "the lower left, mostly between 180 and 210 mm and 3,000 to 4,800 g. Teal triangles for 123 Gentoo penguins "
            "form a second cloud at the upper right, from 203 to 231 mm and 3,950 to 6,300 g. In both clouds the points "
            "rise to the right.")
def all_penguins(c):
    c.view(X0, X1, Y0, Y1)
    c.axes(170, 235, 2500, 6500, xlabel="", ylabel="", xticks=[170, 180, 190, 200, 210, 220, 230], yticks=[], origin=(170, 2500), zero="", over=0.0)
    for t in (3000, 4000, 5000, 6000):
        c.segment((170 - 0.04 * SX, t), (170 + 0.04 * SX, t), color="ink", width=0.7)
        say(c, 170 - 0.06 * SX, t, f"{t:,}", pos="left", size="footnotesize")
    for kind, x, y in birds():
        mark(c, x, y, kind, 0.040, sx=SX, sy=SY)
    say(c, 202.5, 2080, "flipper length, mm")
    say(c, 163.6, 6800, "body mass, g", pos="right")
    for i, (kind, n) in enumerate((("Adelie", 151), ("Chinstrap", 68), ("Gentoo", 123))):
        y = 6240 - 260 * i
        mark(c, 173.6, y, kind, 0.060, sx=SX, sy=SY, width=0.9)
        say(c, 174.8, y, f"{kind}, {n}", pos="right")
