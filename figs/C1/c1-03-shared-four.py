"""C1, Chapter 3, fig:shared-four. The four things that every cell has, in a cell drawn plain. Not to scale."""

import numpy as np

from bhb.figlib import WIDE, figure

import _c1_03 as k

CODE = "C1"


@figure("c1-03-shared-four", size=(WIDE, 2.3),
        alt="A plain round cell. Its edge is a brown double line, the membrane. Inside, a blue coiled thread is the "
            "DNA, orange grains near it are ribosomes, and a rust-red two-part molecule with a lightning sign is ATP. "
            "Each of the four is labelled.")
def shared_four(c):
    R = 5.0
    k.membrane_circle(c, (0, 0), R, 0.28, fill=k.CYTO)
    thread = k.coil((-0.6, 0.4), 2.6, 2.0, seed=11, turns=4.0)
    c.path(thread, color=k.DNA, width=1.1)
    pts = k.scatter(k.blob((-0.6, 0.4), 3.0, 2.4, 11, wobble=0.0), 12, 7, 0.9)
    k.grains(c, pts, 0.28)
    # ATP: two parts (adenosine-ribose and three phosphates) with a lightning sign, in the accent.
    c.rounded_rect(1.2, -3.3, 2.5, -2.2, 0.3, color="accent", width=1.0, fill="#F3D9D2")
    for i in range(3):
        c.circle((2.8 + 0.7 * i, -2.75), 0.32, color="accent", width=1.0, fill="#F3D9D2")
    bolt = np.array([(2.0, -2.0), (1.7, -1.1), (2.2, -1.1), (1.9, -0.2)])
    c.path(bolt, color="accent", width=1.4)
    c.text((-5.2, 3.6), "membrane", pos="right")
    c.segment((-4.3, 3.4), (-3.5, 2.6), color="muted", width=0.4)
    c.text((-0.6, 0.4), "DNA", pos="center")
    c.text((3.6, 2.0), "ribosomes", pos="right")
    near = min(pts, key=lambda q: (q[0] - 3.5) ** 2 + (q[1] - 1.9) ** 2)  # name the nearest grain, so the leader is short
    c.segment((3.5, 1.9), (near[0], near[1]), color="muted", width=0.4)
    c.text((3.9, -2.75), "ATP", pos="right")
