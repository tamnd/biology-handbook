"""C1, Chapter 10, fig:kinesin-walk (03-motors-that-walk.md). A two-headed motor walks hand over hand along a thread.
The panels match the steps of mech:motor-walk. Our own drawing, not to scale."""

import numpy as np

from _c1_kit import inches
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_10 import MEMBRANE, THREAD, actin, microtubule, motor, sac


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


@figure("c1-10-kinesin-walk", size=(4.6, 1.95),
        alt="Four panels of a two-headed motor on a thread of binding sites, a load on the stalk above. Panel 1: both "
            "heads down. Panel 2: the rear head lifts and swings forward over the front head. Panel 3: the swung head "
            "binds the next site ahead. Panel 4: the new rear head lifts, ready. The load has advanced by one step "
            "from panel 1 to panel 4.")
def kinesin_walk(c):
    inches(c, 4.6, 1.95)
    y, gap, r = 0.62, 0.19, 0.075
    for k, (words, heads, up, hub) in enumerate((("both hold", (1, 2), None, 1.5), ("rear swings", (2,), (2.1, 0.3), 2.0),
                                                 ("binds ahead", (2, 3), None, 2.5), ("next one lifts", (3,), (2.2, 0.24), 2.5))):
        x0 = 0.12 + 1.125 * k

        def at(i, x0=x0):
            return x0 + gap * i
        c.rounded_rect(at(-0.45), y - 0.05, at(5.0), y + 0.05, 0.045, fill=tint(THREAD, 0.75), color=THREAD, width=0.8)
        for i in range(5):
            c.point((at(i), y), color=THREAD, r=1.3)
        top = (at(hub), y + 0.44)
        for i in heads:
            c.segment((at(i), y + 0.05 + r), top, color=THREAD, width=1.3)
            c.circle((at(i), y + 0.05 + r), r, fill=tint(THREAD, 0.4), color=THREAD, width=0.9)
        if up:
            p = (at(up[0]) - 0.13, y + 0.05 + up[1] - 0.02) if k == 1 else (at(up[0]), y + 0.05 + up[1] - 0.03)
            c.segment(p, top, color="accent", width=1.3)
            c.circle(p, r, fill=tint("accent", 0.6), color="accent", width=0.9)
        if k == 1:
            c.path(shape.spline(np.array([(at(1), y + 0.18), (at(1.2), y + 0.13), (at(1.35), y + 0.2)])), color="accent", width=0.6, dash="dashed")
            c.path(shape.spline(np.array([(at(2.1) - 0.03, y + 0.31), (at(2.6), y + 0.32), (at(2.93), y + 0.25), (at(3.05), y + 0.08)])), color="accent", width=1.0, arrow="->")
        c.segment(top, (top[0], top[1] + 0.12), color=THREAD, width=1.3)
        sac(c, (top[0], top[1] + 0.24), 0.125)
        if k == 0:
            c.text((top[0] + 0.14, top[1] + 0.26), "load", pos="right", color=MEMBRANE, gap=1.5)
        c.text((at(2.2), y - 0.1), words, pos="below", gap=1.0)
        c.text((x0 - 0.06, 1.72), str(k + 1), pos="center", color="accent")
        if k == 3:
            for u in (at(1.5), at(2.5)):
                c.segment((u, 1.45), (u, 1.62), color="muted", width=0.6)
            c.arrow((at(1.5), 1.55), (at(2.5), 1.55), color="accent", width=1.2)
            c.text((at(2.1), 1.6), "one step", pos="above", color="accent", gap=1.0)
    assert (KINESIN_STEP, MYOSIN_STEP) == (8.0, 36.0)
    c.text((2.24, 0.12), "one step: kinesin 8 nm, myosin V 36 nm", pos="center", color="mutedtext")
