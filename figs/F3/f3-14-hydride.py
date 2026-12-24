"""F3, Chapter 14, fig:hydride. The hydride as a two-electron coin, and the hydride transfer move."""

from _f3_14 import CODE, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two parts. On the left, two particles compared: a hydride drawn as H with two dots and a minus sign,"
       " labelled a hydride, one proton and two electrons; and a proton drawn as H with a plus sign and no dots,"
       " labelled a proton, no electrons. On the right, the move: a carbon carrying an O H and an H, labelled the"
       " donor carbon, with a single curved arrow from the carbon-to-hydrogen bond to an acceptor dot on the right.")


@figure("f3-14-hydride", size=(w(0.85), 2.4), aspect="auto", alt=ALT)
def hydride(c):
    # left: hydride vs proton
    c.label((0.75, 1.75), r"\mathrm{H^-}", pos="center", size="small", color="ink")
    lone_pair(c, (0.75, 1.75), 180, dist=0.26, color="accent")
    c.text((0.85, 1.35), "a hydride:", pos="center", size="scriptsize", color="ink")
    c.text((0.85, 1.15), "proton + 2 electrons", pos="center", size="scriptsize", color="ink")

    c.label((0.75, 0.75), r"\mathrm{H^+}", pos="center", size="small", color="ink")
    c.text((0.85, 0.42), "a proton: no electrons", pos="center", size="scriptsize", color="ink")

    # right: the move
    dx, dy = 2.6, 1.3
    c.label((dx, dy), r"\mathrm{C}", pos="center", size="small", color="ink")
    c.label((dx, dy + 0.42), r"\mathrm{OH}", pos="center", size="scriptsize", color="ink")
    c.segment((dx, dy + 0.14), (dx, dy + 0.28), color="ink", width=0.8)
    c.label((dx, dy - 0.4), r"\mathrm{H}", pos="center", size="scriptsize", color="accent")
    c.segment((dx, dy - 0.14), (dx, dy - 0.28), color="ink", width=0.8)
    c.text((dx, dy - 0.68), "the donor carbon", pos="center", size="scriptsize", color="mutedtext")
    # curved arrow carrying the hydride to the acceptor
    push(c, (dx + 0.08, dy - 0.3), (dx + 0.7, dy + 0.1), (dx + 1.2, dy), color="accent", width=0.8)
    c.point((dx + 1.35, dy), color="ink", r=1.6)
    c.text((dx + 1.4, dy - 0.3), "acceptor", pos="center", size="scriptsize", color="ink")
