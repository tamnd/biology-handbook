"""M2, Chapter 8, fig:m2-08-oxygen-road. Rubisco with carbon dioxide and with oxygen, and the way back for the piece of two."""

from _m2_08 import carbon, coin, inch, lines, square, sugar
from bhb.figlib import BACK, figure, tint

ST, R = 0.16, 0.066


@figure(
    "m2-08-oxygen-road",
    size=(5.35, 3.3),
    alt=(
        "Rubisco stands in the middle on the left with ribulose bisphosphate, a chain of five discs. The upper way is taken with"
        " carbon dioxide, one full disc, and gives two chains of three. The lower way is taken with oxygen, and gives one chain of"
        " three and one chain of two, 2-phosphoglycolate. Two of the chains of two go through a repair that takes ATP and electrons."
        " One chain of three comes back and one carbon leaves as carbon dioxide."
    ))
def road(c):
    inch(c)
    c.rounded_rect(-0.12, -0.34, 1.2, 0.36, 0.2, fill=tint("protein", 0.86), color="protein", width=1.0, layer=BACK)
    sugar(c, 0.22, -0.08, 5, step=ST, r=R)
    c.text((0.54, 0.17), "rubisco", color="protein")
    lines(c, (0.54, -0.56), "ribulose|bisphosphate")
    # with carbon dioxide
    c.path([(1.24, 0.12), (1.62, 0.66), (2.4, 0.66)], arrow="->", width=2.2)
    carbon(c, (1.6, 1.12), True, R)
    c.label((1.7, 1.12), r"\mathrm{CO_{2}}", pos="right")
    c.path([(1.65, 1.02), (1.8, 0.75)], arrow="->", width=1.2, color="accent")
    sugar(c, 2.66, 0.66, 3, hot=(1,), step=ST, r=R)
    c.label((3.17, 0.66), "+", pos="center")
    sugar(c, 3.35, 0.66, 3, step=ST, r=R)
    lines(c, (3.84, 0.66), "two 3-phospho-|glycerates", pos="right", align="left")
    # with oxygen
    c.path([(1.24, -0.1), (1.62, -0.66), (2.4, -0.66)], arrow="->", width=1.6, dash="densely dashed")
    c.label((1.75, -0.22), r"\mathrm{O_{2}}", pos="right")
    c.path([(1.87, -0.33), (1.92, -0.56)], arrow="->", width=1.2)
    sugar(c, 2.66, -0.66, 3, step=ST, r=R)
    c.label((3.17, -0.66), "+", pos="center")
    sugar(c, 3.35, -0.66, 2, step=ST, r=R)
    c.text((3.68, -0.66), "2-phosphoglycolate", pos="right")
    # the repair
    y = -1.62
    c.path([(3.43, -0.8), (3.43, y + 0.36)], arrow="->", width=1.4)
    c.text((3.52, -1.0), "two of them", pos="right")
    c.rounded_rect(2.86, y - 0.3, 4.0, y + 0.33, 0.08, fill="white", width=1.0, layer=BACK)
    c.text((3.43, y + 0.17), "the repair")
    coin(c, (3.13, y - 0.1), 3, r=0.08, word=None)
    square(c, (3.72, y - 0.1), cut=False, r=0.07, word=None)
    c.path([(2.82, y), (2.3, y)], arrow="->", width=1.4)
    sugar(c, 1.82, y, 3, step=ST, r=R)
    lines(c, (1.98, y - 0.28), "3-phosphoglycerate")
    c.path([(4.04, y), (4.4, y)], arrow="->", width=1.4)
    carbon(c, (4.56, y), False, R)
    c.label((4.66, y), r"\mathrm{CO_{2}}", pos="right")
    lines(c, (4.7, y - 0.28), "lost")
