"""C1, Chapter 7, fig:gurdon (01-two-cells-one-book.md). The nuclear transfer of Gurdon 1962: the egg's own nucleus is
destroyed, a nucleus from a gut cell of a feeding tadpole is pushed in, and in a few cases the egg grows into a frog.
The frog is Xenopus laevis; at least 7 in 100 gut nuclei gave a feeding tadpole (gurdon1962). The paper's own figures
are not copied. A drawing of our own, not to scale."""

import numpy as np

from bhb.figlib import FULL, figure, tint

from _c1_07 import DNA, READ, SKIN

CODE = "C1"
PANELS = 4   # the four steps of the nuclear transfer (K011)


def egg(c, p, r):
    c.circle(p, r, fill=tint(SKIN, 0.82), color=SKIN, width=1.2)


def donor_nucleus(c, p, r):
    c.circle(p, r, fill=tint(READ, 0.5), color=READ, width=1.1)


def tadpole(c, p, s, color="ink"):
    x, y = p
    c.polygon([(x - 1.6 * s, y), (x - 0.7 * s, y + 0.5 * s), (x + 0.5 * s, y + 0.4 * s),
               (x + 0.9 * s, y + 0.9 * s), (x + 0.9 * s, y - 0.9 * s), (x + 0.5 * s, y - 0.4 * s),
               (x - 0.7 * s, y - 0.5 * s)], fill=tint(color, 0.7), color=color, width=1.0)
    c.circle((x + 0.45 * s, y + 0.12 * s), 0.1 * s, color=color, width=0.8)


@figure("c1-07-gurdon", size=(4.8, 2.1), panels=4,
        alt="Four steps. A frog egg has its own nucleus destroyed by ultraviolet light. A fine pipette lifts a nucleus "
            "from a gut cell of a feeding tadpole. The nucleus is pushed into the egg. The egg divides and grows into a "
            "swimming tadpole and then an adult frog.")
def gurdon(a, b, d, e):
    # 1: ultraviolet light destroys the egg's own nucleus.
    egg(a, (0.3, -0.3), 1.6)
    for x in (-0.3, 0.3, 0.9):
        a.polyline([(x, 2.6), (x - 0.16, 2.3), (x + 0.16, 2.0), (x, 1.7)], color=READ, width=0.8)
    a.circle((0.3, -0.3), 0.45, fill=tint(DNA, 0.5), color=DNA, width=1.0)
    a.segment((-0.02, -0.62), (0.62, 0.02), color="ink", width=1.4)
    a.segment((-0.02, 0.02), (0.62, -0.62), color="ink", width=1.4)
    a.text((0.3, 2.9), "ultraviolet", pos="above", color=READ, size="footnotesize")
    a.text((0, -2.6), "egg nucleus destroyed", pos="below", size="footnotesize")

    # 2: a fine pipette lifts a nucleus from a gut cell of a feeding tadpole (its brush border shown).
    b.rounded_rect(-1.7, -1.6, 1.7, 1.0, 0.4, fill=tint("light", 0.3), color="ink", width=1.0)
    for x in np.linspace(-1.4, 1.4, 11):   # the brush border of a gut-lining cell
        b.segment((x, 1.0), (x, 1.45), color="ink", width=0.7)
    donor_nucleus(b, (-0.2, -0.4), 0.5)
    b.polygon([(1.9, 2.6), (2.25, 2.6), (0.1, -0.2), (-0.2, 0.1)], fill="white", color="ink", width=1.0)
    b.arrow((-0.1, 0.0), (1.1, 1.3), color="ink", width=0.9)
    b.text((0, -2.6), "nucleus from a gut cell", pos="below", size="footnotesize")

    # 3: that nucleus pushed into the egg.
    egg(d, (0, -0.3), 1.6)
    d.polygon([(2.3, 2.6), (2.65, 2.6), (0.5, -0.2), (0.2, 0.1)], fill="white", color="ink", width=1.0)
    donor_nucleus(d, (0.1, -0.1), 0.45)
    d.arrow((1.1, 1.0), (0.2, 0.0), color="ink", width=0.9)
    d.text((0, -2.6), "nucleus pushed in", pos="below", size="footnotesize")

    # 4: the egg divides and grows into a tadpole and then a frog.
    for dx, dy in ((-1.95, 0.0), (-1.5, 0.0), (-1.95, -0.45), (-1.5, -0.45)):
        e.circle((dx, dy - 0.0), 0.33, fill=tint(SKIN, 0.82), color=SKIN, width=0.9)
    e.arrow((-1.0, -0.2), (-0.4, -0.2), color="ink", width=0.9)
    tadpole(e, (0.3, -0.2), 0.55)
    e.arrow((1.1, -0.2), (1.7, -0.2), color="ink", width=0.9)
    frog(e, (2.3, -0.3), 0.5)
    e.text((2.3, 0.75), "frog", pos="above", color=READ, size="footnotesize")
    e.text((0.0, -2.6), "7 in 100 grew to a tadpole", pos="below", size="footnotesize")


def frog(c, p, s):
    """A small frog seen from above: body, two eyes, two splayed hind legs."""
    x, y = p
    c.polygon([(x - 0.55 * s, y - 0.2 * s), (x - 0.4 * s, y + 0.5 * s), (x, y + 0.75 * s),
               (x + 0.4 * s, y + 0.5 * s), (x + 0.55 * s, y - 0.2 * s), (x + 0.25 * s, y - 0.7 * s),
               (x - 0.25 * s, y - 0.7 * s)], fill=tint(READ, 0.6), color=READ, width=1.1)
    for ex in (-0.3, 0.3):
        c.circle((x + ex * s, y + 0.6 * s), 0.12 * s, fill="white", color=READ, width=0.8)
    for sx in (-1, 1):
        c.polyline([(x + sx * 0.45 * s, y - 0.25 * s), (x + sx * 0.95 * s, y - 0.45 * s),
                    (x + sx * 0.8 * s, y - 0.95 * s)], color=READ, width=1.0)
