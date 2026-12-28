"""C1, Chapter 5, fig:gorter-grendel. The 1925 experiment: the lipid of red cells, spread one molecule thick, covers
about twice the area of the cells, so the skin is two layers (gorter1925). A schematic, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_05 import CODE, HEAD, WATER  # noqa: F401

W = 4.5  # about 0.85 of the text block


def biconcave(c, centre, w, h, **kw):
    """A red blood cell seen from the side: a disc pinched thin in the middle."""
    cx, cy = centre
    top, bot = [], []
    for t in np.linspace(-1, 1, 25):
        x = w / 2 * t
        lens = np.sqrt(max(0.0, 1 - t * t))
        f = h / 2 * lens * (0.45 + 0.55 * abs(t))
        top.append((cx + x, cy + f))
        bot.append((cx + x, cy - f))
    c.path(top + bot[::-1], closed=True, **kw)


@figure("c1-05-gorter-grendel", size=(W, 1.75),
        alt="On the left a small heap of red blood cells with an arrow to a trough of water holding a thin film of "
            "lipid, pushed by a bar. On the right two squares: the lipid film is drawn twice the area of the cells, "
            "with a times two between them.")
def gorter_grendel(c):
    # a small heap of red blood cells
    for dx, dy in ((0, 0), (0.7, 0.15), (0.35, 0.55), (-0.2, 0.45), (0.9, 0.62)):
        biconcave(c, (1.2 + dx, 2.5 + dy), 1.1, 0.5, color="ink", width=1.0, fill=tint("muted", 0.55))
    c.text((1.5, 1.9), "red cells", pos="below")

    # the arrow to the Langmuir trough
    c.arrow((2.85, 2.75), (3.55, 2.75), width=1.1)

    # the trough: water with a film one molecule thick on the surface, a bar pushing it together
    x0, x1, yb, yw = 3.7, 6.3, 1.9, 3.1
    c.path([(x0, yw), (x0, yb), (x1, yb), (x1, yw)], color="ink", width=1.2)
    c.region([(x0, yb), (x1, yb), (x1, yw), (x0, yw)], color=WATER, k=0.82)
    for x in np.linspace(x0 + 0.2, 5.6, 11):            # the lipid film, heads at the surface
        c.circle((x, yw), 0.07, color=HEAD, width=0.8, fill=HEAD)
    c.path([(5.75, yw + 0.25), (5.75, yb)], color="ink", width=2.6)   # the movable bar
    c.arrow((6.25, 2.5), (5.82, 2.5), width=1.0)      # it pushes the bar to the left
    c.text((4.7, yb), "lipid film, one molecule thick", pos="below")

    # the result: two squares at one scale, the film twice the area of the cells
    sA = 1.1
    sB = sA * np.sqrt(2)
    assert round(sB ** 2 / sA ** 2, 2) == 2.0
    ax, ay = 7.3, 1.9
    c.rounded_rect(ax, ay, ax + sA, ay + sA, 0.03, color="ink", width=1.1, fill=tint("muted", 0.55))
    c.text((ax + sA / 2, ay + sA + 0.05), "cells", pos="above")
    c.text((ax + sA + 0.45, ay + sA / 2), r"\times 2", pos="center", color="accent")
    bx = ax + sA + 0.9
    c.rounded_rect(bx, ay, bx + sB, ay + sB, 0.03, color="accent", width=1.3, fill=tint(HEAD, 0.55))
    c.text((bx + sB / 2, ay + sB + 0.05), "lipid film", pos="above")
