"""F3, Chapter 12, fig:alpha-carbon. The alpha carbon marked on three compounds, and the pKa ladder."""

from _f3_12 import CODE, double_bond, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three carbonyl compounds on the left, each with its carbonyl group and its alpha carbon marked. Acetaldehyde,"
       " with one alpha carbon carrying three alpha hydrogens. Acetone, with an alpha carbon on each side of the"
       " carbonyl. Pyruvate, with one alpha carbon, the methyl group, next to its ketone. On the right a vertical"
       " ladder of acid strength, strongest acid at the bottom, marked in pKa. An ordinary carbon-to-hydrogen bond"
       " sits high at about 50. Water sits at about 16. An alpha hydrogen sits at about 20, far below the ordinary"
       " carbon-to-hydrogen bond. A note reads the alpha hydrogen comes off about thirty powers of ten more readily"
       " than an ordinary one.")


def _carbonyl_down(c, cx, cy, length=0.42):
    double_bond(c, (cx, cy - 0.14), (cx, cy - length + 0.14), color="ink", width=0.8)
    c.label((cx, cy), r"\mathrm{C}", pos="center", size="footnotesize", color="ink")
    c.label((cx, cy - length - 0.04), r"\mathrm{O}", pos="center", size="footnotesize", color="ink")


@figure("f3-12-alpha-carbon", size=(w(0.95), 3.0), aspect="auto", alt=ALT)
def alpha_carbon_fig(c):
    # acetaldehyde
    c.text((1.1, 2.75), "acetaldehyde", pos="center", size="footnotesize", color="mutedtext")
    c.label((0.7, 2.3), r"\mathrm{CH_3}", pos="center", size="footnotesize", color="accent")
    c.label((0.7, 2.6), r"\alpha", pos="center", size="footnotesize", color="accent")
    c.segment((0.95, 2.3), (1.3, 2.3), color="ink", width=0.8)
    _carbonyl_down(c, 1.45, 2.3)
    c.label((1.78, 2.3), r"\mathrm{H}", pos="center", size="footnotesize", color="ink")
    c.segment((1.55, 2.3), (1.7, 2.3), color="ink", width=0.8)

    # acetone
    c.text((1.1, 1.55), "acetone", pos="center", size="footnotesize", color="mutedtext")
    c.label((0.55, 1.15), r"\mathrm{CH_3}", pos="center", size="footnotesize", color="accent")
    c.label((0.55, 1.42), r"\alpha", pos="center", size="footnotesize", color="accent")
    c.segment((0.82, 1.15), (1.15, 1.15), color="ink", width=0.8)
    _carbonyl_down(c, 1.3, 1.15)
    c.segment((1.42, 1.15), (1.72, 1.15), color="ink", width=0.8)
    c.label((1.95, 1.15), r"\mathrm{CH_3}", pos="center", size="footnotesize", color="accent")
    c.label((1.95, 1.42), r"\alpha", pos="center", size="footnotesize", color="accent")

    # pyruvate
    c.text((1.1, 0.5), "pyruvate", pos="center", size="footnotesize", color="mutedtext")
    c.label((0.55, 0.1), r"\mathrm{CH_3}", pos="center", size="footnotesize", color="accent")
    c.label((0.55, 0.37), r"\alpha", pos="center", size="footnotesize", color="accent")
    c.segment((0.82, 0.1), (1.15, 0.1), color="ink", width=0.8)
    _carbonyl_down(c, 1.3, 0.1)
    c.segment((1.42, 0.1), (1.72, 0.1), color="ink", width=0.8)
    c.label((2.05, 0.1), r"\mathrm{COO^-}", pos="center", size="footnotesize", color="ink")

    # the pKa ladder, right
    lx = 3.6
    c.path([(lx, 0.3), (lx, 2.75)], color="ink", width=1.0)
    c.arrow((lx, 0.55), (lx, 0.3), color="ink", width=0.9)
    c.text((lx - 0.1, 0.2), "stronger acid", pos="right", size="scriptsize", color="mutedtext")
    rungs = [(2.45, r"\mathrm{C{-}H}", "about 50"), (0.95, "an alpha H", "about 20"), (0.55, r"\mathrm{H_2O}", "about 16")]
    for yy, lab, num in rungs:
        c.segment((lx - 0.12, yy), (lx + 0.12, yy), color="ink", width=0.9)
        c.label((lx + 0.3, yy), lab, pos="left", size="footnotesize", color="ink")
        c.text((lx + 1.3, yy), num, pos="left", size="scriptsize", color="mutedtext")
    c.text((lx + 0.2, 2.72), "pKa", pos="left", size="scriptsize", color="mutedtext")

    # note
    c.text((4.8, 0.05), "the alpha H comes off about thirty powers of ten", pos="center", size="scriptsize",
           color="ink")
    c.text((4.8, -0.18), "more readily than an ordinary one", pos="center", size="scriptsize", color="mutedtext")
