"""G1, Chapter 8, fig:opening-plate. Bateson and Punnett's sweet peas: flower colour riding with pollen shape. The
parents enter at the left; the second generation shows four kinds, the parental pairs common and the new pairs rare.
"""

from _g1_08 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

PURPLE = "#7C3A8D"


def flower(c, x, y, purple=True, s=1.0):
    """A sweet-pea flower glyph: an upright banner petal over two wing petals."""
    fill = "#B99AC4" if purple else tint("accent", 0.2)
    edge = PURPLE if purple else "ink"
    c.spline([(x, y + 0.26 * s), (x + 0.2 * s, y + 0.22 * s), (x + 0.16 * s, y - 0.04 * s),
              (x, y - 0.02 * s), (x - 0.16 * s, y - 0.04 * s), (x - 0.2 * s, y + 0.22 * s)],
             color=edge, width=1.0, closed=True, fill=fill)
    c.spline([(x, y - 0.02 * s), (x + 0.18 * s, y - 0.1 * s), (x + 0.12 * s, y - 0.3 * s),
              (x - 0.12 * s, y - 0.3 * s), (x - 0.18 * s, y - 0.1 * s)],
             color=edge, width=1.0, closed=True, fill=fill)


def pollen(c, x, y, long=True, s=1.0):
    """A pollen grain: a stretched oval for long, a circle for round."""
    if long:
        c.rounded_rect(x - 0.05 * s, y - 0.16 * s, x + 0.05 * s, y + 0.16 * s, 0.05 * s,
                       color="ink", width=0.9, fill=tint("ink", 0.72))
    else:
        c.circle((x, y), 0.11 * s, color="ink", width=0.9, fill=tint("ink", 0.72))


def unit(c, x, y, purple, long, s=1.0):
    flower(c, x, y, purple=purple, s=s)
    pollen(c, x, y - 0.6 * s, long=long, s=s)


@figure("g1-08-opening-plate", size=(w(1), 3.3), aspect="equal",
        alt="A plate of sweet pea flowers with their pollen grains. On the left, under the heading parents, a purple"
            " flower sits above a long pollen grain drawn as a stretched oval, and a red flower sits above a round"
            " pollen grain drawn as a circle. An arrow leads to the right, under the heading second generation. There"
            " four kinds appear, drawn as stacks of different height. A tall stack of purple flowers each over a long"
            " grain, and a tall stack of red flowers each over a round grain, are labelled many. A short stack of"
            " purple flowers over round grains, and a short stack of red flowers over long grains, are labelled few."
            " A line of small text reads: purple keeps to long, red keeps to round.")
def opening_plate(c):
    c.text((2.1, 6.4), "parents", pos="center", size="footnotesize", color="mutedtext")
    unit(c, 1.4, 5.5, purple=True, long=True)
    unit(c, 2.9, 5.5, purple=False, long=False)

    c.arrow((3.9, 5.0), (5.0, 5.0), color="ink", width=1.1)
    c.text((7.6, 6.4), "second generation", pos="center", size="footnotesize", color="mutedtext")

    # the two common, parental kinds: tall stacks
    for k in range(4):
        unit(c, 5.9, 5.9 - 0.95 * k, purple=True, long=True, s=0.82)
        unit(c, 7.1, 5.9 - 0.95 * k, purple=False, long=False, s=0.82)
    c.text((6.5, 2.0), "many", pos="center", size="footnotesize")

    # the two rare, new kinds: short stacks
    unit(c, 8.6, 5.9, purple=True, long=False, s=0.82)
    unit(c, 9.8, 5.9, purple=False, long=True, s=0.82)
    c.text((9.2, 4.75), "few", pos="center", size="footnotesize")

    c.text((5.6, 1.45), "purple keeps to long, red keeps to round", pos="center",
           size="footnotesize", color="mutedtext")
