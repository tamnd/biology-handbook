"""F3, Chapter 15, fig:f3-15-four-families. A table of the four families with the unit, the bond and the chapter of the
bond."""

from _f3_kit import CODE, fatty, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-15-four-families", size=(5.29, 2.8),
        alt="A table with four rows, one per family, and four columns. The columns are headed family, unit, bond,"
            " and the chapter of the bond. Row one: carbohydrates, a sugar, the glycosidic bond, the acetal of"
            " Chapter 10. Row two: lipids, a fatty acid, the ester, the acyl transfer of Chapter 11. Row three:"
            " proteins, an amino acid, the peptide bond, the amide of Chapter 11. Row four: nucleic acids, a"
            " nucleotide, the phosphodiester bond, a double ester of Chapter 11. A note across the foot reads"
            " every bond is formed by condensation, losing water, and cut by hydrolysis, adding water. A caption"
            " reads four families, four units, four bonds, one plan.")
def four_families(c):
    inch(c)
    xs = (0.0, 1.05, 2.1, 3.62)
    table = (("carbohydrates", "a sugar", "glycosidic bond", "the acetal|of Chapter 10"),
             ("lipids", "a fatty acid", "ester", "the acyl transfer|of Chapter 11"),
             ("proteins", "an amino acid", "peptide bond", "the amide|of Chapter 11"),
             ("nucleic acids", "a nucleotide", "phosphodiester bond", "a double ester|of Chapter 11"))
    for x, s in zip(xs, ("family", "unit", "bond", "the chapter of the bond"), strict=True):
        c.text((x, 1.1), s, pos="right", gap=0, color="muted")
    c.segment((0, 0.95), (5.2, 0.95), width=1.1)
    for i, row in enumerate(table):
        y = 0.7 - 0.46 * i
        for k, (x, s) in enumerate(zip(xs, row, strict=True)):
            lines(c, (x, y), s, pos="right", align="left", gap=0, color="accent" if k == 2 else "ink")
        c.segment((0, y - 0.23), (5.2, y - 0.23), width=1.1 if i == 3 else 0.5, color="ink" if i == 3 else "muted")
    lines(c, (2.6, -1.03), "every bond is formed by condensation, losing water,|and cut by hydrolysis, adding water", pos="below", gap=0, color="muted")
