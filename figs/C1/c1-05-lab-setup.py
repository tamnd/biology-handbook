"""C1, Chapter 5, fig:lab-setup. The set-up of the beetroot practical in three parts: cut equal cores from a
beetroot, stand one in each water bath from 20 to 70 degrees, then read the colour of the water the same way each
time.

A schematic of equipment, not to scale and with no scientific scale bar. The rust accent marks the one fairness
control that the drawing can show, the equal core length of about 2 cm."""

import numpy as np  # noqa: F401

from bhb.figlib import figure, tint

from _c1_05 import CODE, WATER  # noqa: F401

ACCENT = "accent"
BEET = "signal"            # the betalain red of beetroot and of the water it stains
W = 5.0                    # about 0.95 of the text block (0.95 x 5.3 in)


def core(c, x0, y0, x1, y1):
    """A small cut cylinder of beetroot, stained through."""
    c.rounded_rect(x0, y0, x1, y1, 0.12, color=BEET, width=1.0, fill=tint(BEET, 0.55))


@figure("c1-05-lab-setup", size=(W, 2.6),
        alt="Three parts. On the left a beetroot with a cork borer and a pile of equal cut cylinders, with a ruler "
            "setting them to one length of about 2 cm. In the middle six numbered tubes in a rack, each standing in a "
            "water bath at a marked temperature from 20 to 70 degrees. On the right a tube of pink water held in "
            "front of a phone, with white card behind and a lamp.")
def lab_setup(c):
    temps = [20, 30, 40, 50, 60, 70]
    core_cm = 2
    assert temps == [20, 30, 40, 50, 60, 70]
    assert core_cm == 2

    # part 1: the beetroot, the cork borer, the cut cores and the ruler
    c.circle((2.0, 6.0), 0.95, color=BEET, width=1.1, fill=tint(BEET, 0.5))
    c.polygon([(1.6, 5.2), (2.4, 5.2), (2.0, 4.4)], color=BEET, width=1.0, fill=tint(BEET, 0.5))  # the root
    c.segment((1.9, 7.2), (1.9, 5.6), color="ink", width=1.0)        # the cork borer
    c.segment((2.1, 7.2), (2.1, 5.6), color="ink", width=1.0)
    for i in range(3):                                              # a pile of equal cut cores
        core(c, 0.5 + 0.55 * i, 3.9, 0.85 + 0.55 * i, 4.8)
    c.segment((0.7, 2.7), (3.5, 2.7), color="muted", width=1.2)      # the ruler
    for t in np.linspace(0.7, 3.5, 8):
        c.segment((t, 2.7), (t, 2.85), color="muted", width=0.7)
    core(c, 1.3, 2.75, 2.7, 3.2)
    c.brace((1.3, 3.3), (2.7, 3.3), "about 2 cm", color=ACCENT, math=False)
    c.text((2.1, 2.1), "equal cores")

    # part 2: six tubes, each in a water bath at its own temperature
    x0 = 5.6
    for i, t in enumerate(temps):
        bx = x0 + 0.82 * i
        c.rounded_rect(bx, 3.4, bx + 0.6, 5.0, 0.08, color=WATER, width=0.9, fill=tint(WATER, 0.65))
        c.rounded_rect(bx + 0.18, 3.6, bx + 0.42, 5.3, 0.1, color="ink", width=0.9, fill=tint(BEET, 0.55))
        c.label((bx + 0.3, 3.3), f"{t}", pos="below", math=False, size="small")
    c.label((x0 + 0.82 * 2.5, 2.75), "°C", pos="below", math=False, size="small")
    c.text((x0 + 0.82 * 2.5, 2.1), "one bath each")

    # part 3: read the colour the same way each time, tube before a phone with card and a lamp
    c.rounded_rect(11.3, 3.2, 12.9, 5.4, 0.05, color="muted", width=0.9, fill=tint("muted", 0.8))  # white card
    c.rounded_rect(11.75, 3.5, 12.05, 5.1, 0.1, color="ink", width=0.9, fill=tint(BEET, 0.5))        # the tube
    c.rounded_rect(13.3, 3.3, 14.2, 5.3, 0.12, color="ink", width=1.1)                               # the phone
    c.circle((13.75, 5.0), 0.1, color="ink", width=0.8)                                              # its lens
    c.circle((12.3, 6.3), 0.3, color="ink", width=1.0)                                               # the lamp
    for ang in range(0, 360, 45):
        d = np.array([np.cos(np.radians(ang)), np.sin(np.radians(ang))])
        c.segment((12.3, 6.3) + 0.38 * d, (12.3, 6.3) + 0.55 * d, color="ink", width=0.8)
    c.text((12.7, 2.1), "read the colour")
