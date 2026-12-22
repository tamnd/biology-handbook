"""Shared helpers for the figures of C1, chapter 12, How cells talk. The drawings are schematic and our own, not to
scale. One colour keeps one meaning across the whole chapter, and no part is shown by its colour alone: each one has a
label, a shape or a mark too.

The parts of a cell signal and their colours:
    signal molecule (the ligand, the first messenger): the rust-red accent, so the eye follows the message;
    the membrane (the skin): the brown of lipids;
    the receptor: the plum of proteins;
    the G protein: green;
    the enzymes (adenylyl cyclase, the kinase, the phosphodiesterase, the phosphatase): olive;
    the second messenger (cyclic AMP, calcium): the teal of a small molecule that spreads;
    ATP, GTP, GDP and the phosphate tags (energy): dark red;
    the response (the channel, the beat, the released sugar): orange.
The signal molecule always stays outside the cell: no accent dot is ever drawn inside a cell.
"""

import numpy as np

from bhb.figlib import tint

# One colour, one meaning, through the whole chapter.
SIGNAL = "accent"       # the signal molecule, the ligand, the first messenger
SKIN = "membrane"       # the cell membrane, the skin
RECEPTOR = "protein"    # the receptor protein in the skin
GPROTEIN = "plastid"    # the three-part G protein
ENZYME = "wall"         # adenylyl cyclase, the kinase, the phosphodiesterase, the phosphatase
MESSENGER = "water"     # the second messenger: cyclic AMP and calcium
ENERGY = "energy"       # ATP, GTP, GDP and the phosphate tags
RESPONSE = "rna"        # the response: the channel, the beat, the released sugar
RELAY_INK = "ink"       # the relay arrows, a change handed on, drawn neutral


def bilayer(c, x0, x1, y, h=1.8, rh=0.32):
    """A horizontal lipid bilayer centred on y, from x0 to x1, total thickness h. Two rows of heads with their tails
    to the middle. Gives back the lower and the upper edge of the oily middle."""
    s = 2 * rh + 0.05
    n = max(2, int((x1 - x0) / s))
    xs = np.linspace(x0 + rh, x1 - rh, n)
    t = h / 2 - rh
    for x in xs:
        c.circle((x, y + t), rh, fill=tint(SKIN, 0.45), color=SKIN, width=0.7)
        c.segment((x, y + t - rh), (x, y + 0.02), color=SKIN, width=0.7)
        c.circle((x, y - t), rh, fill=tint(SKIN, 0.45), color=SKIN, width=0.7)
        c.segment((x, y - t + rh), (x, y - 0.02), color=SKIN, width=0.7)
    return y - t, y + t


def signal_dot(c, p, r=0.42, key=True, label=None, pos="above"):
    """The signal molecule: an accent dot with a short key tooth, so it reads apart from the colour. Draw it only
    outside the cell."""
    p = np.asarray(p, float)
    c.circle(p, r, fill=tint(SIGNAL, 0.25), color=SIGNAL, width=1.1)
    if key:
        c.segment((p[0], p[1] - r), (p[0], p[1] - r - 0.26), color=SIGNAL, width=1.6)
        c.segment((p[0] - 0.16, p[1] - r - 0.26), (p[0] + 0.16, p[1] - r - 0.26), color=SIGNAL, width=1.6)
    if label:
        c.text((p[0], p[1] + r + 0.18), label, pos=pos, color=SIGNAL)


def signal_dots(c, pts, r=0.2):
    """A cloud of signal molecules, each a small accent dot with a key tooth."""
    for p in pts:
        signal_dot(c, p, r=r, key=True)


def seven_helix(c, x, y, h=2.0, color=RECEPTOR, lit=False, pocket=True):
    """A seven-helix bundle crossing the membrane at x, centred on y, total height h. The seven rods are drawn as a
    row of thin capsules, so the eye counts seven. pocket=True leaves a dip at the top for the signal molecule.
    lit=True marks a shape change with a small arrow at the inner foot, where the G protein docks. Gives back the x
    of the inner foot."""
    w = 0.2
    gap = 0.14
    n = 7
    span = n * w + (n - 1) * gap
    x0 = x - span / 2
    for i in range(n):
        cx = x0 + i * (w + gap) + w / 2
        top = y + h / 2 - (0.28 if pocket and i in (3, 4) else 0.0)   # a dip in the middle rods: the pocket
        c.rounded_rect(cx - w / 2, y - h / 2, cx + w / 2, top, w / 2,
                       fill=tint(color, 0.4), color=color, width=0.9)
    if lit:
        c.arrow((x + span / 2 - 0.1, y - h / 2 + 0.15), (x + span / 2 + 0.5, y - h / 2 - 0.1),
                color=color, width=1.1)
    return x + span / 2


def gprotein(c, at, split=False, r=0.42, color=GPROTEIN, slide=1.5):
    """The three-part G protein docked on the inside of the membrane at `at`. Three small lobes. split=True slides
    the alpha part (the single lobe) away to the right by `slide` and marks the move with an arrow. Gives back the
    centre of the alpha part."""
    x, y = at
    # the beta and gamma pair stay put, drawn as two touching lobes
    c.circle((x - 0.28, y), r * 0.8, fill=tint(color, 0.4), color=color, width=1.0)
    c.circle((x + 0.02, y - 0.18), r * 0.8, fill=tint(color, 0.4), color=color, width=1.0)
    ax = x + (slide if split else 0.55)
    c.circle((ax, y), r, fill=tint(color, 0.3), color=color, width=1.2)
    c.label((ax, y), r"\alpha", pos="center", color=color)
    if split:
        c.arrow((x + 0.9, y), (ax - r - 0.12, y), color=color, width=1.1)
    return ax, y


def messenger_ring(c, p, r=0.2, color=MESSENGER):
    """The second messenger, cyclic AMP, drawn as a small ring so it reads as a ring, not only by its colour."""
    c.circle(p, r, fill=None, color=color, width=1.6)


def messenger_dots(c, pts, r=0.2):
    for p in pts:
        messenger_ring(c, p, r=r)


def clock(c, center, r=0.8, text=None, color="ink"):
    """A small clock face with two hands, and a label below. Marks the time a signal takes."""
    x, y = center
    c.circle((x, y), r, color=color, width=1.1)
    for a in range(0, 360, 30):
        p0 = (x + (r - 0.08) * np.cos(np.radians(a)), y + (r - 0.08) * np.sin(np.radians(a)))
        p1 = (x + r * np.cos(np.radians(a)), y + r * np.sin(np.radians(a)))
        c.segment(p0, p1, color=color, width=0.6)
    c.segment((x, y), (x, y + r * 0.6), color=color, width=1.2)          # minute hand up
    c.segment((x, y), (x + r * 0.5, y + r * 0.2), color=color, width=1.2)  # hour hand
    if text:
        c.text((x, y - r - 0.22), text, pos="below", color=color)


def phosphate_tag(c, p, r=0.2):
    """A phosphate tag, a small energy-coloured disc marked P, added to a target protein."""
    c.circle(p, r, fill=tint(ENERGY, 0.4), color=ENERGY, width=1.0)
    c.label(p, r"\mathrm{P}", pos="center", color=ENERGY, size="footnotesize")


def scissors(c, p, s=0.3, color="ink"):
    """A small pair of scissors: an off-switch that cuts."""
    x, y = p
    c.segment((x - s, y - s * 0.7), (x + s, y + s * 0.7), color=color, width=1.2)
    c.segment((x - s, y + s * 0.7), (x + s, y - s * 0.7), color=color, width=1.2)
    c.circle((x - s, y - s * 0.7), 0.1, color=color, width=1.0)
    c.circle((x - s, y + s * 0.7), 0.1, color=color, width=1.0)
