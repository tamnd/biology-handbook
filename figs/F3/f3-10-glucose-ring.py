"""F3, Chapter 10, fig:f3-10-glucose-ring. Glucose as an open chain, folded, shut to the beta form, open again, shut to
the alpha form, and at balance."""

from _f3_10 import fold, sugar
from _f3_kit import CODE, Mol, Part, both, f, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-10-glucose-ring", size=(5.29, 3.6),
        alt="Six panels in two rows of three, following glucose as it opens and shuts its ring. Panel one:"
            " open-chain glucose, a vertical six-carbon chain with an aldehyde carbonyl at the top carbon, carbon"
            " one, and O H groups down the chain, with the O H on carbon five marked. Panel two: the chain folded"
            " so the oxygen of the carbon-five O H points at the carbon-one carbonyl carbon, with two curved"
            " arrows, one from that oxygen to the carbon and one from the carbon-to-oxygen double bond onto the"
            " oxygen. Panel three: the closed six-membered ring, with carbon one now carrying a new O H pointing"
            " up, labelled the beta form. Panel four: the ring opened again to the flat open-chain carbonyl at"
            " carbon one. Panel five: the ring closed the other way, with the new O H on carbon one pointing down,"
            " labelled the alpha form. Panel six: the alpha ring and the beta ring side by side with a trace of"
            " open chain between them, labelled a balance, about one-third alpha and two-thirds beta.")
def glucose_ring(c):
    inch(c)
    w3, h3 = 1.72, 1.75
    names = ("open chain", "fold", "beta form", "open again", "alpha form", "balance")
    for i, name in enumerate(names):
        x, y = (i % 3) * w3, -(i // 3) * h3
        c.text((x + 0.0, y + 0.8), f"({'abcdef'[i]})~{name}", pos="right", gap=0)
    b = 0.215
    Mol(c, (0.95, 0.5), "C1 0,0; O1:O C1 30 =; H1:H C1 150; C2 C1 270; O2:OH C2 0; C3 C2 270; O3:HO C3 180; C4 C3 270; O4:OH C4 0; C5 C4 270; O5:OH C5 0; "
        "C6 C5 270; O6:OH C6 0", b=b, width=1.1, hi="O5 C5-O5")
    c.text((1.06, 0.45), "1", pos="center", color="muted")
    c.text((0.85, 0.5 - 4 * b), "5", pos="center", color="muted")
    m = sugar(c, (w3 + 0.72, 0), one="open", hi="O5 C5-O5")
    fold(c, m)
    m = sugar(c, (2 * w3 + 0.78, 0), one="up", hi="O1 C1-O1")
    m = sugar(c, (0.72, -h3), one="open")
    m = sugar(c, (w3 + 0.72, -h3), one="down", hi="O1 C1-O1")
    p = Part(c, (2 * w3 + 0.1, -h3 + 0.12))
    sugar(p, (0.2, 0), s=0.2, one="down", all=False, link=0.24, hi="O1 C1-O1")
    sugar(p, (1.32, 0), s=0.2, one="up", all=False, link=0.24, hi="O1 C1-O1")
    both(p, 0.52, 1.0, 0)
    lines(p, (0.76, 0.08), "a trace of|open chain", pos="above", gap=0, color="muted")
    lines(p, (0.2, -0.62), "alpha:|one-third", pos="below", gap=0)
    lines(p, (1.3, -0.62), "beta:|two-thirds", pos="below", gap=0)
