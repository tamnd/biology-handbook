"""F3, Chapter 14, fig:summary. The two threads of the chapter: the counted two-electron world and the one-electron world."""

from _f3_14 import CODE, fish_hook, hexagon, push, radical_dot, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two panels side by side. The left panel, the counted two-electron world, shows a carbon climbing a short"
       " ladder from an alcohol to an acid with its oxidation level rising, and below it a hydride drawn as an H"
       " with two dots moving on one curved arrow to a flat ring labelled NAD. The right panel, the one-electron"
       " world, shows a bond breaking evenly into two dots with two fish-hook arrows, a loop of three arrows for the"
       " radical chain, an O2 marked with two dots, and a flat ring with a dot giving a hydrogen to stop the loop,"
       " labelled antioxidant. A line down the middle is labelled the flavin and oxygen cross both.")


@figure("f3-14-summary", size=(w(0.97), 2.8), aspect="auto", alt=ALT)
def summary(c):
    # divider
    c.segment((2.7, 0.4), (2.7, 2.5), color="muted", width=0.6, dash="dashed")
    c.text((2.7, 2.65), "the flavin and oxygen cross both", pos="center", size="scriptsize", color="mutedtext")

    # left: counted world
    c.text((1.3, 2.35), "the counted, two-electron world", pos="center", size="scriptsize", color="accent")
    # short rising ladder
    for i, lvl in enumerate(["-2", "0", "+3"]):
        x = 0.6 + i * 0.5
        yy = 1.6 + i * 0.22
        c.segment((x - 0.18, yy), (x + 0.18, yy), color="muted", width=0.8)
        c.text((x, yy + 0.14), lvl, pos="center", size="scriptsize", color="accent")
    c.text((1.1, 1.3), "oxidation level rises", pos="center", size="scriptsize", color="ink")
    # hydride to NAD
    c.label((0.6, 0.8), r"\mathrm{H^-}", pos="center", size="scriptsize", color="ink")
    radical_dot(c, (0.6, 0.8), angle_deg=200, dist=0.2, color="accent")
    radical_dot(c, (0.6, 0.8), angle_deg=240, dist=0.2, color="accent")
    push(c, (0.85, 0.75), (1.3, 0.95), (1.75, 0.8), color="accent", width=0.8)
    hexagon(c, 2.05, 0.8, 0.26, color="ink", width=0.8)
    c.text((2.05, 0.4), "NAD", pos="center", size="scriptsize", color="ink")

    # right: one-electron world
    c.text((4.5, 2.35), "the one-electron world", pos="center", size="scriptsize", color="ink")
    # bond breaking into two radicals
    c.label((3.4, 1.9), r"\mathrm{A}", pos="center", size="scriptsize", color="ink")
    c.label((3.7, 1.9), r"\mathrm{B}", pos="center", size="scriptsize", color="ink")
    fish_hook(c, (3.5, 1.78), (3.4, 1.55), (3.35, 1.35), color="accent", width=0.7)
    fish_hook(c, (3.6, 1.78), (3.7, 1.55), (3.75, 1.35), color="ink", width=0.7)
    radical_dot(c, (3.35, 1.2), angle_deg=90, dist=0.08, color="accent")
    radical_dot(c, (3.75, 1.2), angle_deg=90, dist=0.08, color="accent")
    c.text((3.55, 1.0), "homolysis", pos="center", size="scriptsize", color="mutedtext")
    # chain loop
    c.circle((4.7, 1.6), 0.3, color="muted", width=0.8)
    c.text((4.7, 1.6), "chain", pos="center", size="scriptsize", color="ink")
    # O2 with two dots
    c.label((5.5, 1.6), r"\mathrm{O_2}", pos="center", size="scriptsize", color="ink")
    radical_dot(c, (5.5, 1.6), angle_deg=60, dist=0.26, color="accent")
    radical_dot(c, (5.5, 1.6), angle_deg=120, dist=0.26, color="accent")
    # antioxidant ring with dot stopping the loop
    hexagon(c, 4.5, 0.75, 0.24, color="ink", width=0.8)
    c.circle((4.5, 0.75), 0.13, color="ink", width=0.5)
    radical_dot(c, (4.5, 0.75), angle_deg=0, dist=0.3, color="accent")
    c.text((4.5, 0.35), "antioxidant", pos="center", size="scriptsize", color="ink")
