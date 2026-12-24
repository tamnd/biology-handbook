"""F3, Chapter 14, fig:homolysis. The two ways a bond breaks: heterolysis to two ions, homolysis to two radicals."""

from _f3_14 import CODE, fish_hook, lone_pair, push, radical_dot, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two ways to break the same bond, side by side with a bond labelled A to B at the top. On the left,"
       " heterolysis: one full curved arrow takes the pair to atom B, and the products are A with a plus charge and"
       " B with a minus charge and a lone pair, labelled two ions, one curved arrow. On the right, homolysis: two"
       " fish-hook arrows take one electron to A and one to B, and the products are A with a dot and B with a dot,"
       " labelled two radicals, two fish-hook arrows.")


@figure("f3-14-homolysis", size=(w(0.9), 2.6), aspect="auto", alt=ALT)
def homolysis(c):
    # the shared bond at top
    c.label((2.3, 2.3), r"\mathrm{A}", pos="center", size="small", color="ink")
    c.segment((2.46, 2.3), (2.74, 2.3), color="ink", width=1.0)
    c.label((2.9, 2.3), r"\mathrm{B}", pos="center", size="small", color="ink")

    # left: heterolysis
    c.text((1.1, 1.75), "heterolysis", pos="center", size="scriptsize", color="ink")
    push(c, (2.5, 2.15), (2.0, 1.75), (1.55, 1.35), color="accent", width=0.8)
    c.label((0.85, 0.9), r"\mathrm{A^+}", pos="center", size="small", color="ink")
    c.label((1.6, 0.9), r"\mathrm{B^-}", pos="center", size="small", color="ink")
    lone_pair(c, (1.6, 0.9), 270, dist=0.24, color="accent")
    c.text((1.25, 0.45), "two ions, one curved arrow", pos="center", size="scriptsize", color="mutedtext")

    # right: homolysis
    c.text((4.2, 1.75), "homolysis", pos="center", size="scriptsize", color="ink")
    fish_hook(c, (2.7, 2.15), (3.1, 1.8), (3.4, 1.4), color="accent", width=0.8)
    fish_hook(c, (2.5, 2.15), (2.2, 1.8), (1.95, 1.4), color="ink", width=0.8)
    c.label((3.9, 0.9), r"\mathrm{A}", pos="center", size="small", color="ink")
    radical_dot(c, (3.9, 0.9), angle_deg=20, dist=0.2, color="accent")
    c.label((4.6, 0.9), r"\mathrm{B}", pos="center", size="small", color="ink")
    radical_dot(c, (4.6, 0.9), angle_deg=160, dist=0.2, color="accent")
    c.text((4.3, 0.45), "two radicals, two fish-hooks", pos="center", size="scriptsize", color="mutedtext")

    # divider
    c.segment((2.3, 0.3), (2.3, 1.95), color="muted", width=0.6, dash="dashed")
