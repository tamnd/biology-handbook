"""C1, Chapter 4, fig:charge-balance. The charge of an E. coli cell: potassium against glutamate and big molecules."""

from _c1_04 import PROTEIN, SMALL, read_contents

from bhb.figlib import figure, tint

CODE = "C1"

H = 30.0      # the columns are schematic in height but equal: the cell as a whole is not charged


@figure("c1-04-charge-balance", size=(3.9, 2.6), aspect="auto",
        alt="Two columns of equal height, one for positive charge and one for negative charge. The positive column "
            "is almost all potassium, with a thin band of magnesium and other ions. The negative column is split "
            "between glutamate, other small negative molecules, and a large band marked proteins, nucleic acids and "
            "other big molecules. A note says the two columns must match.")
def charge_balance(c):
    rows = {r["component"]: r for r in read_contents()}
    assert float(rows["potassium ion"]["conc_mM"]) == 230     # 0.23 mol/L at low osmolarity [@cayley1991]

    # Each band is (height, colour, tint, label). The positive bands and the negative bands each add to H.
    pos = [(0.85 * H, "accent", 0.5, "potassium"), (0.15 * H, SMALL, 0.6, "magnesium and other")]
    neg = [(0.44 * H, PROTEIN, 0.55, "proteins, nucleic acids"), (0.33 * H, SMALL, 0.45, "glutamate"),
           (0.16 * H, SMALL, 0.7, "other small anions"), (0.07 * H, SMALL, 0.3, "chloride")]
    assert abs(sum(b[0] for b in pos) - H) < 1e-6 and abs(sum(b[0] for b in neg) - H) < 1e-6

    def column(x, w, bands, side):
        y = 0.0
        for ht, colour, k, name in bands:
            key = colour == "accent"
            c.polygon([(x, y), (x + w, y), (x + w, y + ht), (x, y + ht)],
                      fill=tint(colour, k), color="accent" if key else "ink", width=0.7)
            lx = x - 1.5 if side == "left" else x + w + 1.5
            c.text((lx, y + ht / 2), name, pos=side, color="accent" if key else "ink")
            y += ht

    column(0, 10, pos, "left")
    column(34, 10, neg, "right")
    c.text((5, H + 1.8), "positive charge", pos="above")
    c.text((39, H + 1.8), "negative charge", pos="above")
    c.text((22, -3.6), "the split among the negative carriers is schematic;", pos="center", color="mutedtext")
    c.text((22, -5.2), "only the totals are known to match", pos="center", color="mutedtext")
