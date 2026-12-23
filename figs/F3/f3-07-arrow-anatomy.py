"""F3, Chapter 7, fig:arrow-anatomy. The four moves a curved arrow can make."""

from _f3_07 import CODE, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Four small drawings of a curved arrow in a row. First, an arrow whose tail is on a lone pair of two dots on"
       " an atom and whose head points to a separate atom, labelled lone pair to atom, makes a new lone pair."
       " Second, an arrow whose tail is on a lone pair and whose head points to the gap next to an atom, labelled"
       " lone pair to a gap, makes a new bond. Third, an arrow whose tail is on a bond line and whose head points to"
       " one of the two atoms, labelled bond to atom, makes a new lone pair and breaks the bond. Fourth, an arrow"
       " whose tail is on a bond and whose head points to a neighbouring gap, labelled bond to a gap, makes a new"
       " bond. A note reads the tail is always on electrons, the head always on their new home.")

CENTRES = [2.0, 4.67, 7.33, 10.0]
LABELS = ["lone pair to atom", "lone pair to a gap", "bond to atom", "bond to a gap"]


@figure("f3-07-arrow-anatomy", size=(w(0.95), 2.7), aspect="auto", alt=ALT)
def arrow_anatomy(c):
    y = 1.65
    for i, cx in enumerate(CENTRES):
        if i > 0:
            c.path([(cx - 1.5, 0.5), (cx - 1.5, 2.3)], color="light", width=0.7)
        c.text((cx, 0.7), LABELS[i], pos="center", size="footnotesize", color="ink")
    # cell 1: lone pair to atom
    cx = CENTRES[0]
    c.label((cx - 0.75, y), r"\mathrm{A}", pos="center", size="small", color="ink")
    lone_pair(c, (cx - 0.75, y + 0.3), 90, dist=0.16, color="ink")
    c.label((cx + 0.7, y), r"\mathrm{B}", pos="center", size="small", color="ink")
    push(c, (cx - 0.75, y + 0.44), (cx, y + 0.72), (cx + 0.62, y + 0.22))
    lone_pair(c, (cx + 0.7, y + 0.28), 90, dist=0.16, color="accent")
    # cell 2: lone pair to a gap
    cx = CENTRES[1]
    c.label((cx - 0.75, y), r"\mathrm{A}", pos="center", size="small", color="ink")
    lone_pair(c, (cx - 0.75, y + 0.3), 90, dist=0.16, color="ink")
    c.label((cx + 0.7, y), r"\mathrm{B}", pos="center", size="small", color="ink")
    push(c, (cx - 0.75, y + 0.44), (cx - 0.1, y + 0.66), (cx - 0.05, y + 0.05))
    c.segment((cx - 0.55, y), (cx + 0.5, y), color="accent", width=1.0)
    # cell 3: bond to atom
    cx = CENTRES[2]
    c.label((cx - 0.75, y), r"\mathrm{A}", pos="center", size="small", color="ink")
    c.label((cx + 0.7, y), r"\mathrm{B}", pos="center", size="small", color="ink")
    c.segment((cx - 0.55, y), (cx + 0.5, y), color="ink", width=1.0)
    push(c, (cx - 0.02, y + 0.1), (cx - 0.35, y + 0.6), (cx - 0.7, y + 0.2))
    lone_pair(c, (cx - 0.75, y + 0.3), 90, dist=0.16, color="accent")
    # cell 4: bond to a gap
    cx = CENTRES[3]
    c.label((cx - 0.9, y), r"\mathrm{A}", pos="center", size="small", color="ink")
    c.label((cx + 0.05, y), r"\mathrm{B}", pos="center", size="small", color="ink")
    c.label((cx + 0.9, y), r"\mathrm{D}", pos="center", size="small", color="ink")
    c.segment((cx - 0.7, y), (cx - 0.15, y), color="ink", width=1.0)
    push(c, (cx - 0.42, y + 0.1), (cx + 0.25, y + 0.62), (cx + 0.55, y + 0.08))
    c.segment((cx + 0.2, y), (cx + 0.72, y), color="accent", width=1.0)
    # note
    c.text((6.0, 0.3), "the tail sits on electrons, the head on their new home",
           pos="center", size="footnotesize", color="mutedtext")
