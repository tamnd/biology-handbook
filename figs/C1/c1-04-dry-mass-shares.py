"""C1, Chapter 4, fig:dry-mass-shares. The dry mass of E. coli broken into its parts. Shares in percent."""

from _c1_04 import LIPID, NUCLEIC, PROTEIN, SMALL, STORE, dry_mass_shares

from bhb.figlib import WIDE, figure, tint

CODE = "C1"

# The kind of each component, which fixes its colour, and a short name for the label.
KIND = {"protein": (PROTEIN, "protein"), "RNA": (NUCLEIC, "RNA"), "DNA": (NUCLEIC, "DNA"),
        "lipid": (LIPID, "lipid"), "lipopolysaccharide": (LIPID, "LPS"),
        "cell wall (murein)": (LIPID, "wall"), "glycogen": (STORE, "glycogen"),
        "other small molecules and ions": (SMALL, "other")}


@figure("c1-04-dry-mass-shares", size=(WIDE, 2.3), aspect="auto",
        alt="A bar broken into parts that add to 100 percent of the dry mass. Protein is the largest at 55 percent. "
            "RNA is 20 percent. Then lipid 9, lipopolysaccharide 3.4, DNA 3.1, cell wall 2.5, glycogen 2.5, and small "
            "molecules and ions about 4. The four macromolecule parts, protein, RNA, DNA and the cell envelope, are "
            "grouped and together are about nine tenths.")
def dry_mass_shares_fig(c):
    shares = dry_mass_shares()
    high = 9.0
    x = 0.0
    mids = []
    for name, pct in shares:
        colour, short = KIND[name]
        key = colour == PROTEIN      # protein, the one part that is more than half, is in the accent
        c.polygon([(x, 0), (x + pct, 0), (x + pct, high), (x, high)],
                  fill=tint("accent", 0.5) if key else tint(colour, 0.55),
                  color="accent" if key else "ink", width=0.7)
        mids.append((x + pct / 2, short, pct, key))
        x += pct
    assert abs(x - 100) <= 1       # the parts fill the whole bar, 100 percent of the dry mass

    # The group of macromolecules and the envelope, about nine tenths of the dry mass.
    group = sum(p for n, p in shares if n not in ("glycogen", "other small molecules and ions"))
    c.brace((0, high + 1.1), (group, high + 1.1), r"\text{macromolecules and envelope, about } 9/10")

    # Each part gets its name and percent, in two tiers below, with a thin leader to the part.
    order = sorted(range(len(mids)), key=lambda i: mids[i][0])
    tiers = ([mids[i] for k, i in enumerate(order) if k % 2 == 0],
             [mids[i] for k, i in enumerate(order) if k % 2 == 1])
    for row, items in zip((-5.0, -8.6), tiers):
        for j, (mx, short, pct, key) in enumerate(items):
            tx = 6 + (100 - 12) * (j + 0.5) / len(items)
            c.segment((mx, -1.6), (tx, row + 0.9), color="muted", width=0.4)
            c.text((tx, row), rf"{short} {pct:g}\%", pos="center", color="accent" if key else "ink")
