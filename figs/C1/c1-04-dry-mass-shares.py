"""C1, Chapter 4, fig:dry-mass-shares. The dry mass of E. coli broken into its parts. Shares in percent."""

from _c1_kit import inches
from _c1_04 import LIPID, NUCLEIC, PROTEIN, SMALL, STORE, dry_mass_shares

from bhb.figlib import WIDE, figure, tint

CODE = "C1"

# The kind of each component, which fixes its colour, and a short name for the label.
KIND = {"protein": (PROTEIN, "protein"), "RNA": (NUCLEIC, "RNA"), "DNA": (NUCLEIC, "DNA"),
        "lipid": (LIPID, "lipid"), "lipopolysaccharide": (LIPID, "LPS"),
        "cell wall (murein)": (LIPID, "wall"), "glycogen": (STORE, "glycogen"),
        "other small molecules and ions": (SMALL, "other")}


@figure("c1-04-dry-mass-shares", size=(WIDE, 2.5), alt="A bar broken into parts that add to 100 percent of the dry mass. Protein is the largest at 55 percent. "
            "RNA is 20 percent. Then lipid 9, lipopolysaccharide 3.4, DNA 3.1, cell wall 2.5, glycogen 2.5, and small "
            "molecules and ions about 4. The four macromolecule parts, protein, RNA, DNA and the cell envelope, are "
            "grouped and together are about nine tenths.")
def dry_mass_shares_fig(c):
    shares = dry_mass_shares()
    inches(c, WIDE, 2.5)
    s, x0, y0, y1 = 0.0408, 0.02, 1.34, 1.9      # s: inches for one percent
    x = 0.0
    for name, pct in shares:
        colour, short = KIND[name]
        key = colour == PROTEIN      # protein, the one part that is more than half, is in the accent
        a, b = x0 + s * x, x0 + s * (x + pct)
        c.polygon([(a, y0), (b, y0), (b, y1), (a, y1)], fill=tint("accent", 0.5) if key else tint(colour, 0.55),
                  color="accent" if key else "ink", width=0.7)
        mid, words = (a + b) / 2, rf"{short} {pct:g}\%"
        if pct >= 20:
            c.text((mid, (y0 + y1) / 2), words, pos="center", color="ink")
        else:                        # a narrow part: a line goes down to its name, each lower than the one before
            y = 1.36 - 0.19 * (len([q for _, q in shares[:[n for n, _ in shares].index(name)] if q < 20]) + 1)
            c.path([(mid, y0), (mid, y), (mid - 0.06, y)], color="muted", width=0.5)
            c.text((mid - 0.06, y), words, pos="left", color="ink", gap=1.5)
        x += pct
    assert abs(x - 100) <= 1       # the parts fill the whole bar, 100 percent of the dry mass
    # The group of macromolecules and the envelope, about nine tenths of the dry mass.
    group = sum(p for n, p in shares if n not in ("glycogen", "other small molecules and ions"))
    c.brace((x0, y1 + 0.05), (x0 + s * group, y1 + 0.05), r"\text{macromolecules and envelope, about } 9/10")
