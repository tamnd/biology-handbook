"""F3, Chapter 13, fig:nitrogen-amine. The lone pair is a base and a nucleophile; the count of carbons names the amine."""

from _f3_13 import CODE, lone_pair, proton, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("On the left, a nitrogen atom with three bonds and one lone pair drawn as two dots, labelled the lone pair."
       " Below it two uses of the pair: a curved arrow from the lone pair to a proton, labelled a base, and a curved"
       " arrow from the lone pair to a carbon marked delta plus, labelled a nucleophile. On the right, three amines"
       " in a row: a primary amine with one carbon and N H 2, a secondary amine with two carbons and N H, and a"
       " tertiary amine with three carbons and N. A note reads the lone pair is a base and a nucleophile; the count"
       " of carbons names the amine.")


@figure("f3-13-nitrogen-amine", size=(w(0.9), 2.7), aspect="auto", alt=ALT)
def nitrogen_amine(c):
    # left: the nitrogen and its lone pair
    nx, ny = 1.3, 2.1
    c.label((nx, ny), r"\mathrm{N}", pos="center", size="small", color="ink")
    for a in (210, 270, 330):
        import math
        c.segment((nx + 0.12 * math.cos(math.radians(a)), ny + 0.12 * math.sin(math.radians(a))),
                  (nx + 0.32 * math.cos(math.radians(a)), ny + 0.32 * math.sin(math.radians(a))),
                  color="ink", width=0.8)
    lone_pair(c, (nx, ny + 0.2), 90, dist=0.1, color="accent")
    c.text((nx + 0.02, ny + 0.55), "the lone pair", pos="center", size="scriptsize", color="accent")

    # use as a base
    yb = 1.05
    c.text((0.75, yb), "a base", pos="center", size="scriptsize", color="ink")
    push(c, (1.15, yb + 0.12), (1.45, yb + 0.26), (1.75, yb + 0.12), color="accent", width=0.8)
    proton(c, 1.95, yb + 0.08)
    # use as a nucleophile
    yn = 0.4
    c.text((0.8, yn), "a nucleophile", pos="center", size="scriptsize", color="ink")
    push(c, (1.2, yn + 0.1), (1.5, yn + 0.24), (1.85, yn + 0.1), color="accent", width=0.8)
    c.label((2.0, yn + 0.06), r"\mathrm{C}", pos="center", size="scriptsize", color="ink")
    c.label((2.0, yn + 0.3), r"\delta^+", pos="center", size="scriptsize", color="ink")

    # right: three amines
    labels = [(3.6, r"\mathrm{R{-}NH_2}", "primary"),
              (4.95, r"\mathrm{R_2NH}", "secondary"),
              (6.3, r"\mathrm{R_3N}", "tertiary")]
    for x, lab, name in labels:
        c.label((x, 1.7), lab, pos="center", size="small", color="ink")
        c.text((x, 1.25), name, pos="center", size="scriptsize", color="mutedtext")
    c.text((4.95, 0.55), "the count of carbons on the nitrogen names the amine", pos="center",
           size="scriptsize", color="ink")
