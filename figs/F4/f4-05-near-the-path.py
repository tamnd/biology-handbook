"""F4, Chapter 5, fig:near-the-path. Two ways to sample the plants of a field. On the left the sampler walks the

easy path along the edge and measures the tall edge plants, so the estimate runs high. On the right the field is
split into squares, six are drawn at random across the whole field, and the plants in them give a fair estimate.
"""

from _f4_05 import cell_box, grid, plant, w
from bhb.figlib import figure

Q = 0.94                   # the side of a square; the field is 5 squares wide and 4 squares deep
Y0 = 1.6                   # the lower edge of the field
# the plants, in squares from the lower left corner of the field; each one stands inside one square
PLANTS = [(0.5, 0.29), (1.42, 0.27), (2.55, 0.29), (3.45, 0.27), (4.5, 0.29),
          (0.35, 1.45), (0.7, 1.15), (1.55, 1.3), (2.48, 1.35), (3.3, 1.2), (3.68, 1.55), (4.45, 1.3),
          (0.6, 2.3), (1.4, 2.45), (2.3, 2.2), (2.7, 2.55), (3.5, 2.35), (4.6, 2.35),
          (0.45, 3.4), (1.52, 3.3), (2.5, 3.45), (3.4, 3.35), (4.48, 3.3)]
DRAWN = [(0, 0), (2, 1), (4, 0), (1, 3), (3, 2), (4, 3)]


def height(y):
    """Plants of the row beside the path are tall, all the others short."""
    return 0.58 if y < 1 else 0.3


def ring(c, x0, x, y):
    h = height(y)
    c.circle((x0 + x * Q, Y0 + y * Q + 0.5 * h), 0.5 * h + 0.07, color="accent", width=1.1)

ALT = ("Two maps of the same rectangular field, each dotted with small plant symbols that are tall near the lower"
       " edge, where a path runs, and short in the middle and on the far side. The left map is headed the easy"
       " sample. A wavy arrow hugs the path along the lower edge, and only the five plants it passes, all tall edge"
       " plants, are circled. A note reads sample along the path, estimate runs tall. The right map is headed the"
       " fair sample. The field is overlaid with a grid of equal squares, six squares are shaded by random numbers"
       " and spread across the whole field, near and far, and the plants inside the shaded squares, tall and short"
       " alike, are circled. A note reads squares drawn at random, estimate is fair.")


@figure("f4-05-near-the-path", size=(w(1.0), 3.4), aspect="equal", alt=ALT)
def near_the_path(c):
    heads = ("the easy sample", "the fair sample")
    notes = (("sample along the path,", "estimate runs tall"), ("squares drawn at random,", "estimate is fair"))
    for x0, head, (line1, line2) in zip((0.05, 5.8), heads, notes, strict=True):
        c.text((x0 + 2.5 * Q, 5.65), head)
        c.text((x0 + 2.5 * Q, 0.75), "\\strut " + line1, color="mutedtext")
        c.text((x0 + 2.5 * Q, 0.42), "\\strut " + line2, color="mutedtext")
        for x, y in PLANTS:                                         # the field and the path along its lower edge
            plant(c, x0 + x * Q, Y0 + y * Q, h=height(y), leaf=0.24 * height(y))
        for y in (Y0 - 0.1, Y0 - 0.45):
            c.segment((x0, y), (x0 + 5 * Q, y), color="mutedtext", width=1.0)
        c.text((x0 + 2.5 * Q, Y0 - 0.275), "path", color="mutedtext")

    # left: the easy sample along the path
    x0 = 0.05
    c.rounded_rect(x0, Y0, x0 + 5 * Q, Y0 + 4 * Q, 0.05, color="muted", width=0.9)
    c.spline([(x0 + 0.1 + 0.415 * k, Y0 + (0.05 if k % 2 else 0.11)) for k in range(12)], color="accent", width=1.0,
             arrow="->")
    for x, y in PLANTS:
        if y < 1:
            ring(c, x0, x, y)

    # right: the fair sample on a random grid
    x0 = 5.8
    for col, row in DRAWN:
        cell_box(c, x0, Y0, x0 + 5 * Q, Y0 + 4 * Q, 5, 4, col, row)
    grid(c, x0, Y0, x0 + 5 * Q, Y0 + 4 * Q, 5, 4)
    for x, y in PLANTS:
        if (int(x), int(y)) in DRAWN:
            ring(c, x0, x, y)
