"""C1, Chapter 12, fig:three-receptors. Three kinds of receptor in the skin, side by side. Left, an ion channel
receptor: the signal binds and a central pore opens, so charged particles flow through. Middle, a G protein coupled
receptor: a seven-helix bundle whose three-part G protein splits and one part slides away. Right, an enzyme linked
receptor: two copies come together when the signal binds and their inner ends gain phosphate tags. Each turns a
molecule outside into an action inside, and they differ in speed. A drawing of our own, not to scale."""

from bhb.figlib import figure
from bhb.figlib import tint

from _c1_12 import (ENZYME, GPROTEIN, RECEPTOR, RESPONSE, bilayer, gprotein,
                    phosphate_tag, seven_helix, signal_dot)

CODE = "C1"


def patch(c):
    bilayer(c, -2.4, 2.4, 0.0, h=1.1)
    c.text((-2.5, 1.35), "outside", pos="left", color="muted")
    c.text((-2.5, -1.35), "inside", pos="left", color="muted")


@figure("c1-12-three-receptors", size=(5.1, 2.8), panels=3,
        alt="Three receptors in the skin, each with a rust-red signal molecule outside. Left, an ion channel "
            "receptor: two plum walls with a central pore that has opened, and orange charged particles marked plus "
            "flow down through it; it acts in about a thousandth of a second. Middle, a G protein coupled receptor: a "
            "seven-helix bundle whose three-part green G protein has split, one part sliding away; it acts in seconds. "
            "Right, an enzyme linked receptor: two copies have come together and their inner ends carry phosphate "
            "tags; it acts in minutes to hours.")
def three_receptors(p1, p2, p3):
    # 1. ion channel receptor: a pore opens, charged particles flow through
    patch(p1)
    for sx in (-0.45, 0.45):
        p1.rounded_rect(sx - 0.22, -1.0, sx + 0.22, 1.0, 0.12, fill=tint(RECEPTOR, 0.4),
                        color=RECEPTOR, width=1.1)
    signal_dot(p1, (0.0, 1.25), r=0.24, key=False)
    for yy in (0.6, 0.0, -0.6, -1.3):
        p1.circle((0.0, yy), 0.13, fill=tint(RESPONSE, 0.3), color=RESPONSE, width=1.0)
        p1.label((0.0, yy), r"+", pos="center", color=RESPONSE, size="footnotesize")
    p1.arrow((0.0, 0.9), (0.0, -1.7), color=RESPONSE, width=0.8)
    p1.caption = "ion channel: about 0.001 s"

    # 2. G protein coupled receptor: the G protein splits and one part slides away
    patch(p2)
    seven_helix(p2, 0.0, 0.0, h=2.0, color=RECEPTOR, lit=True)
    signal_dot(p2, (0.0, 0.95), r=0.24, key=False)
    gprotein(p2, (0.3, -1.5), split=True, slide=1.7)
    p2.caption = "G protein coupled: seconds"

    # 3. enzyme linked receptor: two copies pair, their inner ends gain phosphate tags
    patch(p3)
    for sx in (-0.8, 0.8):
        p3.rounded_rect(sx - 0.18, -1.0, sx + 0.18, 1.0, 0.1, fill=tint(RECEPTOR, 0.4),
                        color=RECEPTOR, width=1.1)
        phosphate_tag(p3, (sx, -1.5), r=0.18)
    signal_dot(p3, (0.0, 1.0), r=0.24, key=False)
    p3.arrow((-0.45, 0.6), (-0.1, 0.4), color=RECEPTOR, width=0.8)   # the two copies come together
    p3.arrow((0.45, 0.6), (0.1, 0.4), color=RECEPTOR, width=0.8)
    p3.caption = "enzyme linked: minutes to hours"
