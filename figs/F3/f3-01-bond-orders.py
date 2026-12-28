"""F3, Chapter 1, fig:f3-01-bond-orders. Ethane, ethene and ethyne: one, two and three shared pairs, with the bond
lengths of mcmurry2023."""

from _f3_01 import padlock
from _f3_kit import CODE, Mol, card, f, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-01-bond-orders", size=(5.29, 2.4),
        alt="Three panels in a row, each showing two carbon atoms joined. Left panel: ethane, a single line"
            " between the two carbons, each carbon also holding three hydrogen atoms in a tetrahedral spread,"
            " labelled single bond, one shared pair, 154 picometres, turns freely, a curved arrow around the bond."
            " Middle panel: ethene, a double line between the two carbons, each carbon holding two hydrogen atoms,"
            " all six atoms flat in one plane, labelled double bond, two shared pairs, 134 picometres, flat, no"
            " turning, with a locked symbol. Right panel: ethyne, a triple line between the two carbons, each"
            " carbon holding one hydrogen, all four atoms in a straight line, labelled triple bond, three shared"
            " pairs, 120 picometres, straight line.")
def bond_orders(c):
    inch(c)
    b = 0.34
    for x, title, note, size, foot in ((0.82, "single bond", "one shared pair", 154, "turns freely"),
                                       (2.62, "double bond", "two shared pairs", 134, "flat, no turning"),
                                       (4.42, "triple bond", "three shared pairs", 120, "a straight line")):
        card(c, x - 0.83, -1.12, x + 0.83, 1.02)
        c.text((x, 0.95), title, pos="below")
        c.text((x, -0.45), note, pos="below")
        c.text((x, -0.66), f"{size} pm", pos="below", color="accent")
        c.text((x, -0.88), foot, pos="below")
    h = b * 1.54 / 2
    Mol(c, (0.82, 0.2), f"C1 {-h / b},0; C2 C1 0 - 1.54; H1 C1 110 - 1; H2 C1 -155 > 1; H3 C1 -105 / 1; H4 C2 70 - 1; H5 C2 -25 > 1;"
        "H6 C2 -75 / 1", b=b, width=1.1)
    c.spline([(0.76, 0.36), (0.86, 0.32), (0.89, 0.2), (0.85, 0.08), (0.76, 0.04)],
             color="accent", width=1.1, arrow="->")
    h = 1.34 / 2
    Mol(c, (2.62, 0.2), f"C1 {-h},0; C2 C1 0 = 1.34; H1 C1 121; H2 C1 -121; H3 C2 59; H4 C2 -59", b=b, width=1.1)
    padlock(c, (2.62, 0.47))
    h = 1.2 / 2
    Mol(c, (4.42, 0.2), f"C1 {-h},0; C2 C1 0 # 1.2; H1 C1 180; H2 C2 0", b=b, width=1.1)
