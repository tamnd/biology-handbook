"""M2, Chapter 8, fig:m2-08-five-to-three. Five sugars of three carbons become three of five; the full discs are the carbons
that came in with the last carbon dioxide."""

from _m2_08 import inch, lines, sugar
from bhb.figlib import figure

ST, R = 0.175, 0.066


@figure(
    "m2-08-five-to-three",
    size=(5.35, 3.55),
    alt=(
        "Four moves from left to right. The chains stand upright, carbon 1 on top. Move 1: three and three make six, fructose"
        " 6-phosphate, with full discs at carbons 3 and 4. Move 2: the top two carbons go to a triose, so a four and a five come out."
        " Move 3: the four and a triose make seven, sedoheptulose 7-phosphate, with full discs at carbons 3, 4 and 5. Move 4: the"
        " top two go to a triose, so two fives come out. Of the three fives at the end, two are full at carbon 3, and one is full"
        " at carbons 1, 2 and 3."
    ))
def moves(c):
    inch(c)

    def chain(x, y, n, hot):
        return sugar(c, x, y, n, hot=hot, step=ST, r=R, up=True)

    # five trioses come in along the top row and from the left
    y0 = 0.0
    chain(0.0, y0, 3, (3,))
    chain(0.0, y0 - 0.68, 3, (1,))
    c.label((0.0, y0 - 0.515), "+", pos="center")
    c.arrow((0.18, y0 - 0.48), (0.62, y0 - 0.48), width=1.5)
    c.text((0.4, y0 - 0.36), r"\textbf{1}")
    chain(0.85, y0 - 0.05, 6, (3, 4))
    c.text((0.85, y0 + 0.17), "6")
    c.label((1.07, y0 - 0.48), "+", pos="center")
    chain(1.28, y0 - 0.31, 3, (1,))
    c.arrow((1.46, y0 - 0.48), (1.92, y0 - 0.48), width=1.5)
    c.text((1.68, y0 - 0.36), r"\textbf{2}")
    # a four goes on, a five is ready
    chain(2.12, y0 - 0.22, 4, (1, 2))
    c.text((2.12, y0 + 0.0), "4")
    c.label((2.33, y0 - 0.48), "+", pos="center")
    chain(2.54, y0 - 0.31, 3, (3,))
    c.arrow((2.72, y0 - 0.48), (3.16, y0 - 0.48), width=1.5)
    c.text((2.94, y0 - 0.36), r"\textbf{3}")
    chain(3.38, y0 + 0.03, 7, (3, 4, 5))
    c.text((3.38, y0 + 0.25), "7")
    c.label((3.6, y0 - 0.48), "+", pos="center")
    chain(3.81, y0 - 0.31, 3, (1,))
    c.arrow((3.99, y0 - 0.48), (4.43, y0 - 0.48), width=1.5)
    c.text((4.21, y0 - 0.36), r"\textbf{4}")
    # the fives
    yb = -1.72
    for x, hot in ((2.12, (3,)), (4.05, (3,)), (4.72, (1, 2, 3))):
        chain(x, yb, 5, hot)
    c.path([(1.68, y0 - 0.58), (1.68, -1.5), (2.12, -1.5), (2.12, yb + 0.1)], arrow="->", width=1.3)
    c.path([(4.21, y0 - 0.58), (4.21, -1.38), (4.05, -1.38), (4.05, yb + 0.1)], arrow="->", width=1.3)
    c.path([(4.21, -1.38), (4.72, -1.38), (4.72, yb + 0.1)], arrow="->", width=1.3)
    lines(c, (2.12, yb - 0.98), "xylulose|5-phosphate")
    lines(c, (3.85, yb - 0.98), "xylulose|5-phosphate")
    lines(c, (4.84, yb - 0.98), "ribose|5-phosphate")
    lines(c, (0.72, yb - 0.33), "three sugars|of five carbons")
    c.label((3.05, yb - 0.35), "+", pos="center")
    c.label((4.4, yb - 0.35), "+", pos="center")
    lines(c, (0.0, y0 + 0.24), "3 + 3")
