"""F3, Chapter 9, fig:f3-09-reverse-pair. Addition and elimination run over the same highest point from the two sides."""

from _f3_kit import CODE, frame, hill, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-09-reverse-pair",
    size=(5.02, 2.9),
    alt="One energy graph with the reaction progress on the horizontal axis and energy on the vertical axis."
    " A single curve rises from a well at the left, labelled alkene plus water, to a high peak, drops into"
    " a dip labelled carbocation, crosses a second, lower peak, and falls to a lower well at the right,"
    " labelled alcohol. A right-pointing arrow along the top is labelled addition, uses the double bond; a"
    " left-pointing arrow along the top is labelled elimination, makes the double bond. The high peak is"
    " marked the same highest point. A note reads a reaction and its reverse share one path and one"
    " highest point.")
def reverse_pair(c):
    inch(c)
    frame(c, 4.6, 1.85, "progress", "energy")
    hill(c, [0.25, 1.6, 2.4, 3.05, 4.35], [0.7, 1.55, 0.95, 1.2, 0.35], color="ink")
    c.point((1.6, 1.55), color="accent", r=2.8)
    c.text((1.6, 1.62), "the same highest point", pos="above", color="accent")
    c.text((2.4, 0.88), "carbocation", pos="below", gap=0, color="muted")
    c.text((0.7, 0.56), "alkene + water", pos="below", gap=0)
    c.text((4.1, 0.26), "alcohol", pos="below", gap=0)
    c.arrow((0.35, 2.2), (1.95, 2.2), color="accent", width=1.3)
    c.text((1.15, 2.24), "addition, uses the double bond", pos="above")
    c.arrow((4.25, 2.2), (2.65, 2.2), color="dna", width=1.3)
    c.text((3.45, 2.24), "elimination, makes the double bond", pos="above")
    c.text((2.3, -0.4), "a reaction and its reverse share one path and one highest point", pos="center", color="muted")
