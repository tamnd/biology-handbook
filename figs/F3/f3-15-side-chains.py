"""F3, Chapter 15, fig:side-chains. The twenty side chains carry the functional groups of Chapter 3."""

from _f3_15 import aromatic_ring, w
from bhb.figlib import figure

ALT = "A grid of six boxes, each a group of amino acid side chains sorted by the functional group it carries. Box one, greasy: plain hydrocarbon side chains, no charge, marked water pushes them in. Box two, hydroxyl and amide: side chains with an O H or an amide, marked hydrogen bonds. Box three, acidic: side chains with a carboxyl group, marked negative at pH 7. Box four, basic: side chains with an amino group or another nitrogen base, marked positive at pH 7. Box five, thiol: one side chain with an S H, marked forms a bridge. Box six, aromatic: three side chains with flat rings, marked the rings of Chapter 13. A caption reads the twenty side chains carry the functional groups of Chapter 3, grouped here by kind."


BOXES = [
    ("greasy", r"\mathrm{CH_3}", "no charge, water pushes them in"),
    ("hydroxyl and amide", r"\mathrm{O\,H}", "hydrogen bonds"),
    ("acidic", r"\mathrm{COO^-}", "negative at pH 7"),
    ("basic", r"\mathrm{NH_3^+}", "positive at pH 7"),
    ("thiol", r"\mathrm{S\,H}", "forms a bridge"),
    ("aromatic", None, "the rings of Chapter 13"),
]


@figure("f3-15-side-chains", size=(w(1.0), 3.0), aspect="auto", alt=ALT)
def side_chains(c):
    bw, bh = 2.4, 1.0
    for i, (title, group, note) in enumerate(BOXES):
        col, row = i % 3, i // 3
        x0 = 0.3 + col * (bw + 0.2)
        y0 = 2.6 - row * (bh + 0.25)
        c.rounded_rect(x0, y0, x0 + bw, y0 + bh, 0.08, color="muted", width=0.8)
        c.text((x0 + bw / 2, y0 + bh - 0.2), title, pos="center", size="scriptsize", color="ink")
        if group:
            c.label((x0 + bw / 2, y0 + 0.5), group, pos="center", size="scriptsize", color="accent")
        else:
            aromatic_ring(c, x0 + bw / 2, y0 + 0.45, 0.17, color="accent", width=0.8)
        c.text((x0 + bw / 2, y0 + 0.17), note, pos="center", size="scriptsize", color="mutedtext")
    c.text((4.0, 0.15), "the twenty side chains carry the functional groups of Chapter 3, grouped here by kind",
           pos="center", size="footnotesize", color="mutedtext")
