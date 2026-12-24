"""F3, Chapter 15, fig:four-families. Four families, four units, four bonds, one plan."""

from _f3_15 import w
from bhb.figlib import figure

ALT = "A table with four rows, one per family, and four columns. The columns are headed family, unit, bond, and the chapter of the bond. Row one: carbohydrates, a sugar, the glycosidic bond, the acetal of Chapter 10. Row two: lipids, a fatty acid, the ester, the acyl transfer of Chapter 11. Row three: proteins, an amino acid, the peptide bond, the amide of Chapter 11. Row four: nucleic acids, a nucleotide, the phosphodiester bond, a double ester of Chapter 11. A note across the foot reads every bond is formed by condensation, losing water, and cut by hydrolysis, adding water. A caption reads four families, four units, four bonds, one plan."


HEADERS = ["family", "unit", "bond", "the chapter of the bond"]
ROWS = [
    ["carbohydrates", "a sugar", "glycosidic bond", "the acetal of Chapter 10"],
    ["lipids", "a fatty acid", "ester", "the acyl transfer of Chapter 11"],
    ["proteins", "an amino acid", "peptide bond", "the amide of Chapter 11"],
    ["nucleic acids", "a nucleotide", "phosphodiester bond", "a double ester of Chapter 11"],
]


@figure("f3-15-four-families", size=(w(1.0), 2.8), aspect="auto", alt=ALT)
def four_families(c):
    cols = [0.3, 2.0, 3.6, 5.3, 7.4]
    top, rowh = 4.0, 0.62
    # header
    for j, h in enumerate(HEADERS):
        c.text(((cols[j] + cols[j + 1]) / 2, top + 0.3), h, pos="center", size="scriptsize", color="ink")
    c.segment((cols[0], top + 0.1), (cols[-1], top + 0.1), color="ink", width=0.9)
    # rows
    for i, row in enumerate(ROWS):
        y = top - 0.2 - i * rowh
        for j, cell in enumerate(row):
            col = "ink" if j < 2 else ("accent" if j == 2 else "mutedtext")
            c.text(((cols[j] + cols[j + 1]) / 2, y), cell, pos="center", size="scriptsize", color=col)
        if i:
            c.segment((cols[0], y + rowh / 2), (cols[-1], y + rowh / 2), color="light", width=0.6)
    foot = top - 0.2 - 4 * rowh
    c.segment((cols[0], foot + 0.2), (cols[-1], foot + 0.2), color="ink", width=0.9)
    c.text(((cols[0] + cols[-1]) / 2, foot - 0.1),
           "every bond is formed by condensation, losing water, and cut by hydrolysis, adding water",
           pos="center", size="scriptsize", color="mutedtext")
    c.text(((cols[0] + cols[-1]) / 2, foot - 0.45), "four families, four units, four bonds, one plan",
           pos="center", size="footnotesize", color="ink")
