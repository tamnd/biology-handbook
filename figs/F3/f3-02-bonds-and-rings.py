"""F3, Chapter 2, fig:f3-02-bonds-and-rings. Ethene, cyclohexane, benzene and acetone, each with a new mark."""

from _f3_kit import CODE, Mol, chem, hexagon, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-02-bonds-and-rings", size=(5.29, 1.7),
        alt="Four small skeletal formulas in a row. First, labelled double bond, two dots joined by two short"
            " parallel lines, with the formula C2 H4 below. Second, labelled a ring, a plain hexagon of six lines,"
            " with the formula C6 H12 below. Third, labelled benzene, a hexagon with a circle drawn inside it,"
            " with the formula C6 H6 below. Fourth, a Y-shaped frame with a letter O joined to the central carbon"
            " by two parallel lines, labelled C equals O, with the formula C3 H6 O below.")
def bonds_and_rings(c):
    inch(c)
    c.point((0.2, 0), r=2.4)
    c.point((0.76, 0), r=2.4)
    for y in (-0.035, 0.035):
        c.segment((0.2, y), (0.76, y), width=1.2)
    hexagon(c, (1.92, 0), 0.32, width=1.2)
    hexagon(c, (3.32, 0), 0.32, circle=True, width=1.2)
    Mol(c, (4.72, -0.08), "C1 0,0; O C1 90 =; C2 C1 -150; C3 C1 -30", b=0.36, hi="O C1=O", width=1.2)
    for x, words, formula in ((0.48, "double bond", "C2H4"), (1.92, "a ring", "C6H12"), (3.32, "benzene", "C6H6"),
                              (4.72, r"$\mathrm{C{=}O}$", "C3H6O")):
        c.text((x, 0.6), words)
        chem(c, (x, -0.58), formula)
