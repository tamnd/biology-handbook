"""C1, Chapter 4, fig:charge-balance. The charge of an E. coli cell: potassium against glutamate and big molecules."""

from _c1_kit import inches, lines
from _c1_04 import PROTEIN, SMALL, read_contents

from bhb.figlib import figure, tint

CODE = "C1"

H = 2.0       # inches: the columns are schematic in height but equal: the cell as a whole is not charged


@figure("c1-04-charge-balance", size=(3.95, 2.95), alt="Two columns of equal height, one for positive charge and one for negative charge. The positive column "
            "is almost all potassium, with a thin band of magnesium and other ions. The negative column is split "
            "between glutamate, other small negative molecules, and a large band marked proteins, nucleic acids and "
            "other big molecules. A note says the two columns must match.")
def charge_balance(c):
    rows = {r["component"]: r for r in read_contents()}
    assert float(rows["potassium ion"]["conc_mM"]) == 230     # 0.23 mol/L at low osmolarity [@cayley1991]
    inches(c, 3.95, 2.95)
    low = 0.48
    # Each band is (height, colour, tint, label). The positive bands and the negative bands each add to H.
    pos = [(0.85 * H, "accent", 0.5, "potassium"), (0.15 * H, SMALL, 0.6, "magnesium\\\\and other")]
    neg = [(0.44 * H, PROTEIN, 0.55, "proteins,\\\\nucleic acids"), (0.33 * H, SMALL, 0.45, "glutamate"),
           (0.16 * H, SMALL, 0.7, "other small anions"), (0.07 * H, SMALL, 0.3, "chloride")]
    assert abs(sum(b[0] for b in pos) - H) < 1e-6 and abs(sum(b[0] for b in neg) - H) < 1e-6

    def column(x, bands, side):
        y, w = low, 0.34
        for ht, colour, k, name in bands:
            key = colour == "accent"
            c.polygon([(x, y), (x + w, y), (x + w, y + ht), (x, y + ht)],
                      fill=tint(colour, k), color="accent" if key else "ink", width=0.7)
            lines(c, (x if side == "left" else x + w, y + ht / 2), name, pos=side, align="left" if side == "right" else "right", gap=4,
                  color="accent" if key else "ink")
            y += ht

    column(0.98, pos, "left")
    column(2.26, neg, "right")
    c.text((1.15, low + H), "positive charge", pos="above", gap=4)
    c.text((2.43, low + H), "negative charge", pos="above", gap=4)
    lines(c, (1.91, 0.0), "the split among the negative carriers is\\\\schematic; only the totals are known to match", pos="above",
          color="mutedtext", gap=0)
