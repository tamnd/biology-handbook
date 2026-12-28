"""Helpers of the figures of F3, Chapter 8, "Substitution"."""

import math

import numpy as np
from _f3_kit import Mol, f, lines
from bhb.figlib import tint

CYTOSINE = "N1:N 0,-1; C2 -0.866,-0.5; N3 -0.866,0.5; C4 0,1; C5 0.866,0.5; C6 0.866,-0.5; O2 C2 210 =; N4:NH2 C4 90"
CYTOSINE_BONDS = "N1-C2 C2-N3 N3=C4 C4-C5 C5=C6 C6-N1"


def umbrella(c, at, angles, nu=None, lg=None, b=0.33, dash=False):
    """A carbon with three ribs, as an umbrella. nu and lg are the places of the nucleophile and of the leaving group;
    dash=True joins both with a part bond."""
    p = np.asarray(at, float)
    top, near, far = angles
    kind = "~" if dash else "-"
    spec = f"C:C 0,0; C1 C {top}; C2 C {near} >; C3 C {far} /"
    rib = [p + 1.12 * b * np.array([math.cos(math.radians(a)), math.sin(math.radians(a))]) for a in (top, near)]
    c.polygon([rib[0], p, rib[1]], color=None, fill=tint("dna", 0.82), width=0)
    if lg is not None and lg < 0.5:
        spec += f"; L:L C 0 {kind} {lg / b}"
    if nu is not None and nu < 0.5:
        spec += f"; N:Nu C 180 {kind} {nu / b}"
    Mol(c, at, spec, b=b, width=1.2, hi="N C-N")
    if lg is not None and lg >= 0.5:
        c.label(p + (lg, 0), f("L-"), pos="center")
    if nu is not None and nu >= 0.5:
        c.label(p - (nu, 0), f("Nu-"), pos="center", color="accent")


def cation(c, at, b=0.36, lobes=True):
    """A flat carbocation seen from its edge, with the empty place above and below the carbon."""
    p = np.asarray(at, float)
    if lobes:
        for s in (1, -1):
            t = np.linspace(0, 2 * np.pi, 40)
            y = 0.17 + 0.13 * np.cos(t)
            x = 0.075 * np.sin(t) * (0.55 + 1.6 * y)
            c.path(
                list(np.stack([p[0] + x, p[1] + s * (y + 0.05)], axis=1)),
                closed=True,
                color="muted",
                width=0.7,
                dash="dashed",
            )
    return Mol(c, at, "C:C+ 0,0; C1 C 180; C2 C -22 >; C3 C 22 /", b=b, width=1.2, hi="C")


def sam(c, at, b=0.3, side=1, **kw):
    """The sulfur of SAM with its methyl group on one side (side=1: at the right), and two boxes for the rest."""
    x, y = at
    m = Mol(
        c,
        at,
        "S:S+ 0,0; C:C S 0 - 1.5; Q1:H C 74; Q2:H C -42 >; Q3:H C -82 /",
        b=b,
        width=1.2,
        flip=side < 0,
        **{"hi": "C S-C C-Q1 C>Q2 C/Q3 Q1 Q2 Q3", **kw},
    )
    for s, words in ((1, "adenosyl"), (-1, "methionine|chain")):
        q = np.array([x - 0.42 * side, y + 0.42 * s])
        c.segment((x - 0.07 * side, y + 0.08 * s), q - (0.0, 0.0), width=1.2)
        h = 0.12 if s > 0 else 0.2
        c.rounded_rect(
            q[0] - 0.38,
            q[1] - h + 0.1 * s,
            q[0] + 0.38,
            q[1] + h + 0.1 * s,
            0.05,
            fill=tint("dna", 0.8),
            color="ink",
            width=0.8,
        )
        lines(c, q + (0, 0.1 * s), words, pos="center")
    return m
