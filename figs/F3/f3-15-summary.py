"""F3, Chapter 15, fig:summary. One pair of reactions, four bonds, each a group from an earlier chapter."""

from _f3_15 import w
from bhb.figlib import figure

ALT = "One picture in two parts. At the top, the one plan: two units joining with a water molecule leaving, labelled condensation, and the reverse labelled hydrolysis. Below it, four small panels in a row, one per family: a glycosidic bond between two sugar rings labelled an acetal; an ester joining a fatty acid to a glycerol labelled an acyl transfer; a peptide bond between two amino acids labelled an amide; and a phosphodiester bond between two nucleotides labelled a double ester. A note across the foot reads one pair of reactions, four bonds, each a group from an earlier chapter."


@figure("f3-15-summary", size=(w(0.97), 2.8), aspect="auto", alt=ALT)
def summary(c):
    # top: the one plan
    y = 4.2
    c.circle((1.6, y), 0.22, color="ink", width=0.9, fill="white")
    c.label((1.6, y), r"1", pos="center", size="scriptsize", color="ink")
    c.circle((2.2, y), 0.22, color="ink", width=0.9, fill="white")
    c.label((2.2, y), r"2", pos="center", size="scriptsize", color="ink")
    c.arrow((2.8, y + 0.07), (4.6, y + 0.07), color="ink", width=0.9)
    c.arrow((4.6, y - 0.07), (2.8, y - 0.07), color="ink", width=0.9)
    c.text((3.7, y + 0.3), "condensation", pos="center", size="scriptsize", color="mutedtext")
    c.text((3.7, y - 0.32), "hydrolysis", pos="center", size="scriptsize", color="mutedtext")
    c.label((3.7, y + 0.6), r"\mathrm{H_2O}", pos="center", size="scriptsize", color="accent")
    c.circle((5.1, y), 0.22, color="ink", width=0.9, fill="white")
    c.circle((5.5, y), 0.22, color="ink", width=0.9, fill="white")
    c.segment((5.32, y), (5.28, y), color="accent", width=1.2)
    c.text((3.3, y + 0.95), "the one plan", pos="center", size="footnotesize", color="ink")
    # four panels
    panels = ["glycosidic bond\nan acetal", "ester\nan acyl transfer", "peptide bond\nan amide",
              "phosphodiester\na double ester"]
    pw = 1.7
    for i, p in enumerate(panels):
        x0 = 0.2 + i * (pw + 0.1)
        c.rounded_rect(x0, 2.1, x0 + pw, 3.1, 0.08, color="muted", width=0.8)
        c.circle((x0 + 0.6, 2.7), 0.14, color="ink", width=0.8, fill="white")
        c.circle((x0 + 1.0, 2.7), 0.14, color="ink", width=0.8, fill="white")
        c.segment((x0 + 0.74, 2.7), (x0 + 0.86, 2.7), color="accent", width=1.1)
        a, b = p.split("\n")
        c.text((x0 + pw / 2, 2.4), a, pos="center", size="scriptsize", color="ink")
        c.text((x0 + pw / 2, 2.18), b, pos="center", size="scriptsize", color="accent")
    c.text((3.8, 1.6), "one pair of reactions, four bonds, each a group from an earlier chapter",
           pos="center", size="footnotesize", color="mutedtext")
