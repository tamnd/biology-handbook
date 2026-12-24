"""F3, Chapter 14, fig:nad. The two forms of NAD: NAD+ takes a hydride onto one ring carbon to become NADH."""

from _f3_14 import CODE, hexagon, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A reaction drawn with a two-way arrow. On the left a flat six-membered ring with a nitrogen and a plus"
       " charge, labelled N A D plus, the oxidised form, with one ring carbon marked poor in electrons and an"
       " incoming curved arrow carrying a hydride to it. On the right the same ring with an H added at that carbon"
       " and no charge, labelled N A D H, the reduced form. The forward arrow is labelled takes a hydride, reduced"
       " and the back arrow gives it back, oxidised.")


@figure("f3-14-nad", size=(w(0.85), 2.4), aspect="auto", alt=ALT)
def nad(c):
    # left ring: NAD+
    cx, cy, r = 1.1, 1.5, 0.42
    pts = hexagon(c, cx, cy, r, color="ink", width=0.9)
    c.label((cx, cy), r"\mathrm{N^+}", pos="center", size="scriptsize", color="accent")
    bottom = pts[4]  # a lower ring carbon as the acceptor
    c.point(bottom, color="accent", r=1.4)
    c.text((cx, cy - 0.95), r"NAD$^+$", pos="center", size="scriptsize", color="ink")
    c.text((cx, cy - 1.2), "oxidised", pos="center", size="scriptsize", color="mutedtext")
    push(c, (cx - 0.7, cy - 0.5), (cx - 0.4, cy - 0.65), (bottom[0] - 0.08, bottom[1] - 0.06),
         color="accent", width=0.8)
    c.text((cx - 0.75, cy - 0.2), "hydride", pos="center", size="scriptsize", color="accent")

    # arrows
    c.arrow((2.05, 1.6), (3.25, 1.6), color="ink", width=0.8)
    c.text((2.65, 1.78), "takes a hydride", pos="center", size="scriptsize", color="ink")
    c.arrow((3.25, 1.4), (2.05, 1.4), color="ink", width=0.8)
    c.text((2.65, 1.2), "gives it back", pos="center", size="scriptsize", color="ink")

    # right ring: NADH
    cx2, cy2 = 4.2, 1.5
    pts2 = hexagon(c, cx2, cy2, r, color="ink", width=0.9)
    c.label((cx2, cy2), r"\mathrm{N}", pos="center", size="scriptsize", color="ink")
    b2 = pts2[4]
    c.label((b2[0] - 0.02, b2[1] - 0.26), r"\mathrm{H}", pos="center", size="scriptsize", color="accent")
    c.segment((b2[0], b2[1]), (b2[0], b2[1] - 0.14), color="accent", width=0.8)
    c.text((cx2, cy2 - 0.95), "NADH", pos="center", size="scriptsize", color="ink")
    c.text((cx2, cy2 - 1.2), "reduced", pos="center", size="scriptsize", color="mutedtext")
