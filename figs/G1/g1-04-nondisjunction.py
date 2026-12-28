"""G1, Chapter 4, fig:nondisjunction. Bridges' exceptional flies. The white-eyed mother usually makes eggs with one X,
but now and then the two X chromosomes fail to separate (nondisjunction), giving an egg with two X and an egg with
none. Fertilised by the red-eyed father's X or Y sperm, the exceptional eggs give the white females and red males,
each with the chromosome count that nondisjunction predicts.
"""

from _g1_04 import CODE, allele_dot, chromo, fly, female, male, w  # noqa: F401
from bhb.figlib import figure


def egg(c, x, y, xs):
    """An egg at (x, y). xs lists the alleles on its X chromosomes ('white' or 'red'); an empty list means no X."""
    c.circle((x, y), 0.52, color="muted", width=0.9)
    if not xs:
        c.text((x, y), "no X", pos="center", size="footnotesize", color="mutedtext")
        return
    dxs = [-0.16, 0.16] if len(xs) == 2 else [0.0]
    for dx, kind in zip(dxs, xs):
        chromo(c, x + dx, y, length=0.5, half_width=0.055, colour="ink")
        allele_dot(c, x + dx, y + 0.15, colour="accent" if kind == "red" else "white", filled=(kind == "red"))


def sperm(c, x, y, kind):
    c.circle((x, y), 0.52, color="muted", width=0.9)
    if kind == "Y":
        chromo(c, x, y, length=0.3, half_width=0.055, colour="ink")
        c.text((x + 0.09, y), "Y", pos="right", size="footnotesize")
    else:
        chromo(c, x, y, length=0.5, half_width=0.055, colour="ink")
        allele_dot(c, x, y + 0.15, colour="accent", filled=True)


def cross(c, x0, y, egg_xs, sperm_kind, eye, sex, note):
    """One fertilisation, laid left to right, with a two-word note under the offspring fly."""
    egg(c, x0, y, egg_xs)
    c.text((x0 + 0.75, y), "+", pos="center", size="footnotesize", color="mutedtext")
    sperm(c, x0 + 1.5, y, sperm_kind)
    c.arrow((x0 + 2.12, y), (x0 + 2.75, y), color="muted", width=0.9)
    fly(c, x0 + 3.35, y + 0.04, eye=eye, s=0.6)
    (female if sex == "female" else male)(c, x0 + 3.95, y + 0.05, s=0.55)
    c.text((x0 + 3.35, y - 0.75), note[0], pos="below", size="footnotesize", color="mutedtext")
    c.text((x0 + 3.35, y - 1.12), note[1], pos="below", size="footnotesize", color="mutedtext")


@figure("g1-04-nondisjunction", size=(w(1), 3.5), aspect="equal",
        alt="Four fertilisations in two columns. The left column, headed normal eggs, one X each, has two rows."
            " Top: an egg with one X carrying the white allele, plus an X sperm carrying the red allele, gives a"
            " red-eyed female, noted two X, red female. Below: the same egg plus a Y sperm gives a white-eyed male,"
            " noted X and Y, white male. The right column, headed exceptional eggs from nondisjunction, has two"
            " rows. Top: an egg with two X, both white, plus a Y sperm gives a white-eyed female, noted two X and Y,"
            " white female. Below: an egg with no X plus an X sperm carrying red gives a red-eyed male, noted one X,"
            " red male. Each egg and sperm is a circle holding chromosomes drawn as rods; a filled dot marks the red"
            " allele and an open dot the white allele, and a female or male glyph sits beside each fly. A line below"
            " reads: the exceptional flies had exactly these chromosome counts.")
def nondisjunction(c):
    left, right = 0.7, 6.75
    c.text((left + 2.0, 6.7), "normal eggs: one X each", pos="center", size="footnotesize")
    cross(c, left, 5.2, ["white"], "X", "red", "female", ("two X,", "red female"))
    cross(c, left, 2.7, ["white"], "Y", "white", "male", ("X and Y,", "white male"))
    c.text((right + 2.0, 6.7), "exceptional eggs: nondisjunction", pos="center", size="footnotesize")
    cross(c, right, 5.2, ["white", "white"], "Y", "white", "female", ("two X and Y,", "white female"))
    cross(c, right, 2.7, [], "X", "red", "male", ("one X,", "red male"))
    c.segment((5.75, 1.3), (5.75, 7.0), color="light", width=0.8)
    c.text((6.0, 0.9), "the exceptional flies had exactly these chromosome counts",
           pos="center", size="footnotesize", color="mutedtext")
