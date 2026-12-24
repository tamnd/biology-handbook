"""F3, Chapter 14, fig:opening-plate. A cut apple browns in air; one brushed with lemon juice stays pale."""

from _f3_14 import CODE, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A plate in two halves. On the left, a cut apple left in the air turns from pale to brown over a few minutes,"
       " drawn as three slices that darken, labelled oxidation, loss of hydrogen. On the right, a second cut apple"
       " brushed with lemon juice stays pale, labelled an antioxidant takes the hit. A caption reads oxygen browns"
       " the cut apple by taking its hydrogens; an antioxidant keeps it pale by giving its own.")


@figure("f3-14-opening-plate", size=(w(1), 2.8), aspect="auto", alt=ALT)
def opening_plate(c):
    # dividing line
    c.segment((3.9, 0.5), (3.9, 2.5), color="muted", width=0.7, dash="dashed")

    # left: three slices darkening
    c.text((1.9, 2.4), "left in the air", pos="center", size="footnotesize", color="ink")
    fills = ["white", "light", "muted"]
    for i, fill in enumerate(fills):
        x = 0.9 + i * 1.0
        c.circle((x, 1.6), 0.36, color="ink", width=0.9, fill=fill)
        c.segment((x, 1.6), (x, 1.96), color="ink", width=0.7)  # the cut face
    c.arrow((0.9, 1.0), (2.9, 1.0), color="accent", width=0.8)
    c.text((1.9, 0.78), "minutes", pos="center", size="scriptsize", color="accent")
    c.text((1.9, 0.5), "oxidation, loss of hydrogen", pos="center", size="scriptsize", color="ink")

    # right: one pale slice with lemon
    c.text((5.7, 2.4), "brushed with lemon juice", pos="center", size="footnotesize", color="ink")
    c.circle((5.7, 1.6), 0.36, color="ink", width=0.9, fill="white")
    c.segment((5.7, 1.6), (5.7, 1.96), color="ink", width=0.7)
    c.text((5.7, 0.95), "stays pale", pos="center", size="scriptsize", color="accent")
    c.text((5.7, 0.5), "an antioxidant takes the hit", pos="center", size="scriptsize", color="ink")
