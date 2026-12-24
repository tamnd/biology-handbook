"""F3, Chapter 14, fig:redox-seesaw. Oxidation and reduction as a seesaw: one side up only if the other is down."""

import math

from _f3_14 import CODE, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A seesaw balanced on a pivot. On the left seat a molecule lettered A rises, with an arrow up labelled"
       " oxidised, loses electrons, level rises. On the right seat a molecule lettered B falls, with an arrow down"
       " labelled reduced, gains electrons, level falls. A curved arrow of two electrons runs from A across the"
       " pivot to B. A note reads A is the reducing agent, it is oxidised; B is the oxidising agent, it is reduced.")


@figure("f3-14-redox-seesaw", size=(w(0.9), 2.5), aspect="auto", alt=ALT)
def redox_seesaw(c):
    px, py = 2.4, 1.1
    # pivot triangle
    c.polygon([(px - 0.22, py - 0.5), (px + 0.22, py - 0.5), (px, py)], color="muted", width=0.8, fill="light")
    # tilted beam
    ang = math.radians(14)
    half = 1.7
    la = (px - half * math.cos(ang), py + half * math.sin(ang))
    rb = (px + half * math.cos(ang), py - half * math.sin(ang))
    c.segment(la, rb, color="ink", width=1.1)
    # seats
    c.label((la[0], la[1] + 0.22), r"\mathrm{A}", pos="center", size="small", color="ink")
    c.label((rb[0], rb[1] + 0.22), r"\mathrm{B}", pos="center", size="small", color="ink")
    # arrows up / down
    c.arrow((la[0] - 0.02, la[1] + 0.4), (la[0] - 0.02, la[1] + 0.9), color="accent", width=0.8)
    c.text((la[0], la[1] + 1.1), "oxidised", pos="center", size="scriptsize", color="accent")
    c.text((la[0], la[1] + 0.92), "level rises", pos="center", size="scriptsize", color="accent")
    c.arrow((rb[0] + 0.02, rb[1] + 0.9), (rb[0] + 0.02, rb[1] + 0.4), color="accent", width=0.8)
    c.text((rb[0], rb[1] + 1.1), "reduced", pos="center", size="scriptsize", color="accent")
    c.text((rb[0], rb[1] + 0.92), "level falls", pos="center", size="scriptsize", color="accent")
    # two electrons from A to B
    push(c, (la[0] + 0.25, la[1] + 0.05), (px, py + 0.75), (rb[0] - 0.25, rb[1] + 0.05), color="ink", width=0.8)
    c.text((px, py + 0.92), "two electrons", pos="center", size="scriptsize", color="ink")
    # roles
    c.text((px, 0.35), "A is the reducing agent, oxidised;  B is the oxidising agent, reduced",
           pos="center", size="scriptsize", color="ink")
