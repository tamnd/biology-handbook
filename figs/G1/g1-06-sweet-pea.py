"""G1, Chapter 6, fig:sweet-pea. The dihybrid cross C c P p by C c P p drawn as a Punnett square. Only the nine cells

that carry a C and a P reach the purple end of the pathway; the other seven are blocked at one step or the other and
stay white, so the sixteen cells split nine purple to seven white.
"""

from _g1_06 import CODE, PURPLE, WHITE, combine, square, w  # noqa: F401
from bhb.figlib import figure

_GAMETES = ["CP", "Cp", "cP", "cp"]


@figure("g1-06-sweet-pea", size=(w(0.95), 3.35), aspect="equal",
        alt="A four by four Punnett square for C c P p crossed with C c P p. The top and the side are each labelled"
            " with the four sex cells C P, C p, c P and c p. The sixteen cells hold the genotypes that result. The nine"
            " cells with at least one C and one P are filled purple and marked purple; the other seven cells are left"
            " white and marked white. Below the square the counts read nine purple to seven white, and a note says the"
            " three groups of white genotypes are all blocked somewhere in the pathway.")
def sweet_pea(c):
    contents, fills = [], {}
    for i, side in enumerate(_GAMETES):
        row = []
        for j, top in enumerate(_GAMETES):
            g = combine(top, side)
            row.append(g)
            if "C" in g[:2] and "P" in g[2:]:
                fills[(i, j)] = PURPLE
            else:
                fills[(i, j)] = WHITE
        contents.append(row)
    labels = [" ".join(gm) for gm in _GAMETES]
    square(c, x0=1.1, ytop=3.1, cell=0.6, top=labels, side=labels, contents=contents, fills=fills)
    c.text((2.3, 0.55), "9 purple : 7 white", pos="center", size="footnotesize", color="mutedtext")
    c.text((2.3, 0.2), "the seven whites are blocked at one step or the other", pos="center",
           size="footnotesize", color="mutedtext")
