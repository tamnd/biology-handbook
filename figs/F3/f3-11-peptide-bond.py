"""F3, Chapter 11, fig:peptide-bond. The nitrogen shares its pair, so the peptide bond is part double."""

from _f3_11 import CODE, carbonyl, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two drawings of a peptide bond side by side. On the left, the amide group: a carbonyl carbon double-bonded"
       " up to an oxygen and single-bonded across to a nitrogen that carries a hydrogen, with the nitrogen lone"
       " pair drawn and a curved arrow showing it sharing toward the carbon-to-nitrogen bond; the flat six-atom"
       " group is shaded. On the right, a scale of carbon-to-nitrogen bond length: a short mark at 0.127"
       " nanometres labelled double bond, a long mark at 0.147 nanometres labelled single bond, and a mark between"
       " them at 0.133 nanometres labelled peptide bond, with a bracket showing it sits between single and double."
       " A note reads the nitrogen shares its pair, so the peptide bond is part double, short, stiff and hard to"
       " cut.")


@figure("f3-11-peptide-bond", size=(w(1), 3.0), aspect="auto", alt=ALT)
def peptide_bond(c):
    # left: the amide group
    y = 2.1
    c.region([(0.4, y - 0.35), (2.5, y - 0.35), (2.5, y + 0.35), (0.4, y + 0.35)], color="accent", k=0.12)
    c.label((0.5, y), r"\mathrm{C}_\alpha", pos="center", size="scriptsize", color="ink")
    c.segment((0.7, y), (1.0, y), color="ink", width=0.9)
    carbonyl(c, (1.15, y), color="ink")
    c.segment((1.3, y), (1.65, y), color="ink", width=0.9)
    c.label((1.85, y), r"\mathrm{N}", pos="center", size="small", color="accent")
    c.segment((2.0, y), (2.3, y), color="ink", width=0.9)
    c.label((2.45, y), r"\mathrm{H}", pos="center", size="scriptsize", color="ink")
    lone_pair(c, (1.85, y + 0.22), 90, dist=0.1, color="accent")
    push(c, (1.9, y + 0.28), (1.75, y + 0.18), (1.55, y + 0.08), color="accent", width=0.8)
    c.text((1.45, y - 0.55), "the flat peptide group", pos="center", size="scriptsize", color="mutedtext")

    # right: the bond-length scale
    x0, x1 = 3.6, 7.6
    ys = 2.0
    c.segment((x0, ys), (x1, ys), color="ink", width=0.9)
    marks = [(x0 + 0.1, "0.127", "double bond"), (x0 + 1.0, "0.133", "peptide bond"),
             (x1 - 0.1, "0.147", "single bond")]
    for mx, val, name in marks:
        col = "accent" if name == "peptide bond" else "ink"
        c.segment((mx, ys - 0.12), (mx, ys + 0.12), color=col, width=0.9)
        c.label((mx, ys + 0.3), val, pos="center", size="scriptsize", color=col, math=False)
        c.text((mx, ys - 0.32), name, pos="center", size="scriptsize", color=col)
    c.text((x1 + 0.02, ys - 0.02), "nm", pos="right", size="scriptsize", color="mutedtext")
    c.brace((x0 + 0.1, ys + 0.6), (x1 - 0.1, ys + 0.6), color="muted")
    c.text((x0 + 1.0, ys + 0.78), "between single and double", pos="center", size="scriptsize", color="mutedtext")

    c.text((4.0, 0.55), "the nitrogen shares its pair, so the peptide bond is part double, short, stiff and hard to"
           " cut", pos="center", size="footnotesize", color="ink")
