"""F3, Chapter 4, fig:summary. The chapter in one line: a single bond turns, so a chain prefers its roomy shapes; a
double bond is locked, and a cis one bends the chain; together these set how a chain packs, and so whether a fat is
a solid or a liquid."""

from _f3_04 import w  # noqa: F401
from bhb.figlib import figure


@figure("f3-04-summary", size=(w(0.95), 2.0),
        alt="A line of three boxes joined by arrows. First box, a single bond turns freely. An arrow to the second"
            " box, the chain prefers its roomy shapes, a straight zigzag or a chair ring. A second input from below,"
            " a double bond is locked and a cis one bends the chain, feeds the third box. Third box, the shape"
            " decides how the chain packs, so whether a fat is solid or liquid.")
def summary(c):
    def box(x, lines):
        c.rounded_rect(x - 1.25, -0.5, x + 1.25, 0.5, 0.12, color="ink", width=1.0)
        for i, line in enumerate(lines):
            c.text((x, 0.18 - 0.36 * i), line, pos="center", size="footnotesize")

    box(-3.5, ["a single bond", "turns freely"])
    box(0.0, ["the chain prefers", "its roomy shapes"])
    box(3.7, ["how the chain packs:", "solid or liquid"])
    c.arrow((-2.25, 0.0), (-1.3, 0.0), color="accent", width=1.1)
    c.arrow((1.3, 0.0), (2.4, 0.0), color="accent", width=1.1)
    c.text((1.85, 1.45), "a double bond is locked", pos="center", size="footnotesize")
    c.text((1.85, 1.1), "and a cis one bends the chain", pos="center", size="footnotesize")
    c.arrow((1.85, 0.85), (2.4, 0.55), color="accent", width=1.0)
