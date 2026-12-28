"""F3, Chapter 15, fig:f3-15-condensation-hydrolysis. Two units join and lose water; water comes back and cuts them."""

from _f3_kit import CODE, Mol, both, card, f, inch, lines  # noqa: F401
from bhb.figlib import figure, tint


@figure("f3-15-condensation-hydrolysis",
    size=(5.29, 2.6),
    alt="A reaction drawn with a double arrow for a balance. On the left, two units side by side, the first"
    " ending in a group drawn as X-O H and the second starting with a group drawn as H-Y; the O H and the"
    " H are coloured, because they leave as water. On the right, the two units joined by a new X-Y bond,"
    " with a water molecule H 2 O below them. The forward direction, left to right, is labelled"
    " condensation, lose water. The reverse direction, right to left, is labelled hydrolysis, add water."
    " Below, four small boxes name the bond of each family: the glycosidic bond of a sugar, the ester of a"
    " fat, the peptide bond of a protein, and the phosphodiester bond of a nucleic acid. A caption reads"
    " each is formed by condensation and cut by hydrolysis: one pair of reactions builds and breaks all"
    " four families.")
def condensation_hydrolysis(c):
    inch(c)
    y = 0.75

    def end(x, n):
        c.circle((x, y), 0.19, fill=tint("protein", 0.7), color="ink", width=1.1)
        c.label((x, y), str(n), pos="center")

    end(0.22, 1)
    Mol(c, (0.72, y), "X:X 0,0; O:OH X 0; C1 X 180 - 0.85", b=0.36, width=1.3, hi="O X-O", tone="water")
    c.label((1.42, y), "+", pos="center", color="muted")
    end(2.42, 2)
    Mol(c, (1.66, y), "H:H 0,0; Y:Y H 0; C1 Y 0 - 0.7", b=0.34, width=1.3, hi="H H-Y", tone="water")
    both(c, 2.74, 3.68, y, "condensation:|lose water", "hydrolysis:|add water")
    end(3.98, 1)
    Mol(c, (4.4, y), "X:X 0,0; Y:Y X 0; C1 X 180 - 0.7; C2 Y 0 - 0.7", b=0.34, width=1.3, hi="X-Y")
    end(5.1, 2)
    c.label((4.55, y - 0.42), r"+\;" + f("H2O"), pos="center", color="water")
    for i, words in enumerate(
        (
            "glycosidic bond|of a sugar",
            "ester|of a fat",
            "peptide bond|of a protein",
            "phosphodiester|bond of a|nucleic acid",
        )
    ):
        x = 0.65 + 1.315 * i
        card(c, x - 0.605, -0.62, x + 0.605, 0.02)
        lines(c, (x, -0.3), words, pos="center", color="accent")
    c.text((2.64, -0.82), "each is formed by condensation and cut by hydrolysis:", pos="center", color="muted")
    c.text((2.64, -1.0), "one pair of reactions builds and breaks all four families", pos="center", color="muted")
