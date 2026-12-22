"""C1, Chapter 11, fig:tight-junction. How a tight junction shuts the gap, in the four steps of mech:seal: claudins
in the membrane, their loops grip into a strand, the strands interlock and shut the gap, and ZO-1 ties the strands to
the actin inside. A drawing of our own, not to scale.

The chapter block describes a two-part drawing (a side view and a front view); the mechanism has four numbered steps,
so this is drawn as a four-panel strip, one panel for each step (K011)."""

from _c1_11 import ACTIN, MEMBRANE, REACH, membrane_v, small_molecule

from bhb.figlib import figure, tint

CODE = "C1"

PANELS = 4


@figure("c1-11-tight-junction", size=(4.45, 2.0), panels=4,
        alt="Four numbered panels. One: claudin proteins sit in the membrane of each cell, each showing two small "
            "loops on the outside. Two: the loops of a claudin in one cell grip the loops of a claudin opposite, and "
            "the grips line up into a strand. Three: several strands interlock and the gap is shut, so a drop of "
            "tracer is stopped above. Four: inside each cell, ZO-1 ties the strands to the actin of the cortex.")
def tight_junction(one, two, three, four):
    _step(one, 1)
    _step(two, 2)
    _step(three, 3)
    _step(four, 4)
    _claudins_apart(one)
    _grip(two)
    _interlock(three)
    _anchored(four)


def _step(c, n):
    gl, _ = membrane_v(c, -1.3, -2.6, 2.6, t=0.5)
    _, gr = membrane_v(c, 1.3, -2.6, 2.6, t=0.5)
    c.label((0.0, 3.1), str(n), pos="above", color="ink")
    return gl, gr


def _loop(c, x, side):
    """A claudin in the membrane at x, with two loops poking towards the middle (side = +1 or -1)."""
    c.segment((x, 1.4), (x, -1.4), color=REACH, width=2.0)
    for y in (0.8, -0.8):
        c.curve([(x, y + 0.3), (x + side * 0.7, y), (x, y - 0.3)], color=REACH, width=1.2, smooth=True)


def _claudins_apart(c):
    _loop(c, -0.8, 1)
    _loop(c, 0.8, -1)


def _grip(c):
    for y in (1.0, 0.0, -1.0):
        c.segment((-0.8, y), (0.0, y + 0.2), color=REACH, width=1.6)
        c.segment((0.8, y), (0.0, y + 0.2), color=REACH, width=1.6)
    c.text((0.0, -3.3), r"\text{strand}", pos="below", color=REACH)


def _interlock(c):
    for i in range(4):
        yy = 1.6 - i * 0.9
        c.polyline([(-0.8, yy), (0.0, yy + 0.4), (0.8, yy)], color=REACH, width=1.4)
        c.polyline([(-0.8, yy + 0.4), (0.0, yy), (0.8, yy + 0.4)], color=REACH, width=1.4)
    c.segment((0.0, -2.2), (0.0, 2.2), color="accent", width=1.0)        # the shut line
    small_molecule(c, (1.9, 2.3), r=0.42, color="accent")               # the tracer, stopped above the seal
    c.arrow((1.9, 1.7), (1.9, 0.8), color="accent", width=0.9)
    c.text((0.0, -3.3), r"\text{shut}", pos="below", color="accent")


def _anchored(c):
    for i in range(4):
        yy = 1.6 - i * 0.9
        c.polyline([(-0.8, yy), (0.0, yy + 0.4), (0.8, yy)], color=REACH, width=1.2)
    for x, s in ((-1.8, -1), (1.8, 1)):
        c.circle((x + s * 0.0, 0.0), 0.35, fill=tint(REACH, 0.35), color=REACH)      # ZO-1
        c.segment((x, 2.2), (x, -2.2), color=ACTIN, width=2.2)                       # actin inside
    c.text((0.0, -3.3), r"\text{tied to actin}", pos="below", color=ACTIN)
