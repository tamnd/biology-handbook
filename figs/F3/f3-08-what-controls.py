"""F3, Chapter 8, fig:f3-08-what-controls. The four things that steer a substitution to the one step or to the two
steps."""

from _f3_kit import CODE, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-08-what-controls",
    size=(5.29, 3.1),
    alt="A table with four rows, one for each deciding factor, and two columns, favours one step and favours"
    " two steps. Row the carbon: one step, a methyl or a carbon with one neighbour, open and cannot hold a"
    " charge; two steps, a carbon with three neighbours, crowded and holds a charge well. Row the leaving"
    " group: one step, a good leaving group helps; two steps, a good leaving group is needed most. Row the"
    " nucleophile: one step, a strong nucleophile; two steps, a weak nucleophile. Row the solvent: one"
    " step, a solvent that frees the nucleophile; two steps, a solvent that steadies a charge, such as"
    " water. A heading reads what steers a substitution.")
def what_controls(c):
    inch(c)
    c.text((2.55, 1.42), "what steers a substitution", pos="center", color="accent")
    c.text((1.35, 1.12), "favours one step", pos="right", gap=0)
    c.text((3.3, 1.12), "favours two steps", pos="right", gap=0)
    c.segment((0, 0.97), (5.2, 0.97), color="muted", width=0.9)
    rows = (
        (
            "the carbon",
            "a methyl or one neighbour:|open, holds no charge",
            "three neighbours: crowded,|holds a charge well",
        ),
        ("the leaving|group", "a good one helps", "a good one is needed most"),
        ("the nucleophile", "a strong nucleophile", "a weak nucleophile"),
        ("the solvent", "frees the nucleophile", "steadies a charge,|as water does"),
    )
    y = 0.97
    for i, (a, one, two) in enumerate(rows):
        h = (0.56, 0.5, 0.4, 0.5)[i]
        lines(c, (0, y - h / 2), a, pos="right", align="left", gap=0, color="dna")
        lines(c, (1.35, y - h / 2), one, pos="right", align="left", gap=0)
        lines(c, (3.3, y - h / 2), two, pos="right", align="left", gap=0)
        y -= h
        c.segment((0, y), (5.2, y), color="light", width=0.7)
