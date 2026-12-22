"""C1, Chapter 11, fig:basement-membrane. A cell anchored to the basement membrane: integrins tied to actin, and a
hemidesmosome tied to keratin, both gripping the woven mat below. One drawn unit is one nanometre, so the mat is to
scale. A drawing of our own.

Number [yurchenco2011]: the basement membrane is 50 nm to 100 nm thick."""

from _c1_11 import ACTIN, KERATIN, MATRIX, MEMBRANE, REACH, wobble_net

from bhb.figlib import figure, tint

CODE = "C1"

THIN, THICK = 50, 100      # the basement membrane is 50 nm to 100 nm thick [yurchenco2011]
assert THIN == 50 and THICK == 100


@figure("c1-11-basement-membrane", size=(4.45, 3.1), aspect="equal",
        alt="A cell sits on a thin mat drawn as two woven nets, one labelled collagen IV and one laminin. From the "
            "base of the cell, proteins cross the membrane: on the left a pair of integrins grip the laminin net "
            "outside and tie to a bundle of actin inside; on the right a cluster, the hemidesmosome, ties inside to a "
            "plaque and a keratin cable. A double arrow on the right marks the mat as 50 to 100 nanometres thick.")
def basement_membrane(c):
    x0, x1 = -34, 34
    # the mat: two woven nets, collagen IV (solid) and laminin (dashed), same matrix colour
    c.polygon([(x0, 0), (x1, 0), (x1, THICK), (x0, THICK)], fill=tint(MATRIX, 0.82), color=None)
    wobble_net(c, x0, x1, 4, THICK - 4, color=MATRIX, n=3, seed=3, width=1.0)
    for y in (18, 54, 90):
        c.polyline([(x0, y), (x1, y)], color=MATRIX, width=0.8, dash="dashed")
    c.text((x0 + 1, 96), r"\text{collagen IV}", pos="right", color=MATRIX, halo=True)
    c.text((x0 + 1, 10), r"\text{laminin}", pos="right", color=MATRIX, halo=True)
    # the cell above the mat
    c.rounded_rect(x0 + 2, THICK + 4, x1 - 2, THICK + 70, 3.0, fill=tint(MEMBRANE, 0.85), color=MEMBRANE, width=1.1)
    base = THICK + 4
    # left: a pair of integrins gripping the laminin net, tied to actin inside
    for ix in (-20, -14):
        c.segment((ix, THICK - 14), (ix, base + 14), color=REACH, width=2.0)     # the integrin bolt
        c.circle((ix, THICK - 14), 1.6, fill=tint(REACH, 0.4), color=REACH)       # its grip on the mat
    c.curve([(-26, base + 16), (-14, base + 12), (-8, base + 16)], color=ACTIN, width=2.6, smooth=True)
    c.text((-17, base + 24), r"\text{actin}", pos="above", color=ACTIN)
    c.text((x0 + 1, THICK - 22), r"\text{integrins}", pos="right", color=REACH, halo=True)
    # right: a hemidesmosome tied to a plaque and a keratin cable
    for ix in (12, 16, 20):
        c.segment((ix, THICK - 14), (ix, base + 6), color=REACH, width=2.0)
        c.circle((ix, THICK - 14), 1.6, fill=tint(REACH, 0.4), color=REACH)
    c.segment((10, base + 6), (22, base + 6), color=KERATIN, width=3.0)           # the plaque
    c.curve([(16, base + 6), (24, base + 26), (12, base + 40)], color=KERATIN, width=2.4, smooth=True)
    c.text((16, base + 44), r"\text{keratin}", pos="above", color=KERATIN)
    c.text((x1 - 1, THICK - 44), r"\text{hemidesmosome}", pos="left", color=REACH, halo=True)
    # the ruler of the mat thickness
    c.segment((x1 + 3, 0), (x1 + 3, THICK), color="accent", width=0.8)
    for v in (0, THIN, THICK):
        c.segment((x1 + 2, v), (x1 + 4, v), color="accent", width=0.8)
    c.label((x1 + 5, THIN), r"50\text{ to }100\ \mathrm{nm}", pos="right", color="accent")
