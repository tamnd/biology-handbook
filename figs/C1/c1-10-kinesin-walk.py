"""C1, Chapter 10, fig:kinesin-walk (03-motors-that-walk.md). A two-headed motor walks hand over hand along a thread.
The panels match the steps of mech:motor-walk. Our own drawing, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_10 import THREAD

CODE = "C1"

KINESIN_STEP, MYOSIN_STEP = 8.0, 36.0   # a kinesin step on a microtubule; a myosin V step on actin, in nm
SITES = np.arange(0, 41, 8)             # the binding sites along the thread, one step apart
RH = 2.6                                 # the radius of a head
PANELS = 4                               # one panel for each step of mech:motor-walk


def thread(c):
    """A row of regular binding sites along a thread."""
    c.segment((-2, 0), (42, 0), color=THREAD, width=1.4)
    for x in SITES:
        c.circle((x, 0), 1.0, fill=tint(THREAD, 0.5), color=THREAD, width=0.6)


def head(c, x, y, lifted=False):
    col = "accent" if lifted else THREAD
    c.circle((x, y), RH, fill=tint(col, 0.5), color=col, width=1.0)
    return np.array([x, y])


def load_and_stalk(c, lx, h1, h2):
    """A load on the stalk above the two heads, joined to each head."""
    neck = np.array([lx, 9.0])
    c.segment(h1, neck, color=THREAD, width=1.0)
    c.segment(h2, neck, color=THREAD, width=1.0)
    c.segment(neck, (lx, 12.0), color=THREAD, width=1.0)
    c.circle((lx, 14.5), 2.6, fill=tint("muted", 0.6), color="muted", width=1.0)
    c.text((lx, 14.5), "load", pos="center", color="muted")


@figure("c1-10-kinesin-walk", size=(4.2, 2.05), panels=4, cols=4,
        alt="Four panels of a two-headed motor on a thread of binding sites, a load on the stalk above. Panel 1: both "
            "heads down. Panel 2: the rear head lifts and swings forward over the front head. Panel 3: the swung head "
            "binds the next site ahead. Panel 4: the new rear head lifts, ready. The load has advanced by one step "
            "from panel 1 to panel 4.")
def kinesin_walk(p1, p2, p3, p4):
    assert (KINESIN_STEP, MYOSIN_STEP) == (8.0, 36.0)
    # panel 1: both heads bound, two sites apart
    thread(p1)
    h = head(p1, 8, RH), head(p1, 16, RH)
    load_and_stalk(p1, 12, *h)
    p1.caption = "both hold"
    # panel 2: the rear head lifts and swings forward over the front head
    thread(p2)
    hf = head(p2, 16, RH)
    hr = head(p2, 17, 8.0, lifted=True)
    p2.arrow((9, 6.5), (16, 9.0), color="accent", width=0.9, at=0.5)
    load_and_stalk(p2, 14, hf, hr)
    p2.caption = "rear swings over"
    # panel 3: the swung head binds the next site ahead
    thread(p3)
    h = head(p3, 16, RH), head(p3, 24, RH)
    load_and_stalk(p3, 20, *h)
    p3.caption = "binds ahead"
    # panel 4: the new rear head lifts, ready for the next step; the load has advanced one step
    thread(p4)
    hf = head(p4, 24, RH)
    hr = head(p4, 16, 8.0, lifted=True)
    load_and_stalk(p4, 20, hf, hr)
    p4.arrow((12, -3.5), (20, -3.5), color="accent", width=1.0, both=False)
    p4.label((16, -3.5), r"8\ \mathrm{nm}", pos="below", color="accent")
    p4.text((16, -6.6), "kinesin", pos="below", color="accent", size="footnotesize")
    p4.caption = "one step"
    # the two step sizes, labelled: kinesin on a microtubule, myosin V on actin
    p1.text((20, -5.0), "myosin V 36 nm", pos="below", color=THREAD, size="footnotesize")
