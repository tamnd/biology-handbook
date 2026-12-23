"""F3, Chapter 7, fig:nucleophile-electrophile. The arrow runs from the rich partner to the poor one."""

from _f3_07 import CODE, double_bond, lone_pair, proton, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A central picture and two galleries. In the centre, an atom with a lone pair, marked rich and labelled"
       " nucleophile, sends a curved arrow to an atom marked with a part positive charge, labelled electrophile; the"
       " caption reads the arrow runs from rich to poor. On the left, a gallery of nucleophiles that a cell uses:"
       " hydroxide O H minus, the oxygen of water with its lone pairs, the nitrogen lone pair of an amine, and a"
       " thiolate sulfur S minus. On the right, a gallery of electrophiles: the carbon of a carbonyl group, drawn"
       " with a part positive charge because the oxygen pulls the double-bond electrons, a proton H plus, and a"
       " carbon that carries a leaving group.")


@figure("f3-07-nucleophile-electrophile", size=(w(1), 3.3), aspect="auto", alt=ALT)
def nucleophile_electrophile(c):
    c.path([(3.9, 0.4), (3.9, 3.0)], color="light", width=0.8)
    c.path([(8.1, 0.4), (8.1, 3.0)], color="light", width=0.8)

    # centre: the one move
    yc = 1.9
    nx, px = 5.0, 7.0
    c.label((nx, yc), r"\mathrm{Nu}", pos="center", size="small", color="ink")
    lone_pair(c, (nx, yc + 0.22), 90, dist=0.16, color="ink")
    c.label((px, yc), r"\mathrm{C}", pos="center", size="small", color="accent")
    c.label((px + 0.02, yc + 0.28), r"\delta+", pos="center", size="scriptsize", color="accent")
    push(c, (nx + 0.2, yc + 0.08), (6.0, yc + 0.5), (px - 0.22, yc + 0.08))
    c.text((nx, yc - 0.42), "rich, nucleophile", pos="center", size="footnotesize", color="ink")
    c.text((px, yc - 0.42), "poor, electrophile", pos="center", size="footnotesize", color="accent")
    c.text((6.0, yc - 1.0), "the arrow runs from rich to poor", pos="center", size="footnotesize",
           color="mutedtext")

    # left gallery: nucleophiles
    c.text((1.95, 2.75), "nucleophiles a cell uses", pos="center", size="footnotesize", color="ink")
    ys = [2.25, 1.75, 1.25, 0.75]
    c.label((1.0, ys[0]), r"\mathrm{HO^-}", pos="right", size="footnotesize", color="ink")
    lone_pair(c, (1.3, ys[0] + 0.18), 90, dist=0.12, color="ink")
    c.text((2.3, ys[0]), "hydroxide", pos="left", size="footnotesize", color="mutedtext")
    c.label((1.0, ys[1]), r"\mathrm{H_2O}", pos="right", size="footnotesize", color="ink")
    lone_pair(c, (1.3, ys[1] + 0.18), 90, dist=0.12, color="ink")
    c.text((2.4, ys[1]), "water", pos="left", size="footnotesize", color="mutedtext")
    c.label((1.0, ys[2]), r"\mathrm{R\!-\!NH_2}", pos="right", size="footnotesize", color="ink")
    lone_pair(c, (1.55, ys[2] + 0.18), 90, dist=0.12, color="ink")
    c.text((2.6, ys[2]), "amine", pos="left", size="footnotesize", color="mutedtext")
    c.label((1.0, ys[3]), r"\mathrm{R\!-\!S^-}", pos="right", size="footnotesize", color="ink")
    lone_pair(c, (1.45, ys[3] + 0.18), 90, dist=0.12, color="ink")
    c.text((2.5, ys[3]), "thiolate", pos="left", size="footnotesize", color="mutedtext")

    # right gallery: electrophiles
    c.text((10.05, 2.75), "electrophiles", pos="center", size="footnotesize", color="accent")
    # carbonyl
    co = (9.0, 2.15)
    c.label((co[0] - 0.02, co[1]), r"\mathrm{C}", pos="center", size="footnotesize", color="accent")
    double_bond(c, (co[0] + 0.14, co[1]), (co[0] + 0.7, co[1]), color="ink", width=0.8)
    c.label((co[0] + 0.8, co[1]), r"\mathrm{O}", pos="right", size="footnotesize", color="ink")
    c.label((co[0] - 0.02, co[1] + 0.26), r"\delta+", pos="center", size="scriptsize", color="accent")
    c.text((9.9, co[1]), "carbonyl carbon", pos="left", size="footnotesize", color="mutedtext")
    # proton
    proton(c, 9.0, 1.45)
    c.text((9.9, 1.45), "proton", pos="left", size="footnotesize", color="mutedtext")
    # carbon with a leaving group
    c.label((8.75, 0.78), r"\mathrm{C}", pos="center", size="footnotesize", color="accent")
    c.segment((8.9, 0.78), (9.35, 0.78), color="ink", width=0.8)
    c.label((9.45, 0.78), r"\mathrm{X}", pos="right", size="footnotesize", color="ink")
    c.text((9.95, 0.78), "has a leaving group", pos="left", size="footnotesize", color="mutedtext")
