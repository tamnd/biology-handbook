"""F2, Chapter 14, fig:strong-weak. The same amount of acid: strong splits fully, weak barely."""

from _f2_14 import CODE, beaker, ion, w, whole
from bhb.figlib import figure

SPOTS = [(-0.72, 0.16), (-0.42, 0.36), (-0.1, 0.14), (0.24, 0.32), (0.62, 0.15), (-0.7, 0.62), (-0.35, 0.8), (0.0, 0.58),
         (0.38, 0.72), (0.7, 0.5), (-0.68, 1.05), (-0.12, 1.02), (0.22, 1.08), (0.66, 0.98), (-0.4, 1.14), (0.45, 0.45)]
MIXED = [(-0.6, 0.2), (0.0, 0.18), (0.58, 0.24), (-0.32, 0.5), (0.36, 0.52), (-0.62, 0.8), (0.05, 0.84)]


@figure("f2-14-strong-weak", size=(w(0.9), 2.9),
        alt="Two beakers side by side at the same acid concentration. The left beaker is labelled strong acid and is"
            " full of separated ions, hydrogen ions and the matching negative ions, with almost no whole molecules"
            " drawn. The right beaker is labelled weak acid and is full of whole molecules, with only a few separated"
            " ions scattered among them. A caption notes both beakers hold the same amount of acid, but the strong"
            " acid is fully split and the weak acid is barely split.")
def strong_weak(c):
    for x, title, note in ((0, "strong acid", "fully split"), (2.35, "weak acid", "barely split")):
        beaker(c, x, 0, 1.75, 1.45)
        c.text((x, 1.5), title, pos="above")
        c.text((x, -0.04), note, pos="below", color="accent")
    for i, (a, b) in enumerate(SPOTS):
        ion(c, a, b, 1 if i % 2 else -1)
    for a, b in MIXED:
        whole(c, 2.35 + a, b)
    ion(c, 2.35 + 0.66, 0.68, 1)
    ion(c, 2.35 + 0.42, 1.05, -1)
    ion(c, -0.45, -0.42, 1)
    c.label((-0.33, -0.42), r"\mathrm{H^+}", pos="right")
    ion(c, 0.28, -0.42, -1)
    c.text((0.41, -0.42), "negative ion", pos="right")
    whole(c, 1.55, -0.42)
    c.text((1.72, -0.42), "whole molecule", pos="right")
    c.text((1.175, -0.58), "the same amount of acid in both beakers", pos="below")
