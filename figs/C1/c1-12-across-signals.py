"""C1, Chapter 12, fig:across-signals. One plan, many messengers and many speeds. Five cells, each with the same four
parts marked: a signal molecule outside, a receptor in the skin, a relay inside and a response. 1, a bacterium feels
food and turns its tail motor. 2, a taste cell meets a bitter molecule at a G protein coupled receptor. 3, a rod cell
of the eye takes light as its signal through a G protein relay. 4, a liver cell meets insulin at an enzyme linked
receptor. 5, a muscle cell meets the nerve's molecule at an ion channel receptor. A drawing of our own, not to scale.

Numbers: speeds range from about a thousandth of a second (nerve to muscle) to hours (insulin)."""

import numpy as np

from bhb.figlib import figure
from bhb.figlib import tint

from _c1_12 import RECEPTOR, RELAY_INK, RESPONSE, SIGNAL, bilayer, signal_dot

CODE = "C1"


def cell(c):
    """A small cell: a rounded body with a patch of skin along the top at y = 0.8."""
    c.rounded_rect(-1.6, -2.2, 1.6, 0.8, 0.4, fill=tint("ink", 0.92), color="muted", width=1.0)
    bilayer(c, -1.5, 1.5, 0.8, h=0.6, rh=0.17)


def receptor(c, lit=True):
    c.rounded_rect(-0.22, 0.2, 0.22, 1.4, 0.12, fill=tint(RECEPTOR, 0.4), color=RECEPTOR, width=1.0)


def relay(c, y0=0.1, y1=-1.2):
    c.arrow((0.0, y0), (0.0, y1), color=RELAY_INK, width=1.1)


@figure("c1-12-across-signals", size=(5.3, 2.9), panels=5,
        alt="Five cells in a row, each marked with the same four parts: a rust-red signal outside, a plum receptor in "
            "the skin, a relay arrow inside and a response. One, a bacterium with a tail motor feels a food molecule "
            "and swims toward food. Two, a taste cell meets a bitter molecule and sends a taste signal. Three, a rod "
            "cell takes light, drawn as accent rays, and sends a sight signal. Four, a liver cell meets insulin and "
            "takes up sugar. Five, a muscle cell meets the nerve's molecule and contracts.")
def across_signals(p1, p2, p3, p4, p5):
    # 1. bacterium: food at a receptor, relay to the tail motor
    cell(p1)
    receptor(p1)
    signal_dot(p1, (0.0, 1.8), r=0.2, key=False, label="food", pos="above")
    relay(p1)
    p1.circle((0.0, -1.5), 0.35, fill=None, color=RESPONSE, width=1.2)               # the tail motor
    p1.path([(0.0, -1.85), (0.4, -2.2), (-0.2, -2.6), (0.3, -2.9)], color=RESPONSE, width=1.2)
    p1.caption = "swims to food"

    # 2. taste cell: a bitter molecule at a G protein coupled receptor
    cell(p2)
    receptor(p2)
    signal_dot(p2, (0.0, 1.8), r=0.2, key=False, label="bitter", pos="above")
    relay(p2)
    p2.text((0.0, -1.6), "taste", pos="center", color=RESPONSE, math=False)
    p2.caption = "tastes bitter"

    # 3. rod cell: light as the signal, a G protein relay
    cell(p3)
    receptor(p3)
    for dx in (-0.35, 0.0, 0.35):
        p3.segment((dx - 0.2, 2.0), (dx + 0.1, 1.5), color=SIGNAL, width=1.2)         # rays of light
    p3.text((0.0, 2.3), "light", pos="above", color=SIGNAL, math=False)
    relay(p3)
    p3.text((0.0, -1.6), "sight", pos="center", color=RESPONSE, math=False)
    p3.caption = "sees light"

    # 4. liver cell: insulin at an enzyme linked receptor
    cell(p4)
    for sx in (-0.3, 0.3):
        p4.rounded_rect(sx - 0.14, 0.2, sx + 0.14, 1.4, 0.1, fill=tint(RECEPTOR, 0.4), color=RECEPTOR, width=1.0)
    signal_dot(p4, (0.0, 1.8), r=0.2, key=False, label="insulin", pos="above")
    relay(p4)
    for q in np.linspace(-1.0, 1.0, 4):
        p4.circle((q, -1.7), 0.12, fill=tint(RESPONSE, 0.3), color=RESPONSE, width=0.9)
    p4.caption = "takes sugar"

    # 5. muscle cell: the nerve's molecule at an ion channel receptor
    cell(p5)
    for sx in (-0.28, 0.28):
        p5.rounded_rect(sx - 0.14, 0.2, sx + 0.14, 1.4, 0.1, fill=tint(RECEPTOR, 0.4), color=RECEPTOR, width=1.0)
    signal_dot(p5, (0.0, 1.8), r=0.2, key=False, label="nerve", pos="above")
    relay(p5)
    for yy in (-1.4, -1.7, -2.0):                                                     # muscle bands pull in
        p5.segment((-1.1, yy), (1.1, yy), color=RESPONSE, width=1.2)
    p5.caption = "contracts"
