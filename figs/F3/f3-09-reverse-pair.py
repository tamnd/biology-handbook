"""F3, Chapter 9, fig:f3-09-reverse-pair. Addition and elimination run over the same peak from the two sides."""

from _f3_kit import CODE, frame, hill, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-09-reverse-pair", size=(5.02, 2.9),
        alt="One energy graph with the reaction progress on the horizontal axis and energy on the vertical axis."
            " A single curve rises from a lower left well, labelled alkene plus water, to one peak in the middle,"
            " then falls to a lower right well, labelled alcohol. A right-pointing arrow along the top is labelled"
            " addition, uses the double bond; a left-pointing arrow along the top is labelled elimination, makes"
            " the double bond. The one peak is marked the same highest point for both directions. A note reads a"
            " reaction and its reverse share one path and one peak; only the direction differs.")
def reverse_pair(c):
    inch(c)
    frame(c, 4.6, 1.85, "progress", "energy")
    hill(c, [0.25, 2.3, 4.35], [0.75, 1.55, 0.4], color="ink")
    c.point((2.3, 1.55), color="accent", r=2.8)
    c.text((2.3, 1.62), "the same highest point", pos="above", color="accent")
    c.text((0.85, 0.62), "alkene + water", pos="below", gap=0)
    c.text((3.95, 0.28), "alcohol", pos="below", gap=0)
    c.arrow((0.35, 2.2), (1.95, 2.2), color="accent", width=1.3)
    c.text((1.15, 2.24), "addition, uses the double bond", pos="above")
    c.arrow((4.25, 2.2), (2.65, 2.2), color="dna", width=1.3)
    c.text((3.45, 2.24), "elimination, makes the double bond", pos="above")
    c.text((2.3, -0.4), "a reaction and its reverse share one path and one peak", pos="center", color="muted")
