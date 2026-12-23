"""F3, Chapter 7, fig:summary. The chapter in one picture: the move, the four rules, the energy dip."""

from _f3_07 import CODE, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Three panels. The left panel shows the one move: an atom with a lone pair, marked rich, sends a curved arrow"
       " to an atom marked with a part positive charge, poor, labelled the arrow runs from nucleophile to"
       " electrophile. The middle panel lists the four rules as a checklist: tail on electrons, head on an atom or a"
       " gap, no atom past four bonds, charge balances. The right panel shows a two-step energy graph with two peaks"
       " and a dip between them, the dip marked the reactive intermediate, below the peaks and above the start and"
       " product.")

RULES = ["tail on electrons", "head on an atom or a gap", "no atom past four bonds", "charge balances"]


@figure("f3-07-summary", size=(w(0.97), 2.7), aspect="auto", alt=ALT)
def summary(c):
    c.path([(3.85, 0.4), (3.85, 2.5)], color="light", width=0.8)
    c.path([(7.75, 0.4), (7.75, 2.5)], color="light", width=0.8)

    # panel A: the one move
    y = 1.65
    c.label((1.1, y), r"\mathrm{Nu}", pos="center", size="footnotesize", color="ink")
    lone_pair(c, (1.1, y + 0.22), 90, dist=0.14, color="ink")
    c.label((2.7, y), r"\mathrm{C}", pos="center", size="footnotesize", color="accent")
    c.label((2.72, y + 0.26), r"\delta+", pos="center", size="scriptsize", color="accent")
    push(c, (1.35, y + 0.08), (1.9, y + 0.42), (2.5, y + 0.08))
    c.text((1.1, y - 0.4), "rich", pos="center", size="footnotesize", color="ink")
    c.text((2.7, y - 0.4), "poor", pos="center", size="footnotesize", color="accent")
    c.text((1.9, 0.6), "from nucleophile to electrophile", pos="center", size="footnotesize", color="mutedtext")

    # panel B: the four rules
    c.text((5.8, 2.25), "the four rules", pos="center", size="footnotesize", color="ink")
    for i, rule in enumerate(RULES):
        yy = 1.75 - i * 0.38
        c.text((4.25, yy), "-", pos="left", size="footnotesize", color="accent")
        c.text((4.5, yy), rule, pos="left", size="footnotesize", color="mutedtext")

    # panel C: the two-step energy dip
    c.path([(8.1, 0.75), (11.5, 0.75)], color="ink", width=0.8, arrow="->")
    c.path([(8.1, 0.75), (8.1, 2.4)], color="ink", width=0.8, arrow="->")
    c.spline([(8.3, 1.0), (8.9, 2.2), (9.6, 1.55), (10.1, 1.55), (10.7, 1.95), (11.3, 1.05)],
             color="accent", width=1.2)
    c.point((9.85, 1.55), color="ink", r=1.6)
    c.text((9.85, 1.2), "reactive intermediate", pos="center", size="footnotesize", color="mutedtext")
