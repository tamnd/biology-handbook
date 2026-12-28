"""C1, Chapter 3, fig:shared-four. The four things that every cell has, in a cell drawn plain. Not to scale."""

import numpy as np

import _c1_03 as k
from _c1_kit import Part, inches
from bhb.figlib import bio, figure

CODE = "C1"


@figure("c1-03-shared-four", size=(4.25, 2.6),
        alt="A plain round cell. Its edge is a brown double line, the membrane. Inside, a blue coiled thread is the "
            "DNA, orange grains near it are ribosomes, and a rust-red two-part molecule with a lightning sign is ATP. "
            "Each of the four is labelled.")
def shared_four(c):
    inches(c, 4.25, 2.6)
    C, s = np.array([2.05, 1.24]), 0.242
    p = Part(c, C, s)
    k.membrane_circle(p, (0, 0), 5.0, 0.28, fill=k.CYTO)
    thread = k.coil((-0.9, 0.9), 2.4, 1.9, seed=11, turns=4.0)
    p.path(thread, color=k.DNA, width=1.1)
    pts = [(-3.6, 1.6), (-3.2, -1.1), (-1.6, -2.4), (0.2, -1.6), (0.6, 3.6), (2.6, 2.6), (2.9, 0.6), (-1.9, 3.5)]
    k.grains(p, np.array(pts), 0.26)
    # ATP: two parts (adenosine and three phosphates) with a lightning sign, in the accent.
    p.rounded_rect(0.3, -3.6, 1.4, -2.6, 0.3, color="accent", width=1.0, fill="#F3D9D2")
    for i in range(3):
        p.circle((1.7 + 0.58 * i, -3.1), 0.27, color="accent", width=1.0, fill="#F3D9D2")
    p.path([(2.35, -2.5), (2.05, -1.8), (2.5, -1.8), (2.2, -1.1)], color="accent", width=1.4)
    for at, to, words, pos in (((0.72, 2.1), (-3.5, 3.5), "membrane", "left"), ((0.72, 0.5), (-2.72, 0.02), "DNA", "left"),
                               ((3.36, 1.9), (2.6, 2.6), "ribosomes", "right"), ((3.36, 0.5), (3.13, -3.1), "ATP", "right")):
        c.segment(at, C + s * np.array(to), color="muted", width=0.5)
        c.text(at, words, pos=pos, gap=1.5)
    bio.not_to_scale(c, (3.8, 0.17))
