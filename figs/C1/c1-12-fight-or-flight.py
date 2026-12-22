"""C1, Chapter 12, fig:fight-or-flight. One signal, many organs. The brain sends an order to the adrenal gland on top
of a kidney; the gland pours the signal molecule into the blood, which carries it to many organs at once, and each
answers in its own way. A clock reads about one second. The body is our own schematic drawing, not to scale.

Numbers: about one second, from ev:heart-rate-timing."""

from bhb.figlib import figure
from bhb.figlib import bio
from bhb.figlib import tint

from _c1_12 import ENERGY, SIGNAL, clock, signal_dot

CODE = "C1"

# Each organ: its spot name on the body, the label of its answer, and the y to anchor the label on the right.
ANSWERS = (
    ("lung", "lungs: airways widen", 7.8),
    ("heart", "heart: beats faster", 6.7),
    ("liver", "liver: releases sugar", 5.6),
    ("large intestine", "gut: slows, loses blood", 4.3),
)


@figure("c1-12-fight-or-flight", size=(4.77, 3.4),
        alt="A schematic person seen from the front. An arrow runs from the brain down to a small adrenal gland on top "
            "of a kidney. From the gland, rust-red signal molecules spread through the blood to five labelled organs: "
            "lungs whose airways widen, a heart that beats faster, a liver that releases sugar, a gut that slows and "
            "loses blood, and leg muscles that gain blood. A clock beside the body reads about one second.")
def fight_or_flight(c):
    body = bio.person(c, at=(0.0, 0.0), level=3, long=9.0)
    spot = body.spots

    # the adrenal gland on top of the kidney
    gland = (spot["kidney"][0] + 0.2, spot["kidney"][1] + 0.5)
    c.circle(gland, 0.22, fill=tint(ENERGY, 0.35), color=ENERGY, width=1.1)
    c.text((gland[0] + 0.3, gland[1] + 0.2), "adrenal gland", pos="right", color=ENERGY, math=False)

    # the brain sends the order down to the gland
    c.arrow((spot["brain"][0], spot["brain"][1] - 0.3), (gland[0], gland[1] + 0.35),
            color="muted", width=1.0, dash="dashed")

    # the signal molecule spreads to each organ; a label of its answer on the right
    for name, text, ly in ANSWERS:
        p = spot[name]
        signal_dot(c, (p[0], p[1]), r=0.16, key=False)
        c.segment((p[0] + 0.2, p[1]), (3.6, ly), color="light", width=0.7)
        c.text((3.7, ly), text, pos="right", color="ink", math=False)

    # the leg muscles, lower down, gain blood
    leg = (-0.6, 2.4)
    signal_dot(c, leg, r=0.16, key=False)
    c.segment((leg[0] - 0.2, leg[1]), (3.6, 2.6), color="light", width=0.7)
    c.text((3.7, 2.6), "leg muscles: gain blood", pos="right", color="ink", math=False)

    clock(c, (-2.9, 7.4), r=0.7, text="about 1 s")
