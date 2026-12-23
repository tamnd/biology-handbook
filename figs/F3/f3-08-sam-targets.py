"""F3, Chapter 8, fig:sam-targets. SAM methylates DNA, proteins and small molecules."""

from _f3_08 import CODE, box, w  # noqa: F401
from bhb.figlib import figure

ALT = ("In the centre a box labelled SAM with a methyl group on a plus-charged sulfur. Three arrows lead out from the"
       " methyl group to three targets, each arrow labelled one methyl transferred. The top arrow points to a short"
       " ladder labelled DNA base, with a methyl now on the base. The middle arrow points to a protein chain with a"
       " side-chain nitrogen, labelled lysine side chain, now carrying a methyl. The bottom arrow points to a small"
       " molecule labelled noradrenaline, which becomes adrenaline after a methyl joins its nitrogen. Below SAM a"
       " smaller box labelled SAH shows the neutral leaving group that is left behind each time. A note reads one"
       " carrier, one move, three families of target.")

TARGETS = [
    (2.45, "DNA base", "a mark on a gene"),
    (1.65, "lysine side chain", "tunes the protein"),
    (0.85, "noradrenaline", "becomes adrenaline"),
]


@figure("f3-08-sam-targets", size=(w(1), 3.0), aspect="auto", alt=ALT)
def sam_targets(c):
    cx, cy = 2.2, 1.65
    box(c, (cx, cy), 0.8, 0.35, "SAM")
    c.label((cx, cy + 0.62), r"\mathrm{CH_3{-}S^+}", pos="center", size="scriptsize", color="accent")
    box(c, (cx, cy - 0.95), 0.75, 0.3, "SAH", size="footnotesize")
    c.text((cx, cy - 1.42), "the leaving group left behind", pos="center", size="scriptsize", color="mutedtext")

    for ty, name, note in TARGETS:
        c.arrow((cx + 0.9, cy + 0.2), (5.6, ty), color="ink", width=0.8)
        c.label((5.85, ty), r"\mathrm{CH_3}", pos="right", size="scriptsize", color="accent")
        c.text((7.0, ty), name, pos="center", size="footnotesize", color="ink")
        c.text((8.5, ty), note, pos="center", size="scriptsize", color="mutedtext")
    c.text((4.3, 2.78), "one methyl transferred each time", pos="center", size="scriptsize", color="mutedtext")

    c.text((5.0, 0.4), "one carrier, one move, three families of target",
           pos="center", size="footnotesize", color="ink")
