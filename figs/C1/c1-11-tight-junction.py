"""C1, Chapter 11, fig:tight-junction. How a tight junction shuts the gap, in the four steps of mech:seal: claudins
in the membrane, their loops grip into a strand, the strands interlock and shut the gap, and ZO-1 ties the strands to
the actin inside. A drawing of our own, not to scale.

The chapter block describes a two-part drawing (a side view and a front view); the mechanism has four numbered steps,
so this is drawn as a four-panel strip, one panel for each step (K011)."""


import numpy as np

from _c1_kit import inches
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape
from _c1_11 import ACTIN, CELL, PORE, REACH, box, lead, skin_v

CODE = "C1"

PANELS = 4          # one step of the picture for each step of the mechanism


def claudin(c, x, y, way, reach=0.13):
    """A claudin: a body that crosses the membrane at `x`, and two small loops on the outer side."""
    c.rounded_rect(x - 0.05, y - 0.055, x + 0.05, y + 0.055, 0.03, fill=tint(REACH, 0.4), color=REACH, width=0.9)
    t = np.linspace(0, np.pi, 14)
    for u in (-0.027, 0.027):
        c.polyline(np.stack([x + way * (0.05 + (reach - 0.05) * np.sin(t)), y + u - 0.024 * np.cos(t)], axis=1), color=REACH, width=1.2)


@figure("c1-11-tight-junction", size=(4.5, 2.2), alt="Four numbered panels. One: claudin proteins sit in the membrane of each cell, each showing two small "
            "loops on the outside. Two: the loops of a claudin in one cell grip the loops of a claudin opposite, and "
            "the grips line up into a strand. Three: several strands interlock and the gap is shut, so a drop of "
            "tracer is stopped above. Four: inside each cell, ZO-1 ties the strands to the actin of the cortex.")
def tight_junction(c):
    inches(c, 4.5, 2.2)
    y0, y1 = 0.4, 1.62
    for k, (words, d) in enumerate((("claudins", 0.2), ("a strand", 0.13), ("shut", 0.13), ("tied to actin", 0.13))):
        x = 0.55 + 1.09 * k
        for way in (-1, 1):
            box(c, x + way * d, y0, x + way * 0.46, y1, fill=CELL, color=None)
            skin_v(c, x + way * d, y0, y1)
        rows = (0.65, 1.0, 1.35) if k == 0 else (0.86, 0.99, 1.12) if k == 1 else (0.6, 0.73, 0.86, 0.99, 1.12, 1.25, 1.38)
        for y in rows:
            for way in (-1, 1):
                claudin(c, x + way * d, y, -way, 0.13)
        if k >= 2:
            c.polygon(shape.place(shape.blob(0.055, 0.055), (x, 1.76)), fill=tint(PORE, 0.3), color=PORE, width=0.9)
        if k == 2:
            c.arrow((x, 1.69), (x, 1.5), color="accent", width=1.1)
            c.segment((x - 0.09, 1.47), (x + 0.09, 1.47), color="accent", width=2.0)
        if k == 3:
            for way in (-1, 1):
                for u in (0.33, 0.37, 0.41):
                    c.segment((x + way * u, y0 + 0.06), (x + way * u, y1 - 0.06), color=ACTIN, width=1.2)
                for y in (0.73, 0.99, 1.25):
                    c.polygon(shape.place(shape.blob(0.07, 0.04), (x + way * 0.25, y)), fill=tint("accent", 0.5), color="accent", width=0.9)
        c.text((x - 0.46, 1.95), str(k + 1), pos="right", color="accent", gap=0)
        c.text((x, 0.33), words, pos="below", gap=0)
    lead(c, (3.72, 1.92), (3.58, 1.28))
    c.text((3.72, 1.92), "ZO-1", pos="above", color="accent", gap=0.5)
    lead(c, (4.22, 1.85), (4.18, 1.5))
    c.text((4.22, 1.92), "actin", pos="center", color=ACTIN)
    c.text((2.86, 1.95), "tracer", pos="center", color=PORE)
