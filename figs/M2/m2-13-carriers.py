"""M2, Chapter 13, fig:m2-13-carriers. Alanine and glutamine carry nitrogen from the muscle to the liver."""

from _m2_13 import bar, bend, card, inch, nitro
from _m2_map import coin
from bhb.figlib import BACK, figure, tint

M, B, L = 0.86, 2.62, 4.38       # the middles of the three rooms


@figure(
    "m2-13-carriers",
    size=(5.35, 3.55),
    alt=(
        "Three rooms: muscle, blood and liver. In the muscle, glucose becomes pyruvate, which takes a full disc from"
        " glutamate and becomes alanine. Glutamate takes one more disc, with ATP that becomes ADP, and becomes glutamine,"
        " a bar with two discs. Both bars cross the blood. In the liver the discs come off and run to a box called urea."
        " Alanine becomes pyruvate and then glucose, which goes back to the muscle."
    ))
def carriers(c):
    inch(c)
    top, low = 3.0, 0.0
    c.rounded_rect(0.0, low, 1.74, top, 0.1, fill="#F7ECE8", color="#C7A79B", width=0.9, layer=BACK)
    c.path([(1.98, low), (3.26, low), (3.26, top), (1.98, top)], closed=True, color=None, fill=tint("membrane", 0.86), layer=BACK)
    for x in (1.98, 3.26):
        c.segment((x, low), (x, top), color="membrane", width=1.4)
    c.rounded_rect(3.5, low, 5.24, top, 0.1, fill="#F3EDE1", color="#C2AE86", width=0.9, layer=BACK)
    for x, w in ((M, "muscle"), (B, "blood"), (L, "liver")):
        c.text((x, top + 0.14), r"\textbf{" + w + "}")
    # glucose, along the top: from the liver back to the muscle
    y = 2.62
    bar(c, M - 0.26, y, 6)
    bar(c, L - 0.26, y, 6)
    c.text((M, y + 0.2), "glucose")
    c.text((L, y + 0.2), "glucose")
    c.arrow((L - 0.42, y), (M + 0.42, y), width=1.1)
    # pyruvate, alanine
    ya, yp = 1.42, 2.02
    for x in (M, L):
        bar(c, x - 0.1, yp, 3)
    c.text((M - 0.24, yp), "pyruvate", pos="left", gap=0)
    c.text((L + 0.24, yp), "pyruvate", pos="right", gap=0)
    c.arrow((M, y - 0.12), (M, yp + 0.12), width=1.1)
    c.arrow((L, yp + 0.12), (L, y - 0.12), width=1.1)
    bar(c, M - 0.1, ya, 3, 1)
    bar(c, B - 0.18, ya, 3, 1)
    bar(c, L - 0.1, ya, 3)
    nitro(c, (L + 0.62, ya))
    c.arrow((M, yp - 0.12), (M, ya + 0.12), width=1.1)
    c.arrow((L, ya + 0.12), (L, yp - 0.12), width=1.1)
    nitro(c, (M + 0.62, yp - 0.12))
    bend(c, (M + 0.56, yp - 0.24), (M + 0.08, yp - 0.33), -0.09, width=1.0)
    c.text((M - 0.24, ya), "alanine", pos="left", gap=0)
    c.text((B, ya + 0.2), "alanine")
    c.arrow((M + 0.42, ya), (B - 0.34, ya), width=1.1)
    c.arrow((B + 0.38, ya), (L - 0.26, ya), width=1.1)
    c.arrow((L + 0.2, ya), (L + 0.48, ya), width=1.1)
    # glutamate, glutamine
    yg, yq = 0.97, 0.33
    bar(c, M - 0.32, yg, 5, 1)
    c.text((M - 0.06, yg + 0.2), "glutamate")
    bar(c, M - 0.36, yq, 5, 2)
    c.text((M - 0.02, yq - 0.2), "glutamine")
    c.arrow((M - 0.12, yg - 0.12), (M - 0.12, yq + 0.13), width=1.1)
    nitro(c, (M - 0.6, (yg + yq) / 2))
    c.arrow((M - 0.48, (yg + yq) / 2), (M - 0.18, (yg + yq) / 2), width=1.0)
    coin(c, (M + 0.26, yg - 0.21), word="right")
    coin(c, (M + 0.26, yq + 0.22), n=2, word="right")
    bend(c, (M + 0.15, yg - 0.21), (M + 0.15, yq + 0.22), -0.09, width=1.0)
    bar(c, B - 0.36, yq, 5, 2)
    c.text((B, yq - 0.2), "glutamine")
    c.arrow((M + 0.56, yq), (B - 0.46, yq), width=1.1)
    c.arrow((B + 0.5, yq), (L - 0.72, yq), width=1.1)
    # the box of urea
    nitro(c, (L - 0.58, yq + 0.09))
    nitro(c, (L - 0.58, yq - 0.09))
    card(c, L - 0.08, yq - 0.2, L + 0.74, yq + 0.2, fill="white", color="series4", width=1.2)
    c.text((L + 0.33, yq), "urea")
    c.arrow((L - 0.44, yq), (L - 0.12, yq), width=1.1)
    c.arrow((L + 0.62, ya - 0.13), (L + 0.62, yq + 0.24), width=1.1)
