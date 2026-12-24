"""F3, Chapter 14, fig:antioxidant. Vitamin E stops a chain in a membrane; vitamin C restores it at the surface."""

import math

from _f3_14 import CODE, aromatic_ring, push, radical_dot, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A side view of part of a membrane, with fatty acid tails as wavy lines going down from a row of head groups"
       " at the top near the water. Among the tails sits vitamin E, a flat ring with an O H at the head near the"
       " water and a long tail reaching down. On the left a peroxyl radical L O O with a dot reaches the vitamin E;"
       " an arrow shows the O H hydrogen passing to it, labelled vitamin E gives a hydrogen, chain stops. The"
       " vitamin E is now a ring with a dot, labelled settled, will not carry the chain. At the surface vitamin C"
       " passes a hydrogen back to the vitamin E ring, labelled vitamin C restores vitamin E.")


@figure("f3-14-antioxidant", size=(w(1), 2.9), aspect="auto", alt=ALT)
def antioxidant(c):
    water_y = 2.5
    # water surface and head groups
    c.segment((0.3, water_y), (5.2, water_y), color="muted", width=0.7, dash="dashed")
    c.text((0.75, water_y + 0.18), "water", pos="center", size="scriptsize", color="mutedtext")
    for i in range(6):
        x = 0.7 + i * 0.8
        c.circle((x, water_y - 0.1), 0.08, color="muted", width=0.8, fill="light")
        # wavy tail
        pts = [(x, water_y - 0.2)]
        for k in range(1, 7):
            pts.append((x + 0.08 * math.sin(k * 1.5), water_y - 0.2 - k * 0.22))
        c.path(pts, color="muted", width=0.6)

    # vitamin E among the tails
    vex = 2.3
    aromatic_ring(c, vex, water_y - 0.35, 0.2, color="ink", width=0.8, circle_frac=0.5)
    c.label((vex - 0.02, water_y - 0.08), r"\mathrm{OH}", pos="center", size="scriptsize", color="accent")
    tail = [(vex, water_y - 0.55)]
    for k in range(1, 7):
        tail.append((vex + 0.09 * math.sin(k * 1.5), water_y - 0.55 - k * 0.22))
    c.path(tail, color="ink", width=0.7)
    c.text((vex + 0.02, water_y - 2.15), "vitamin E", pos="center", size="scriptsize", color="ink")

    # peroxyl radical reaching in from the left
    plx, ply = 1.4, water_y - 0.9
    c.label((plx, ply), r"\mathrm{LOO}", pos="center", size="scriptsize", color="accent")
    radical_dot(c, (plx + 0.28, ply), angle_deg=0, dist=0.12, color="accent")
    push(c, (vex - 0.18, water_y - 0.3), (vex - 0.6, ply + 0.15), (plx + 0.42, ply + 0.02),
         color="accent", width=0.8)
    c.text((1.7, ply - 0.3), "gives a hydrogen,", pos="center", size="scriptsize", color="ink")
    c.text((1.7, ply - 0.5), "chain stops", pos="center", size="scriptsize", color="ink")

    # vitamin E radical settled
    radical_dot(c, (vex + 0.22, water_y - 0.35), angle_deg=0, dist=0.1, color="accent")
    c.text((vex + 1.4, water_y - 0.6), "settled, will not", pos="center", size="scriptsize", color="mutedtext")
    c.text((vex + 1.4, water_y - 0.8), "carry the chain", pos="center", size="scriptsize", color="mutedtext")

    # vitamin C at the surface restores vitamin E
    vcx = 3.9
    c.label((vcx, water_y - 0.15), r"\mathrm{vit\,C}", pos="center", size="scriptsize", color="ink")
    push(c, (vcx - 0.15, water_y - 0.25), (vex + 0.6, water_y - 0.45), (vex + 0.22, water_y - 0.35),
         color="ink", width=0.8)
    c.text((vcx + 0.55, water_y - 0.45), "restores", pos="center", size="scriptsize", color="ink")
    c.text((vcx + 0.55, water_y - 0.65), "vitamin E", pos="center", size="scriptsize", color="ink")
