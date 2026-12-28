"""C1, Chapter 9, fig:atp-molecule (01-the-common-currency.md). ATP drawn as blocks: a base (adenine) joined to a
five-sided sugar (ribose), with a chain of three round phosphate groups reaching to the right. The bond to the last
phosphate is a thick wavy line, marked as the bond the cell spends. A schematic, not to scale."""

import numpy as np

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from _c1_09 import ATP, lead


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


@figure("c1-09-atp-molecule", size=(3.75, 1.75),
        alt="A molecule drawn as three blocks in a row joined to a base. On the left are two joined rings marked"
            " adenine, joined to a five-sided sugar marked ribose. From the sugar a chain of three round phosphate"
            " groups reaches to the right. The bond to the last phosphate is drawn as a thick wavy line and"
            " marked: energy is set free here.")
def atp_molecule(c):
    inches(c, 3.75, 1.75)
    y, pale = 0.86, tint("ink", 0.9)

    def ring(at, r, n, start):
        a = np.radians(start) + np.linspace(0, 2 * np.pi, n, endpoint=False)
        return np.stack([at[0] + r * np.cos(a), at[1] + r * np.sin(a)], axis=1)
    # Adenine: a ring of six and a ring of five that share one side.
    six = ring((0.33, y + 0.12), 0.24, 6, 30)
    side = 0.24
    five = ring((0.33 + 0.24 * np.cos(np.radians(30)) + side / 2 / np.tan(np.radians(36)), y + 0.12), side / 2 / np.sin(np.radians(36)), 5, 0)
    c.segment(five[4], (1.12, y - 0.06), color="ink", width=1.1)
    for q in (six, five):
        c.polygon(q, fill=pale, color="ink", width=1.1)
    c.text((0.5, y - 0.27), "adenine", pos="below", gap=0)
    # Ribose: a ring of five.
    five = ring((1.32, y), 0.22, 5, 90)
    c.polygon(five, fill=pale, color="ink", width=1.1)
    c.text((1.32, y - 0.27), "ribose", pos="below", gap=0)
    # The three phosphates, and the bond that the cell spends.
    xs, r = (1.98, 2.5, 3.32), 0.19
    c.segment(five[4], (xs[0], y), color="ink", width=1.1)
    c.segment((xs[0], y), (xs[1], y), color="ink", width=1.1)
    x = np.linspace(xs[1] + r, xs[2] - r, 60)
    u = (x - x[0]) / (x[-1] - x[0])
    c.polyline(np.stack([x, y + 0.055 * np.sin(6 * np.pi * u)], axis=1), color=ATP, width=2.6)
    for x in xs:
        c.circle((x, y), r, fill=pale, color="ink", width=1.1)
        c.text((x, y), "P", pos="center")
    lead(c, (2.91, y + 0.36), (2.91, y + 0.09))
    lines(c, (2.91, y + 0.36), r"energy is set\\free here", pos="above", color=ATP, gap=1.0)
    for x, h in ((xs[0] - r, 0.05), (xs[2] + r, 0.05)):
        c.segment((x, y - 0.3), (x, y - 0.3 + h), color="muted", width=0.7)
    c.segment((xs[0] - r, y - 0.3), (xs[2] + r, y - 0.3), color="muted", width=0.7)
    c.text((2.65, y - 0.32), "three phosphates", pos="below", gap=0.5)
