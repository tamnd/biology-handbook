"""F3, Chapter 3, fig:f3-03-thiol-bridge. Cysteine with its thiol, and two sulfurs joined in a disulfide bridge."""

from _f3_03 import SH
from _f3_kit import CODE, Mol, go, inch, lines, patch  # noqa: F401
from bhb.figlib import figure


@figure("f3-03-thiol-bridge",
    size=(4.75, 1.8),
    alt="On the left, the line structure of cysteine with its thiol group, an S H, lit on an olive patch,"
    " labelled a free thiol. An arrow points right, marked two thiols join and lose two hydrogens. On the"
    " right, a schematic: two short carbon lines, each ending in a sulfur, and the two sulfurs joined by a"
    " line, with both sulfurs on an olive patch. It is labelled a disulfide bridge, S joined to S. A note"
    " says the bridge pins two parts of a protein together.")
def thiol_bridge(c):
    inch(c)
    m = Mol(
        c,
        (0.45, 0.2),
        "CA 0,0; CB CA -30; S:SH CB 30; N:H3N+ CA 210 /; C CA 90; O1 C 150 =; O2:O- C 30",
        b=0.3,
        width=1.1,
    )
    m.patch("S", SH)
    lines(c, (0.72, -0.3), "cysteine|a free thiol", pos="below", gap=0)
    go(c, 1.6, 2.72, 0.2, over="two thiols join,|lose two hydrogens")
    m = Mol(c, (3.62, 0.05), "S1 -0.5,0; S2 S1 0; C1 S1 120; C2 C1 180; C3 S2 60; C4 C3 0", b=0.36, width=1.1)
    m.patch("S1 S2", SH)
    lines(c, (3.62, -0.3), "a disulfide bridge,|S joined to S", pos="below", gap=0)
    c.text((2.2, -0.85), "the bridge pins two parts of a protein together", pos="below", color="muted")
