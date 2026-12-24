"""F3, Chapter 15, fig:condensation-hydrolysis. One pair of reactions builds and breaks all four families."""

from _f3_15 import w
from bhb.figlib import figure

ALT = "A reaction drawn with a double arrow for a balance. On the left, two units side by side, the first ending in a group drawn as X-O H and the second starting with a group drawn as H-Y. On the right, the two units joined by a new X-Y bond, with a water molecule H 2 O drawn above the arrow leaving. The forward direction, left to right, is labelled condensation, lose water. The reverse direction, right to left, is labelled hydrolysis, add water. Below, four small boxes name the bond of each family: the glycosidic bond of a sugar, the ester of a fat, the peptide bond of a protein, and the phosphodiester bond of a nucleic acid, each marked as formed by condensation and cut by hydrolysis. A caption reads one pair of reactions builds and breaks all four families."


def unit(c, cx, cy, text, r=0.3):
    c.circle((cx, cy), r, color="ink", width=0.9, fill="white")
    c.label((cx, cy), text, pos="center", size="scriptsize", color="ink")


@figure("f3-15-condensation-hydrolysis", size=(w(1.0), 2.8), aspect="auto", alt=ALT)
def condensation_hydrolysis(c):
    y = 4.2
    # left side: two units with X-OH and H-Y
    unit(c, 1.0, y, r"1")
    c.label((1.55, y), r"\mathrm{X{-}O\,H}", pos="center", size="scriptsize", color="accent")
    unit(c, 2.6, y, r"2")
    c.label((3.2, y), r"\mathrm{H{-}Y}", pos="center", size="scriptsize", color="accent")
    # balance arrows
    c.arrow((3.9, y + 0.07), (5.6, y + 0.07), color="ink", width=0.9)
    c.arrow((5.6, y - 0.07), (3.9, y - 0.07), color="ink", width=0.9)
    c.text((4.75, y + 0.3), "condensation, lose water", pos="center", size="scriptsize", color="mutedtext")
    c.text((4.75, y - 0.32), "hydrolysis, add water", pos="center", size="scriptsize", color="mutedtext")
    c.label((4.75, y + 0.62), r"\mathrm{H_2O}", pos="center", size="scriptsize", color="accent")
    # right side: joined units
    unit(c, 6.2, y, r"1")
    unit(c, 7.0, y, r"2")
    c.segment((6.5, y), (6.7, y), color="accent", width=1.1)
    c.label((6.6, y + 0.3), r"\mathrm{X{-}Y}", pos="center", size="scriptsize", color="accent")
    # four boxes below
    names = ["glycosidic bond\n(a sugar)", "ester\n(a fat)", "peptide bond\n(a protein)",
             "phosphodiester\n(a nucleic acid)"]
    bx = [0.9, 2.8, 4.7, 6.6]
    for x, name in zip(bx, names):
        c.rounded_rect(x, 1.9, x + 1.6, 2.8, 0.1, color="muted", width=0.8)
        a, b = name.split("\n")
        c.text((x + 0.8, 2.55), a, pos="center", size="scriptsize", color="ink")
        c.text((x + 0.8, 2.2), b, pos="center", size="scriptsize", color="mutedtext")
    c.text((4.1, 1.5), "formed by condensation, cut by hydrolysis", pos="center", size="scriptsize", color="mutedtext")
    c.text((4.1, 1.1), "one pair of reactions builds and breaks all four families",
           pos="center", size="footnotesize", color="mutedtext")
