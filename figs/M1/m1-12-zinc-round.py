"""M1, Chapter 12, fig:m1-12-zinc-round. One round of carbonic anhydrase: hydroxide on the zinc attacks carbon dioxide,
water takes the place of bicarbonate, and a proton goes out over two water molecules and histidine 64."""

from _m1_12 import ENZ, SUB, Mol, inch, push, wall
from bhb.figlib import BACK, figure, tint

PANELS = 3
ZN = (0.78, 0.62)


def histidine(c, p):
    c.circle(p, 0.135, fill=tint(ENZ, 0.55), color=ENZ, width=0.7)
    c.text(p, "His", pos="center", size="small")


def site(c, out=False):
    """The cleft with the zinc ion and the three histidines that hold it; out=True adds histidine 64 at the rim."""
    inch(c, 0.92)
    wall(c, [(0.02, 0.02), (0.03, 0.92), (0.14, 1.14), (0.27, 0.96), (0.32, 0.40), (0.60, 0.14), (0.98, 0.14),
             (1.24, 0.40), (1.29, 0.72), (1.46, 0.84), (1.68, 0.72), (1.70, 0.0), (0.86, -0.10)])
    for p in ((0.44, 0.44), (0.78, 0.24), (1.12, 0.44)):
        c.path([p, ZN], color=ENZ, width=1.4, layer=BACK)
        histidine(c, p)
    c.circle(ZN, 0.15, fill=tint("ink", 0.8), color="ink", width=0.8)
    c.label(ZN, r"2{+}", pos="center")
    if out:
        histidine(c, (1.48, 0.97))
        c.text((1.48, 0.70), "64", pos="center", size="small")


@figure("m1-12-zinc-round", size=(4.99, 2.3), panels=PANELS, share=True,
        alt="Three panels, each with a zinc ion held from below by three histidines in a plum cleft. One: a"
            " hydroxide on the zinc, and beside it carbon dioxide; one red arrow goes from the hydroxide to the"
            " carbon and another from a double bond to an oxygen. Two: bicarbonate leaves the zinc on one side and a"
            " water molecule comes in on the other. Three: arrows lead a proton from the water on the zinc over two"
            " water molecules to histidine 64 and on to a buffer molecule outside.")
def draw(one, two, three):
    site(one)
    one.path([(ZN[0], ZN[1] + 0.15), (ZN[0], 0.92)], color="ink", width=0.9)
    Mol(one, (0, 0), "O1:O- 0.78,1.00; H1 0.60,1.12", rings="O1-H1", b=1.0)
    Mol(one, (0, 0), "C1:C 1.24,1.32; O1 1.06,1.56; O2 1.42,1.08", rings="C1=O1 C1=O2", b=1.0, base=SUB)
    push(one, (0.85, 1.09), (1.17, 1.30), 0.06)
    push(one, (1.375, 1.22), (1.49, 1.12), 0.06)
    one.caption = "attack"

    site(two)
    two.path([(ZN[0], ZN[1] + 0.15), (ZN[0], 0.92)], color="ink", width=0.9)
    Mol(two, (0, 0), "O1 0.78,1.00; H1 0.60,1.12", rings="O1-H1", b=1.0)
    two.path([(0.835, 1.05), (1.02, 1.20)], color=SUB, width=0.9)
    Mol(two, (0, 0), "C1 1.02,1.20; O1 0.98,1.46; O2:O- 1.28,1.14", rings="C1=O1 C1-O2", b=1.0, base=SUB)
    Mol(two, (0, 0), "O1:H2O 0.26,1.52", b=1.0)
    two.arrow((0.30, 1.42), (0.50, 1.02), color="muted", width=1.0)
    two.arrow((1.30, 1.34), (1.56, 1.56), color="muted", width=1.0)
    two.caption = "exchange"

    site(three, out=True)
    three.path([(ZN[0], ZN[1] + 0.15), (ZN[0], 0.92)], color="ink", width=0.9)
    Mol(three, (0, 0), "O1 0.78,1.00; H1 0.60,1.12; H2 0.90,1.15", rings="O1-H1 O1-H2", b=1.0)
    for p in ((0.98, 1.40), (1.27, 1.33)):
        three.circle(p, 0.06, fill=tint("ink", 0.35), color="ink", width=0.7)
    for p, q in (((0.925, 1.22), (0.96, 1.32)), ((1.06, 1.40), (1.19, 1.365)), ((1.31, 1.27), (1.41, 1.11)),
                 ((1.53, 1.13), (1.53, 1.45))):
        three.path([p, q], color="ink", width=1.2, dash="dotted", arrow="->")
    three.text((1.40, 1.60), "buffer", pos="center", size="small")
    three.caption = "the proton leaves"
