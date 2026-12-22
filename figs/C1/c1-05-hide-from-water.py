"""C1, Chapter 5, fig:hide-from-water. Why lipids gather: a lone tail forces water into a tidy cage, a crowd hides
its tails. A schematic, not to scale."""

import numpy as np

from bhb.figlib import FULL, figure

from _c1_05 import CODE, TAIL, WATER, bilayer, lipid, ring, water_marks  # noqa: F401


def tail(c, base, length=1.6, width=1.4):
    """One lone water-fearing tail, a wavy line going up from base."""
    pts = [(base[0] + 0.12 * np.sin(3 * np.pi * t), base[1] + length * t) for t in np.linspace(0, 1, 18)]
    c.path(pts, color=TAIL, width=width)


@figure("c1-05-hide-from-water", size=(FULL, 2.3), panels=3,
        alt="Three panels. A lone lipid tail in water with the water in a tidy ring around it. Many lipids gathered "
            "into a ball with heads out and tails to a dry centre, a micelle. Two rows of lipids back to back as a "
            "flat sheet, heads to the water and tails hidden in the middle.")
def hide_from_water(a, b, c):
    rng = np.random.default_rng(11)

    # panel 1: a lone tail forces the water into a tidy cage
    tail(a, (0, -0.8))
    cage = ring((0, 0), 1.15, 12)
    water_marks(a, cage)
    a.circle((0, 0), 1.45, color="accent", width=1.0, dash="dashed")   # the key thing: the costly tidy cage
    a.caption = "a lone tail"

    # panel 2: a micelle, heads out and tails to a dry centre
    n = 12
    for k in range(n):
        ang = 360 * k / n
        r = np.radians(ang)
        head_at = (1.5 * np.cos(r), 1.5 * np.sin(r))
        lipid(b, head_at, angle=ang + 180, length=1.4, width=1.0, head_r=0.22, tail_len=0.7)
    water_marks(b, [(2.6 * np.cos(np.radians(t)), 2.6 * np.sin(np.radians(t))) for t in range(15, 360, 40)])
    b.caption = "a ball (micelle)"

    # panel 3: a flat double sheet, tails hidden in the middle
    bilayer(c, -1.8, 1.8, 0.0, 0.52, 0.95, head_r=0.2, tail_len=0.6, width=1.0)
    water_marks(c, [(x, 1.6 + 0.3 * rng.random()) for x in np.linspace(-1.6, 1.6, 6)])
    water_marks(c, [(x, -1.6 - 0.3 * rng.random()) for x in np.linspace(-1.6, 1.6, 6)])
    c.caption = "a flat sheet"
