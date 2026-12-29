"""M1, Chapter 15, fig:m1-15-isoleucine-path. From threonine to isoleucine, and the end product on the first enzyme."""

from _m1_15 import ENZ, SUB, card, inch, lines
from bhb.figlib import BACK, FILL, MARK, figure, tint

Y = (1.62, 1.33, 1.04, 0.75)  # the four molecules between
LEFT = [(-0.36, 0.09), (-0.22, 0.21), (0.0, 0.20), (0.22, 0.21), (0.36, 0.10), (0.36, -0.10), (0.22, -0.20), (0.0, -0.20),
        (-0.20, -0.21), (-0.33, -0.12), (-0.27, -0.05), (-0.22, 0.0), (-0.27, 0.05)]


def tile(c, p):
    """A molecule of isoleucine."""
    c.circle(p, 0.062, fill=tint("series2", 0.25), color="ink", width=0.6, layer=MARK)


def row(c, pool, held, width, caption):
    inch(c)
    c.caption = caption
    lines(c, (0, 2.42), "threonine")
    c.spline([(0.07 + x, 1.98 + y) for x, y in LEFT], closed=True, color=ENZ, width=0.9, fill=tint(ENZ, 0.6), layer=FILL)
    c.arrow((0.1, 2.32), (0.1, 1.68), color=SUB, width=width, layer=MARK)
    for y in Y:
        c.circle((0.1, y), 0.045, fill=tint(SUB, 0.3), color="ink", width=0.6)
    for a, b in zip(Y, (*Y[1:], 0.54), strict=True):
        c.arrow((0.1, a - 0.06), (0.1, b + 0.05), color=SUB, width=width, layer=BACK)
    card(c, -0.62, 0.02, 0.82, 0.52)
    n = pool // 2
    for i in range(pool):
        tile(c, (0.1 + (i % n - (n - 1) / 2) * (0.22 if n > 1 else 0) + (0 if n > 1 else (i - 0.5) * 0.3), 
                 0.27 + (0.1 if i < n else -0.1) * (n > 1)))
    lines(c, (0.1, -0.05), "isoleucine", pos="below", gap=0)
    if held:
        tile(c, (-0.2, 1.98))


@figure("m1-15-isoleucine-path", size=(5.29, 3.2), panels=3, share=True, ratios=(1, 1, 1),
        alt="Three panels, each with a row from threonine at the top through four small dots to a pool of isoleucine at"
            " the bottom. The first enzyme is a plum shape at the first arrow. Panel a, little isoleucine: two"
            " molecules in the pool, a thick arrow through the enzyme. Panel b, much isoleucine: eight molecules in"
            " the pool, one of them on the enzyme, and a thin arrow. Panel c, too sensitive an enzyme: two molecules"
            " in the pool, one on the enzyme, and a thin arrow.")
def draw(a, b, c):
    row(a, 2, False, 2.0, "little isoleucine")
    row(b, 8, True, 0.6, "much isoleucine")
    row(c, 2, True, 0.6, "too sensitive")
    lines(a, (-0.33, 1.98), "first|enzyme", pos="left", gap=0)
