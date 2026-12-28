"""C1, Chapter 5, fig:across-scales. The same lipid bilayer three ways: backed by a stiff wall in a bacterium, left
bare and wrapping inner rooms in an animal cell, and tied tail to tail as a single span in an archaeon of hot water.

A schematic, not to scale. Every membrane is drawn with the one lipid shape and the head and tail colours of the
chapter. The rust accent marks the one new idea, the single span of the archaeal membrane."""

import numpy as np

from bhb.figlib import FULL, figure

from _c1_05 import CODE, HEAD, TAIL  # noqa: F401

ACCENT = "accent"
WALL = "wall"


def membrane_ring(c, centre, r, gap=0.13, width=1.1):
    """A bilayer drawn as two close lines: the outer and inner faces of heads."""
    c.circle(centre, r, color=HEAD, width=width)
    c.circle(centre, r - gap, color=HEAD, width=width)


@figure("c1-05-across-scales", size=(FULL, 2.6), panels=3,
        alt="Three panels. A bacterium: a bilayer with a stiff hatched wall outside it, labelled wall takes the "
            "strain. An animal cell: a bare bilayer with no wall, holding a nucleus and two other sacs, each drawn "
            "with the same double-line bilayer. An archaeon in hot water: its membrane drawn as a single layer of "
            "lipids whose two tails join across the middle, one span not two.")
def across_scales(a, b, c):
    for panel in (a, b, c):
        panel.view(-2.25, 2.25, -2.75, 2.5)
    # panel a: a bacterium, the bilayer backed by a stiff wall
    membrane_ring(a, (0, 0), 1.35)
    na = 26
    for k in range(na):                                 # the hatched wall just outside the membrane
        t = np.radians(360 * k / na)
        d = np.array([np.cos(t), np.sin(t)])
        a.segment(1.42 * d, 1.72 * d, color=WALL, width=1.0)
    a.circle((0, 0), 1.74, color=WALL, width=1.1)
    a.text((0, -2.45), "wall takes the strain")
    a.caption = "bacterium"

    # panel b: an animal cell, a bare bilayer wrapping inner rooms, each the same bilayer
    membrane_ring(b, (0, 0), 1.7)
    membrane_ring(b, (-0.45, 0.35), 0.62)               # the nucleus
    membrane_ring(b, (0.75, 0.55), 0.33)                # two other sacs
    membrane_ring(b, (0.45, -0.75), 0.33)
    b.text((0, -2.45), "no wall")
    b.caption = "animal cell"

    # panel c: an archaeon, the membrane a single span of lipids tied tail to tail
    rin, rout = 1.05, 1.55
    nc = 22
    for k in range(nc):
        t = np.radians(360 * k / nc)
        d = np.array([np.cos(t), np.sin(t)])
        perp = np.array([-d[1], d[0]])
        c.circle(rout * d, 0.1, color=HEAD, width=0.8, fill=HEAD)     # a head on the outer face
        c.circle(rin * d, 0.1, color=HEAD, width=0.8, fill=HEAD)      # and one on the inner face
        pts = [rin * d + (rout - rin) * d * s + perp * 0.05 * np.sin(3 * np.pi * s) for s in np.linspace(0.12, 0.88, 12)]
        c.spline(pts, color=TAIL, width=0.9)                         # one tail span across the whole membrane
    # a few heat marks of the hot water
    for ang in (35, 150, 300):
        t = np.radians(ang)
        base = 1.95 * np.array([np.cos(t), np.sin(t)])
        wig = [base + (0, 0.14 * j) + (0.1 * np.sin(2 * np.pi * j), 0) for j in np.linspace(-1.1, 1.1, 10)]
        c.path(wig, color="muted", width=0.9)
    # the accent: this is one span, not two leaflets
    c.segment((0, rin + 0.02), (0, rout - 0.02), color=ACCENT, width=2.2)
    c.label((0, rout + 0.35), "one span, not two", pos="above", color=ACCENT, math=False, size="small")
    c.text((0, -2.45), "hot water")
    c.caption = "archaeon"
