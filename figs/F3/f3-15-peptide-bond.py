"""F3, Chapter 15, fig:peptide-bond. The peptide bond is an amide; the backbone repeats, the side chains differ."""

from _f3_15 import carbonyl, w
from bhb.figlib import figure

ALT = "A reaction drawn left to right. On the left, two amino acids side by side, each a central alpha carbon carrying an amino group N H 2, a carboxyl group C O O H, a hydrogen, and a side chain marked R. A reaction arrow labelled condensation, lose water joins the carboxyl of the first to the amino group of the second, with a water molecule leaving, and the reverse arrow is labelled hydrolysis, add water. On the right, the joined molecule, a dipeptide, with the new carbon-to-nitrogen bond marked the peptide bond, an amide, and a shaded flat plate drawn over the carbonyl and the nitrogen labelled flat and stiff. Below, a longer backbone is drawn: amino group, alpha carbon, carbonyl, repeated, with side chains R1, R2, R3 hanging off. A caption reads the peptide bond is an amide; the backbone repeats and the side chains differ."


def amino_acid(c, cx, cy):
    """A schematic amino acid: alpha carbon with NH2, COOH, R and H."""
    c.label((cx, cy), r"\mathrm{C}", pos="center", size="scriptsize", color="ink")
    c.label((cx - 0.4, cy), r"\mathrm{H_2N}", pos="center", size="scriptsize", color="accent")
    c.segment((cx - 0.2, cy), (cx - 0.1, cy), color="ink", width=0.8)
    c.label((cx + 0.45, cy), r"\mathrm{COOH}", pos="center", size="scriptsize", color="accent")
    c.segment((cx + 0.1, cy), (cx + 0.2, cy), color="ink", width=0.8)
    c.label((cx, cy + 0.3), r"\mathrm{R}", pos="center", size="scriptsize", color="ink")
    c.label((cx, cy - 0.3), r"\mathrm{H}", pos="center", size="scriptsize", color="mutedtext")


@figure("f3-15-peptide-bond", size=(w(1.0), 3.0), aspect="auto", alt=ALT)
def peptide_bond(c):
    y = 4.4
    amino_acid(c, 1.0, y)
    amino_acid(c, 2.4, y)
    c.arrow((3.3, y + 0.07), (4.9, y + 0.07), color="ink", width=0.9)
    c.arrow((4.9, y - 0.07), (3.3, y - 0.07), color="ink", width=0.9)
    c.text((4.1, y + 0.32), "condensation, lose water", pos="center", size="scriptsize", color="mutedtext")
    c.text((4.1, y - 0.34), "hydrolysis, add water", pos="center", size="scriptsize", color="mutedtext")
    c.label((4.1, y + 0.62), r"\mathrm{H_2O}", pos="center", size="scriptsize", color="accent")
    # right: a dipeptide, the peptide bond as a shaded plate
    bx = 5.6
    c.label((bx, y), r"\mathrm{C}", pos="center", size="scriptsize", color="ink")
    cn = carbonyl(c, (bx, y), up=0.3)
    c.segment((bx + 0.1, y), (bx + 0.35, y), color="accent", width=1.1)
    c.label((bx + 0.5, y), r"\mathrm{N}", pos="center", size="scriptsize", color="accent")
    c.label((bx + 0.5, y - 0.26), r"\mathrm{H}", pos="center", size="scriptsize", color="mutedtext")
    c.region([(bx - 0.18, y - 0.12), (bx + 0.68, y - 0.12), (bx + 0.68, cn[1] + 0.1),
              (bx - 0.18, cn[1] + 0.1)], color="accent", k=0.8)
    c.text((bx + 0.25, y - 0.5), "the peptide bond, an amide, flat and stiff", pos="center", size="scriptsize",
           color="accent")
    # below: a longer backbone
    yb = 2.0
    xs = [0.8 + 0.75 * k for k in range(7)]
    labels = [r"\mathrm{N}", r"\mathrm{C_\alpha}", r"\mathrm{C}", r"\mathrm{N}", r"\mathrm{C_\alpha}",
              r"\mathrm{C}", r"\mathrm{N}"]
    for i, x in enumerate(xs):
        c.label((x, yb), labels[i], pos="center", size="scriptsize", color="ink")
        if i:
            c.segment((xs[i - 1] + 0.15, yb), (x - 0.15, yb), color="ink", width=0.8)
    for i, rx in enumerate([xs[1], xs[4]]):
        c.label((rx, yb + 0.35), rf"\mathrm{{R_{i + 1}}}", pos="center", size="scriptsize", color="accent")
        c.segment((rx, yb + 0.12), (rx, yb + 0.22), color="accent", width=0.7)
    c.label((xs[2], yb + 0.32), r"\mathrm{O}", pos="center", size="scriptsize", color="mutedtext")
    c.text((3.0, 1.2), "the peptide bond is an amide; the backbone repeats and the side chains differ",
           pos="center", size="footnotesize", color="mutedtext")
