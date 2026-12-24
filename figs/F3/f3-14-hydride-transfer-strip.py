"""F3, Chapter 14, fig:hydride-transfer-strip. The hydride transfer of alcohol dehydrogenase, start and product."""

from _f3_14 import CODE, double_bond, hexagon, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A strip of two frames joined by a reaction arrow. Frame one, the start: a carbon carrying an O H and an H,"
       " labelled the alcohol, with a curved arrow from the carbon-to-hydrogen bond across to a flat six-membered"
       " ring with a plus charge, labelled N A D plus. Frame two, the product: the carbon now double-bonded to"
       " oxygen, labelled the aldehyde, oxidised, and the ring now carrying an H, labelled N A D H, reduced.")


@figure("f3-14-hydride-transfer-strip", size=(w(1), 2.3), aspect="auto", alt=ALT)
def hydride_transfer_strip(c):
    # frame one: start
    c.text((1.4, 2.1), "start", pos="center", size="scriptsize", color="mutedtext")
    ax, ay = 0.8, 1.2
    c.label((ax, ay), r"\mathrm{C}", pos="center", size="small", color="ink")
    c.label((ax, ay + 0.42), r"\mathrm{OH}", pos="center", size="scriptsize", color="ink")
    c.segment((ax, ay + 0.14), (ax, ay + 0.28), color="ink", width=0.8)
    c.label((ax, ay - 0.4), r"\mathrm{H}", pos="center", size="scriptsize", color="accent")
    c.segment((ax, ay - 0.14), (ax, ay - 0.28), color="ink", width=0.8)
    c.text((ax, ay - 0.68), "the alcohol", pos="center", size="scriptsize", color="mutedtext")
    rx, ry, r = 2.2, 1.2, 0.34
    p = hexagon(c, rx, ry, r, color="ink", width=0.9)
    c.label((rx, ry), r"\mathrm{N^+}", pos="center", size="scriptsize", color="accent")
    acc = p[4]
    push(c, (ax + 0.08, ay - 0.3), (1.5, ay + 0.2), (acc[0] - 0.08, acc[1] - 0.04), color="accent", width=0.8)
    c.text((rx, ry - 0.7), r"NAD$^+$", pos="center", size="scriptsize", color="ink")

    # reaction arrow
    c.arrow((2.95, 1.2), (3.65, 1.2), color="ink", width=0.9)

    # frame two: product
    c.text((5.0, 2.1), "product", pos="center", size="scriptsize", color="mutedtext")
    bx, by = 4.3, 1.2
    c.label((bx, by), r"\mathrm{C}", pos="center", size="small", color="ink")
    double_bond(c, (bx, by + 0.14), (bx, by + 0.42), offset=0.035, color="ink", width=0.8)
    c.label((bx, by + 0.54), r"\mathrm{O}", pos="center", size="scriptsize", color="ink")
    c.text((bx, by - 0.68), "the aldehyde, oxidised", pos="center", size="scriptsize", color="mutedtext")
    rx2, ry2 = 5.7, 1.2
    p2 = hexagon(c, rx2, ry2, r, color="ink", width=0.9)
    c.label((rx2, ry2), r"\mathrm{N}", pos="center", size="scriptsize", color="ink")
    acc2 = p2[4]
    c.label((acc2[0] - 0.02, acc2[1] - 0.24), r"\mathrm{H}", pos="center", size="scriptsize", color="accent")
    c.segment((acc2[0], acc2[1]), (acc2[0], acc2[1] - 0.12), color="accent", width=0.8)
    c.text((rx2, ry2 - 0.7), "NADH, reduced", pos="center", size="scriptsize", color="ink")
