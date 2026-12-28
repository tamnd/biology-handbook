"""Helpers of the figures of F3, Chapter 14, "Oxidation, reduction and radicals"."""

import math

import numpy as np
from _f3_kit import PT, Mol, chem
from bhb.figlib import tint

S3 = 0.8660254


def span(word):
    """The width in inches of a formula at 9 points."""
    return sum(3.4 if ch.isdigit() else 4.2 if ch.islower() else 6.3 for ch in word) * PT


def rad(c, p, word, side="right", color="ink", up=0.0):
    """A radical: the formula in the middle of p, and its unpaired electron as one dot at the right or at the left."""
    chem(c, p, word, color=color)
    s = 1 if side == "right" else -1
    q = np.asarray(p, float) + (s * (span(word) / 2 + 0.05), up)
    c.point(q, color="accent", r=1.5)
    return q


def ring_places(names, r=1.0):
    """The atoms of a ring of six as a text for Mol, for bonds of length 1; the first one stands at the top."""
    return "; ".join(
        f"{n} {r * math.cos(math.radians(90 - 60 * k)):.4f},{r * math.sin(math.radians(90 - 60 * k)):.4f}"
        for k, n in enumerate(names)
    )


def nicotinamide(c, at, full=False, b=0.27, amide=True, **kw):
    """The ring of NAD+, or of NADH with full=True. The carbon C4 that takes the hydride stands at the top, and the nitrogen
    with the rest R of the molecule at the bottom."""
    spec = ring_places(("C4", "C3", "C2", f"N1:{'N' if full else 'N+'}", "C6", "C5")) + "; R1:R N1 270"
    if amide:
        spec += "; C7 C3 30; O7:O C7 90 =; N7:NH2 C7 -30"
    if full:
        spec += "; H1:H C4 135; H2:H C4 45"
        rings, hi = "C4-C3 C3=C2 C2-N1 N1-C6 C6=C5 C5-C4", "H1 C4-H1"
    else:
        rings, hi = "C4=C3 C3-C2 C2=N1 N1-C6 C6=C5 C5-C4", "N1"
    return Mol(c, at, spec, rings, b=b, **{"width": 1.2, "hi": hi, **kw})


def catechol(c, at, b=0.24, oxidised=False, **kw):
    """A ring with two OH groups side by side, or the same ring with two double bonds to oxygen."""
    places = ring_places(("C1", "C2", "C3", "C4", "C5", "C6"))
    if oxidised:
        return Mol(
            c,
            at,
            places + "; O1:O C1 90 =; O2:O C2 30 =",
            "C1-C2 C2-C3 C3=C4 C4-C5 C5=C6 C6-C1",
            b=b,
            **{"width": 1.2, "hi": "O1 O2 C1=O1 C2=O2", **kw},
        )
    return Mol(
        c, at, places + "; O1:OH C1 90; O2:OH C2 30", "C1=C2 C2-C3 C3=C4 C4-C5 C5=C6 C6-C1", b=b, **{"width": 1.2, **kw}
    )


def apple(c, p, r, flesh, k):
    """An apple cut in half, seen from its cut side; the flesh has the tint k of a colour."""
    x, y = p
    pts = []
    for t in np.linspace(0, 2 * math.pi, 60, endpoint=False):
        a = t + math.pi / 2
        dip = (
            1
            - 0.24 * math.exp(-((min(t, 2 * math.pi - t) / 0.42) ** 2))
            - 0.08 * math.exp(-(((t - math.pi) / 0.35) ** 2))
        )
        pts.append((x + 1.04 * r * dip * math.cos(a), y + r * dip * math.sin(a) * (1.0 if math.sin(a) > 0 else 0.95)))
    c.path(pts, color="energy", width=1.8, fill=tint(flesh, k), closed=True)
    c.spline([(x, y + 0.72 * r), (x + 0.03, y + 0.98 * r), (x + 0.11, y + 1.18 * r)], color="ink", width=1.6)
    core = [
        (x + 0.24 * r * math.sin(t) * (1 + 0.25 * math.cos(t)), y + 0.34 * r * math.cos(t))
        for t in np.linspace(0, 2 * math.pi, 30, endpoint=False)
    ]
    c.path(core, color="muted", width=0.8, closed=True)
    for s in (-1, 1):
        c.path(
            [
                (x + s * 0.09 * r, y + 0.13 * r),
                (x + s * 0.13 * r, y - 0.04 * r),
                (x + s * 0.07 * r, y - 0.14 * r),
                (x + s * 0.03 * r, y - 0.02 * r),
            ],
            color="ink",
            width=0.5,
            fill="ink",
            closed=True,
        )


def turning(c, at, r, starts=(80, -40, -160), sweep=-100, color="accent", width=1.4):
    """A round of three arrows."""
    for a in starts:
        t = np.radians(np.linspace(a, a + sweep, 14))
        c.spline(
            [np.asarray(at, float) + r * np.array([math.cos(u), math.sin(u)]) for u in t],
            color=color,
            width=width,
            arrow="->",
        )
