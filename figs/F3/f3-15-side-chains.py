"""F3, Chapter 15, fig:f3-15-side-chains. Six groups of side chains, sorted by the functional group they carry."""

from _f3_kit import CODE, Mol, card, hexagon, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-15-side-chains",
    size=(5.29, 3.2),
    alt="A grid of six boxes, each a group of amino acid side chains sorted by the functional group it"
    " carries. A thick bar at the top of each box stands for the backbone. Box one, greasy: a plain"
    " branched hydrocarbon side chain, marked no charge, water pushes them in. Box two, hydroxyl and"
    " amide: one side chain with an O H and one with an amide, marked hydrogen bonds. Box three, acidic: a"
    " side chain with a carboxylate group, marked negative at pH 7. Box four, basic: a long side chain"
    " that ends in N H 3 plus, marked positive at pH 7. Box five, thiol: a side chain with an S H, marked"
    " forms a bridge. Box six, aromatic: a side chain with a flat ring, marked the rings of Chapter 13. A"
    " caption reads the side chains carry the functional groups of Chapter 3.")
def side_chains(c):
    inch(c)
    rows = (
        ("greasy", "no charge:|water pushes them in", "C2 C1 270; C3 C2 210; C4 C2 330", ""),
        ("hydroxyl and amide", "hydrogen bonds", "O2:OH C1 270", "O2 C1-O2"),
        ("acidic", "negative at pH 7", "C2 C1 270; O1:O C2 210 =; O2:O- C2 330", "O1 O2 C2=O1 C2-O2"),
        ("basic", "positive at pH 7", "C2 C1 -30; C3 C2 30; C4 C3 -30; N1:NH3+ C4 30", "N1 C4-N1"),
        ("thiol", "forms a bridge", "S1:SH C1 270", "S1 C1-S1"),
        ("aromatic", "the rings of Chapter 13", "", ""),
    )
    for i, (title, note, spec, hi) in enumerate(rows):
        x, y = 0.88 + 1.77 * (i % 3), 0.72 - 1.46 * (i // 3)
        card(c, x - 0.85, y - 0.7, x + 0.85, y + 0.7)
        c.text((x, y + 0.57), title, pos="center")
        lines(c, (x, y - 0.62), note, pos="above", gap=0, color="accent" if hi or i in (0, 5) else "ink")
        top = y + 0.36
        for dx in (-0.42, 0.32) if i == 1 else (-0.4,) if i == 3 else (0,):
            c.segment((x + dx - 0.16, top), (x + dx + 0.16, top), color="protein", width=2.6)
            if i == 5:
                c.segment((x, top - 0.02), (x, top - 0.18), width=1.2)
                hexagon(c, (x, top - 0.38), 0.2, circle=True, width=1.2)
                continue
            s, h = (
                (spec, hi)
                if not (i == 1 and dx > 0)
                else ("C2 C1 270; O1:O C2 210 =; N1:NH2 C2 330", "O1 N1 C2=O1 C2-N1")
            )
            Mol(c, (x + dx, top - 0.02), "C0 0,0; C1 C0 270 - 0.9; " + s, b=0.2, width=1.2, hi=h)
    c.text((2.65, -1.62), "the side chains carry the functional groups of Chapter 3", pos="center", color="muted")
