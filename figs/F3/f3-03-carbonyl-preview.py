"""F3, Chapter 3, fig:carbonyl-preview. A look ahead to the carbonyl group. On the left, pyruvate with its carbonyl
group lit. On the right, a close view of the carbon-oxygen double bond: the oxygen pulls the shared electrons, so the
carbon is left a little positive and the oxygen a little negative. This pull is why the carbonyl group is the busy
corner of the later chapters.
"""

from _f3_03 import GROUPS, w  # noqa: F401
from bhb.figlib import bio, figure, mol

NM = bio.shape.NM
PURPLE = GROUPS["carbonyl group"]


@figure("f3-03-carbonyl-preview", size=(w(0.85), 2.1),
        alt="On the left, the line structure of pyruvate with its carbonyl group, a carbon double bonded to an"
            " oxygen, lit on a purple patch, labelled the hub of metabolism. On the right, a close view of the"
            " carbonyl bond: a carbon joined to an oxygen by a double line, with a small plus delta under the carbon"
            " and a small minus delta under the oxygen, and an arrow showing the oxygen pulling the shared electrons."
            " A note says the carbon is left a little positive, the oxygen a little negative.")
def carbonyl_preview(c):
    mol.structure(c, "pyruvate", at=(0, 0), mark={"carbonyl group": PURPLE})
    c.text((0.2 * NM, -0.95 * NM), "pyruvate", pos="below", color=PURPLE)
    c.text((0.2 * NM, -1.28 * NM), "a carbonyl of the body", pos="below", size="footnotesize", color="mutedtext")
    # a close view of the polarised carbon-oxygen double bond
    cc, oo = (2.3 * NM, 0.3 * NM), (3.1 * NM, 0.3 * NM)
    g = 0.04 * NM
    c.segment((cc[0] + 0.18 * NM, cc[1] + g), (oo[0] - 0.18 * NM, oo[1] + g))
    c.segment((cc[0] + 0.18 * NM, cc[1] - g), (oo[0] - 0.18 * NM, oo[1] - g))
    c.label(cc, r"\mathrm{C}")
    c.label(oo, r"\mathrm{O}")
    c.arrow((2.95 * NM, 0.55 * NM), (3.15 * NM, 0.4 * NM), color=PURPLE)
    c.label((cc[0], cc[1] - 0.35 * NM), r"\delta^+", color=PURPLE, size="footnotesize")
    c.label((oo[0], oo[1] - 0.35 * NM), r"\delta^-", color=PURPLE, size="footnotesize")
    c.text((2.7 * NM, -0.95 * NM), "the oxygen pulls", pos="below", color=PURPLE)
    c.text((2.7 * NM, -1.28 * NM), "carbon left positive", pos="below", size="footnotesize", color="mutedtext")
