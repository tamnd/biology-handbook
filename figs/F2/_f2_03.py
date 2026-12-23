"""Helpers shared by the figures of F2, Chapter 3, "Bonds"."""

import math

CODE = "F2"

TEXT_BLOCK = 5.35          # inches, the width of the text block (docs/figures.md)


def w(frac: float) -> float:
    """The print width in inches for a figure block of `width=frac`, a little under the block so the labels keep
    their size (F007)."""
    return round(frac * TEXT_BLOCK - 0.06, 2)


# ---------------------------------------------------------------------------- atoms and electron dots

def shell(c, centre, r, color="ink", width=0.8):
    """The outline of an atom's outer shell: a plain circle."""
    c.circle(centre, r, color=color, width=width)


def dots_on_ring(c, centre, r, slots, color="ink", rr=1.7):
    """Draw electron dots at the given slot angles (degrees) on a ring of radius r about centre."""
    cx, cy = centre
    for a in slots:
        x = cx + r * math.cos(math.radians(a))
        y = cy + r * math.sin(math.radians(a))
        c.point((x, y), color=color, r=rr)


def atom_label(c, centre, text, color="ink"):
    """The element symbol at the centre of an atom."""
    c.text(centre, text, pos="center", color=color)


def ion_ball(c, centre, r, sign, color="ink", fill_k=0.85):
    """A ball for an ion, filled with a light tint, marked with its sign."""
    from bhb.figlib import tint
    c.circle(centre, r, color=color, width=0.9, fill=tint(color, fill_k))
    c.label(centre, sign, pos="center", color=color)


def water_glyph(c, centre, facing=90.0, s=0.16, color="ink"):
    """A tiny bent water molecule: an O with two H, the O pointing in the `facing` direction (degrees)."""
    cx, cy = centre
    ox = cx + 0.0
    oy = cy + 0.0
    half = math.radians(52)
    base = math.radians(facing)
    for sgn in (+1, -1):
        a = base + sgn * half
        hx = ox + s * math.cos(a)
        hy = oy + s * math.sin(a)
        c.segment((ox, oy), (hx, hy), color=color, width=0.7)
        c.point((hx, hy), color=color, r=1.3)
    c.point((ox, oy), color=color, r=2.4)
