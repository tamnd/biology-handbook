"""C1, Chapter 9, fig:atp-molecule (01-the-common-currency.md). ATP drawn as blocks: a base (adenine) joined to a
five-sided sugar (ribose), with a chain of three round phosphate groups reaching to the right. The bond to the last
phosphate is a thick wavy line, marked as the bond the cell spends. A schematic, not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_09 import ATP

CODE = "C1"


def ring(c, cx, cy, r, n, start):
    """A regular n-sided ring (adenine as six sides, ribose as five)."""
    a = np.radians(start) + np.linspace(0, 2 * np.pi, n, endpoint=False)
    c.polygon(np.stack([cx + r * np.cos(a), cy + r * np.sin(a)], axis=1),
              fill=tint("ink", 0.92), color="ink", width=1.2)


def wavy(p, q, amp=0.1, waves=5, n=60):
    p, q = np.asarray(p, float), np.asarray(q, float)
    d = q - p
    length = np.hypot(*d)
    u = d / length
    nrm = np.array([-u[1], u[0]])
    t = np.linspace(0, 1, n)
    return p + np.outer(t, d) + np.outer(amp * np.sin(waves * np.pi * t), nrm)


@figure("c1-09-atp-molecule", size=(3.7, 1.9),
        alt="A molecule drawn as blocks. On the left a six-sided ring marked adenine is joined to a five-sided sugar "
            "marked ribose. From the sugar a chain of three round phosphate groups reaches to the right. The bond to "
            "the last phosphate is a thick wavy line, marked: energy is set free here.")
def atp_molecule(c):
    ring(c, 0.0, 0.0, 0.5, 6, 30)
    c.text((0.0, 0.0), "adenine", pos="center")
    c.segment((0.5, 0.0), (1.1, 0.0), color="ink", width=1.0)
    ring(c, 1.55, 0.0, 0.45, 5, 90)
    c.text((1.55, 0.0), "ribose", pos="center")
    xs = (2.55, 3.35, 4.15)
    for i, x in enumerate(xs):
        c.circle((x, 0.0), 0.3, fill=tint("ink", 0.85), color="ink", width=1.1)
        c.text((x, 0.0), "P", pos="center")
    c.segment((2.0, 0.0), (2.25, 0.0), color="ink", width=1.0)
    c.segment((2.85, 0.0), (3.05, 0.0), color="ink", width=1.0)
    c.path(wavy((3.65, 0.0), (3.85, 0.0)), color=ATP, width=2.6)
    c.text((3.75, 0.52), "energy is set", pos="above", color=ATP)
    c.text((3.75, 0.30), "free here", pos="above", color=ATP)
    c.text((3.35, -0.5), "three phosphates", pos="below")
