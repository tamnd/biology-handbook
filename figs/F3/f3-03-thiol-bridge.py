"""F3, Chapter 3, fig:thiol-bridge. Two thiol groups join into a disulfide bridge. On the left, cysteine with its
thiol group lit. On the right, a schematic of two thiols that have lost their hydrogens and joined sulfur to sulfur, a
bridge that pins two parts of a protein together.
"""

from _f3_03 import GROUPS, w  # noqa: F401
from bhb.figlib import bio, figure, mol, tint

NM = bio.shape.NM
OLIVE = GROUPS["thiol group"]


@figure("f3-03-thiol-bridge", size=(w(0.9), 2.1),
        alt="On the left, the line structure of cysteine with its thiol group, an S H, lit on an olive patch,"
            " labelled a free thiol. An arrow points right, marked two thiols join and lose two hydrogens. On the"
            " right, a schematic: two short carbon lines, each ending in a sulfur, and the two sulfurs joined by a"
            " line, with both sulfurs on an olive patch. It is labelled a disulfide bridge, S joined to S. A note"
            " says the bridge pins two parts of a protein together.")
def thiol_bridge(c):
    mol.structure(c, "cysteine", at=(0, 0), mark={"thiol group": OLIVE})
    c.text((0.2 * NM, -1.0 * NM), "cysteine", pos="below", color=OLIVE)
    c.text((0.2 * NM, -1.33 * NM), "a free thiol", pos="below", size="footnotesize", color="mutedtext")
    c.arrow((1.3 * NM, 0.1 * NM), (2.1 * NM, 0.1 * NM))
    c.text((1.7 * NM, 0.25 * NM), "two join", pos="above", size="footnotesize")
    # a hand-drawn disulfide bridge
    b = 0.5 * NM
    c1, s1, s2, c2 = (2.5 * NM, 0.45 * NM), (2.8 * NM, 0.1 * NM), (3.5 * NM, 0.1 * NM), (3.8 * NM, 0.45 * NM)
    c.segment(c1, s1)
    c.segment(s1, s2)
    c.segment(s2, c2)
    c.circle(((s1[0] + s2[0]) / 2, 0.1 * NM), 0.55 * b, fill=tint(OLIVE, 0.8), color=None)
    c.label(s1, r"\mathrm{S}")
    c.label(s2, r"\mathrm{S}")
    c.text((3.15 * NM, -1.0 * NM), "disulfide bridge", pos="below", color=OLIVE)
    c.text((3.15 * NM, -1.33 * NM), "pins a protein", pos="below", size="footnotesize", color="mutedtext")
