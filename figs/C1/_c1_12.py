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
The signal molecule always stays outside the cell: no accent dot is ever drawn inside a cell. The canvases are in inches
(_c1_kit), and every part takes its place in inches too.
"""

import numpy as np

from bhb.figlib import tint
from bhb.figlib.bio import shape

# One colour, one meaning, through the whole chapter.
SIGNAL = "accent"       # the signal molecule, the ligand, the first messenger
SKIN = "membrane"       # the cell membrane, the skin
RECEPTOR = "protein"    # the receptor protein in the skin
GPROTEIN = "plastid"    # the three-part G protein
ENZYME = "wall"         # adenylyl cyclase, the kinase, the phosphodiesterase, the phosphatase
MESSENGER = "water"     # the second messenger: cyclic AMP and calcium
ENERGY = "energy"       # ATP, GTP, GDP and the phosphate tags
RESPONSE = "rna"        # the response: the channel, the beat, the released sugar
CELL = tint(SKIN, 0.88)  # the inside of a cell
THICK = 0.24            # the thickness of the membrane in a close view


def lead(c, p, q):
    """A thin grey line from the words at `p` to the part at `q`."""
    c.segment(p, q, color="muted", width=0.5)


def box(c, x0, y0, x1, y1, **kw):
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], **kw)


def bilayer(c, x0, x1, y, thick=THICK, holes=()):
    """The membrane from x0 to x1 with its middle at the height y: two rows of heads with their tails to the middle.
    holes: pairs (a, b) that stay free for a protein."""
    r = 0.155 * thick
    ends = [x0, *(u for h in sorted(holes) for u in h), x1]
    for x in (u for a, b in zip(ends[::2], ends[1::2]) if b - a > 2 * r
              for u in np.linspace(a + r, b - r, max(1, round((b - a) / (2.1 * r))))):
        for s in (-1, 1):
            for d in (-0.35, 0.35):
                c.segment((x + d * r, y + s * (thick / 2 - 2 * r)), (x + d * r, y + s * 0.02 * thick), color=SKIN, width=0.5)
            c.circle((x, y + s * (thick / 2 - r)), r, fill=tint(SKIN, 0.45), color=SKIN, width=0.6)


def patch(c, x0, x1, y0, y1, y, holes=(), thick=THICK):
    """A piece of a cell: the inside from y0 up to the membrane at the height y, and the outside, left white, up to y1."""
    box(c, x0, y0, x1, y, fill=CELL, color=None)
    box(c, x0, y, x1, y1, fill=tint("water", 0.93), color=None)
    bilayer(c, x0, x1, y, thick, holes)


def dot(c, p, r=0.055):
    """The signal molecule."""
    c.circle(p, r, fill=tint(SIGNAL, 0.25), color=SIGNAL, width=0.9)


def seven(c, x, y, high=0.5, wide=0.055, step=0.066, lit=False):
    """A receptor of seven rods across the membrane, with its middle at (x, y). The middle rods leave a pocket at the
    outer end; lit=True swings the lower half of the sixth rod out, so that a G protein finds room."""
    for i in range(7):
        a = x + (i - 3) * step
        top = y + high / 2 - (0.16 * high if i in (2, 3, 4) else 0.0)
        low = y - high / 2
        if lit and i == 5:
            line = shape.resample(shape.spline(np.array([(a, top), (a, y), (a + 1.5 * step, low)])), n=30)
            body = shape.tube(line, np.full(30, wide))
            c.polygon(body, fill=tint(RECEPTOR, 0.2), color=RECEPTOR, width=0.8)
        else:
            low += 0.12 * high if lit and i == 6 else 0
            c.rounded_rect(a - wide / 2, low, a + wide / 2, top, 0.48 * wide, fill=tint(RECEPTOR, 0.45), color=RECEPTOR, width=0.8)


def pocket(x, y, high=0.5):
    """The place of the signal molecule in the pocket of `seven`."""
    return x, y + 0.34 * high + 0.05


def wide7(step=0.066):
    """Half the width that `seven` takes in the membrane."""
    return 3 * step + 0.05


def gate(c, x, y, high=0.4, half=0.17, gap=0.0):
    """An ion channel in the membrane: two halves with a gap between them; gap=0 is a shut gate."""
    for s in (-1, 1):
        a, b = x + s * (gap / 2 + 0.008), x + s * (gap / 2 + half)
        w = 0.05 if gap else 0.0
        pts = [(a + s * w, y + high / 2), (b, y + high / 2), (b, y - high / 2), (a + s * w, y - high / 2), (a, y - high / 5), (a, y + high / 5)]
        c.polygon(pts, fill=tint(RECEPTOR, 0.45), color=RECEPTOR, width=0.8)


def twin(c, x, y, half=0.09, high=0.24, outer=0.24, lit=True):
    """An enzyme linked receptor: two copies side by side, each with a cup outside, a rod through the membrane and an
    enzyme inside."""
    for s in (-1, 1):
        a = x + s * half
        c.rounded_rect(a - 0.028, y - high / 2 - 0.12, a + 0.028, y + high / 2 + 0.06, 0.02, fill=tint(RECEPTOR, 0.45), color=RECEPTOR, width=0.8)
        cup = shape.place(shape.blob(0.078, outer / 2, rough=0.05, rs=shape.rng("cup")), (a, y + high / 2 + outer / 2 + 0.01))
        c.polygon(cup, fill=tint(RECEPTOR, 0.45), color=RECEPTOR, width=0.8)
        c.polygon(shape.place(shape.blob(0.085, 0.1), (a, y - high / 2 - 0.17)), fill=tint(RECEPTOR, 0.2 if lit else 0.6), color=RECEPTOR, width=0.8)


def alpha(c, p, s=1.0, name=True):
    """The moving part of the G protein, the lobe alpha."""
    c.polygon(shape.place(shape.blob(0.125 * s, 0.11 * s, rough=0.04, rs=shape.rng("alpha")), p), fill=tint(GPROTEIN, 0.45), color=GPROTEIN, width=0.9)
    if name:
        c.label(p, r"\alpha", pos="center", color=GPROTEIN)


def partner(c, p, s=1.0):
    """The part of the G protein that stays behind: beta and gamma, always together."""
    x, y = p
    c.circle((x + 0.075 * s, y - 0.075 * s), 0.048 * s, fill=tint(GPROTEIN, 0.75), color=GPROTEIN, width=0.8)
    c.circle((x, y), 0.09 * s, fill=tint(GPROTEIN, 0.75), color=GPROTEIN, width=0.8)


def whole(c, p, s=1.0, name=True):
    """The G protein in one piece, with alpha at `p`."""
    partner(c, (p[0] - 0.17 * s, p[1] - 0.03 * s), s)
    alpha(c, p, s, name)


def nucleotide(c, p, words, on=False):
    """GDP, the off-mark, or GTP, the on-mark."""
    x, y = p
    c.rounded_rect(x - 0.185, y - 0.085, x + 0.185, y + 0.085, 0.08, fill=tint(ENERGY, 0.65 if on else 0.92), color=ENERGY, width=0.9)
    c.text((x, y), words, pos="center", color="ink", size="scriptsize")


def cyclase(c, x, y, thick=THICK, on=True):
    """Adenylyl cyclase: a block in the membrane with two lobes inside the cell. Gives the point where the rings leave."""
    c.rounded_rect(x - 0.15, y - thick / 2 - 0.03, x + 0.15, y + thick / 2 + 0.03, 0.04, fill=tint(ENZYME, 0.5), color=ENZYME, width=0.9)
    for s in (-1, 1):
        c.polygon(shape.place(shape.blob(0.1, 0.09), (x + s * 0.085, y - thick / 2 - 0.12)), fill=tint(ENZYME, 0.25 if on else 0.7), color=ENZYME, width=0.9)
    return x, y - thick / 2 - 0.21


def ring(c, p, r=0.034, width=1.2):
    """Cyclic AMP, a small open ring."""
    c.circle(p, r, fill="white", color=MESSENGER, width=width)


def enzyme(c, p, a=0.15, b=0.11, seed="kinase", k=0.4):
    """An enzyme of the relay: an olive body with a cleft."""
    c.polygon(shape.place(shape.blob(a, b, rough=0.07, rs=shape.rng(seed)), p), fill=tint(ENZYME, k), color=ENZYME, width=0.9)


def target(c, p, a=0.11, b=0.09):
    """A protein that takes a phosphate tag."""
    c.polygon(shape.place(shape.blob(a, b, rough=0.06, rs=shape.rng("target")), p), fill=tint("ink", 0.8), color="ink", width=0.8)


def tag(c, p, r=0.07):
    """A phosphate tag, a small disc with the letter P."""
    c.circle(p, r, fill=tint(ENERGY, 0.75), color=ENERGY, width=0.8)
    c.label(p, r"\mathrm{P}", pos="center", color=ENERGY, size="scriptsize")


def scissors(c, p, s=0.1, angle=0.0, color="ink"):
    """A pair of scissors that opens to the right: an off-switch that cuts."""
    a = np.radians(angle)
    turn = np.array([[np.cos(a), -np.sin(a)], [np.sin(a), np.cos(a)]])

    def q(u, v):
        return tuple(np.asarray(p, float) + turn @ (s * np.array([u, v])))
    for m in (-1, 1):
        c.segment(q(-0.75, -0.4 * m), q(1.3, 0.55 * m), color=color, width=1.2)
        c.circle(q(-1.05, -0.55 * m), 0.36 * s, color=color, width=1.0)


def fibres(c, x, y, long=0.6, n=3, step=0.07, pull=True):
    """The machine of the beat: fibres that shorten, with an arrow at each end."""
    for k in range(n):
        c.segment((x - long / 2, y - k * step), (x + long / 2, y - k * step), color=RESPONSE, width=1.6)
    if pull:
        v = y - (n - 1) * step / 2
        for s in (-1, 1):
            c.arrow((x + s * (long / 2 + 0.22), v), (x + s * (long / 2 + 0.04), v), color=RESPONSE)


def clock(c, p, r=0.24):
    """A clock whose hand has gone round once by one second."""
    x, y = p
    c.circle(p, r, color="ink", width=1.0)
    for k in range(12):
        a = np.radians(30 * k)
        c.segment((x + 0.86 * r * np.sin(a), y + 0.86 * r * np.cos(a)), (x + r * np.sin(a), y + r * np.cos(a)), color="ink", width=0.6)
    c.segment(p, (x, y + 0.7 * r), color="ink", width=0.9)
    c.segment(p, (x + 0.75 * r * np.sin(np.radians(6)), y + 0.75 * r * np.cos(np.radians(6))), color=SIGNAL, width=1.0)
    c.arc(p, 0.45 * r, 84, -250, color=SIGNAL, width=0.9)
