"""F4, Chapter 5, fig:near-the-path. Two ways to sample the plants of a field. On the left the sampler walks the

easy path along the edge and measures the tall edge plants, so the estimate runs high. On the right the field is
split into squares, six are drawn at random across the whole field, and the plants in them give a fair estimate.
"""

from _f4_05 import grid, plant, ring, w  # noqa: F401
from bhb.figlib import figure, tint

ALT = ("Two maps of the same rectangular field, each dotted with small plant symbols that are tall near the lower"
       " edge, where a path runs, and short in the middle and far side. The left map is headed the easy sample. A"
       " looping line hugs the path along the lower edge, and only the plants it passes, all tall edge plants, are"
       " circled. A note reads sample taken along the path, estimate runs tall. The right map is headed the fair"
       " sample. The field is overlaid with a grid of equal squares, six squares are shaded by random numbers and"
       " spread across the whole field, near and far, and the plants inside the shaded squares, tall and short"
       " alike, are circled. A note reads squares drawn at random, estimate is fair.")

# a shared field: (x, y, height). Plants near the lower edge (y small) are tall, the rest short.
PLANTS = [
    (1.2, 1.0, 1.2), (3.0, 1.1, 1.3), (5.0, 0.9, 1.2), (7.0, 1.1, 1.3), (8.6, 1.0, 1.1),
    (1.6, 3.2, 0.6), (3.6, 3.0, 0.5), (5.6, 3.3, 0.6), (7.4, 3.1, 0.5),
    (2.2, 5.2, 0.5), (4.4, 5.4, 0.6), (6.6, 5.0, 0.5), (8.2, 5.3, 0.6),
    (1.4, 6.8, 0.5), (3.4, 6.6, 0.6), (5.4, 6.9, 0.5), (7.8, 6.7, 0.6),
]
FX0, FY0, FX1, FY1 = 0.5, 0.4, 9.5, 7.6


@figure("f4-05-near-the-path", size=(w(0.85), 3.4), panels=2, cols=2, aspect="equal", alt=ALT)
def near_the_path(left, right):
    for c in (left, right):
        c.rounded_rect(FX0, FY0, FX1, FY1, 0.1, color="muted", width=0.9)
        for (x, y, h) in PLANTS:
            plant(c, x, y, h=h)

    # left: the easy sample along the path
    left.segment((FX0, 0.25), (FX1, 0.25), color="mutedtext", width=1.1)
    left.text((5.0, 7.9), "the easy sample", pos="center", size="footnotesize")
    left.spline([(0.9, 0.9), (3.0, 1.4), (5.0, 0.8), (7.0, 1.4), (8.9, 0.9)],
                color="accent", width=1.1)
    for (x, y, h) in PLANTS:
        if y < 1.6:
            ring(left, x, y + h * 0.5, r=0.4)
    left.text((5.0, -0.3), "sample along the path, estimate runs tall", pos="center",
              size="scriptsize", color="mutedtext")

    # right: the fair sample on a random grid
    right.text((5.0, 7.9), "the fair sample", pos="center", size="footnotesize")
    NCOL, NROW = 5, 4
    cw = (FX1 - FX0) / NCOL
    ch = (FY1 - FY0) / NROW
    drawn = [(0, 0), (2, 1), (4, 0), (1, 3), (3, 2), (4, 3)]
    for (col, row) in drawn:
        x0 = FX0 + col * cw
        y0 = FY0 + row * ch
        right.polygon([(x0, y0), (x0 + cw, y0), (x0 + cw, y0 + ch), (x0, y0 + ch)],
                      color=None, width=0, fill=tint("accent", 0.85))
    grid(right, FX0, FY0, FX1, FY1, NCOL, NROW)
    for (x, y, h) in PLANTS:
        col = int((x - FX0) / cw)
        row = int((y - FY0) / ch)
        if (col, row) in drawn:
            ring(right, x, y + h * 0.5, r=0.4)
    right.text((5.0, -0.3), "squares drawn at random, estimate is fair", pos="center",
               size="scriptsize", color="mutedtext")
