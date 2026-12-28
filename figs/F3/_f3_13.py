"""Helpers of the figures of F3, Chapter 13, "Nitrogen and aromatic rings"."""

import math

import numpy as np
from _f3_kit import Mol, ball

S3 = 0.8660254


def pentagon_places():
    """The ring of five that shares the bond C4 to C5 of a purine, for bonds of length 1; N1 stands at the right."""
    c4, c5 = np.array([-1.0, 0.0]), np.array([-0.5, S3])
    u, n = c5 - c4, np.array([-S3, 0.5])
    n9, n7, c8 = c4 + 0.951 * n - 0.309 * u, c5 + 0.951 * n + 0.309 * u, (c4 + c5) / 2 + 1.539 * n
    middle = (c4 + c5) / 2 + 0.688 * n
    out = n9 - middle
    return n9, n7, c8, middle, math.degrees(math.atan2(out[1], out[0]))


SHAPES = {
    "A": ("C6=N1 N1-C2 C2=N3 N3-C4 C4=C5 C5-C6", "N6:N C6 60; H61:H N6 0 - 0.8; H62:H N6 120 - 0.8"),
    "G": (
        "C6-N1 N1-C2 C2=N3 N3-C4 C4=C5 C5-C6",
        "O6:O C6 60 =; H1:H N1 0 - 0.8; N2:N C2 300; H21:H N2 0 - 0.8; H22:H N2 240 - 0.8",
    ),
    "C": ("C4=N3 N3-C2 C2-N1 N1-C6 C6=C5 C5-C4", "N4:N C4 120; H41:H N4 180 - 0.8; H42:H N4 60 - 0.8; O2:O C2 240 ="),
    "T": ("C4-N3 N3-C2 C2-N1 N1-C6 C6=C5 C5-C4", "O4:O C4 120 =; O2:O C2 240 =; H3:H N3 180 - 0.8; C7:CH3 C5 60"),
    "U": ("C4-N3 N3-C2 C2-N1 N1-C6 C6=C5 C5-C4", "O4:O C4 120 =; O2:O C2 240 =; H3:H N3 180 - 0.8"),
}


def base(c, at, kind, b=0.27, tail="H", far=0.8, **kw):
    """A base of DNA or RNA with the edge that pairs at the right (A, G) or at the left (C, T, U). `at` is the middle of
    its ring of six; `tail` stands on the nitrogen that carries the sugar (C9 is a plain line)."""
    rings, more = SHAPES[kind]
    if kind in "AG":
        n9, n7, c8, _, out = pentagon_places()
        places = {
            "N1": (1, 0),
            "C6": (0.5, S3),
            "C5": (-0.5, S3),
            "C4": (-1, 0),
            "N3": (-0.5, -S3),
            "C2": (0.5, -S3),
            "N9": n9,
            "N7": n7,
            "C8": c8,
        }
        rings += " C5-N7 N7=C8 C8-N9 N9-C4"
        end = f"; C9{':' + tail if tail else ''} N9 {out:.1f} - {far}"
    else:
        places = {"N3": (-1, 0), "C4": (-0.5, S3), "C5": (0.5, S3), "C6": (1, 0), "N1": (0.5, -S3), "C2": (-0.5, -S3)}
        end = f"; C9{':' + tail if tail else ''} N1 300 - {far}"
    spec = "; ".join(f"{k} {v[0]:.4f},{v[1]:.4f}" for k, v in places.items())
    return Mol(c, at, f"{spec}; {more}{end}", rings, b=b, **{"width": 1.1, **kw})


def bond_h(c, p, q, d=0.09):
    """A hydrogen bond, dashed, between two atoms with letters."""
    p, q = np.asarray(p, float), np.asarray(q, float)
    t = (q - p) / np.linalg.norm(q - p)
    c.segment(p + d * t, q - d * t, color="accent", width=1.2, dash="dashed")


def ring_of(n, r=1.0, start=90.0):
    """The places of a ring of n atoms with bonds of length 1; the first atom stands at the angle start."""
    far = 0.5 / math.sin(math.pi / n) * r
    return [
        (far * math.cos(math.radians(start - 360 * k / n)), far * math.sin(math.radians(start - 360 * k / n)))
        for k in range(n)
    ]


def loop(c, at, names, b=0.25, start=90.0, more="", circle=True, **kw):
    """A flat ring of the atoms in `names`, with a circle in it for the shared electrons."""
    names = names.split()
    spec = "; ".join(f"{n} {x:.4f},{y:.4f}" for n, (x, y) in zip(names, ring_of(len(names), start=start), strict=True))
    links = " ".join(f"{p.split(':')[0]}-{q.split(':')[0]}" for p, q in zip(names, names[1:] + names[:1], strict=True))
    m = Mol(c, at, spec + (f"; {more}" if more else ""), links, b=b, **{"width": 1.1, **kw})
    if circle:
        c.circle(at, b * (0.62 if len(names) == 6 else 0.48), color="ink", width=0.8)
    return m


def pyridoxal(c, at, b=0.25, amine=False, **kw):
    """Pyridoxal phosphate, or pyridoxamine phosphate with amine=True. Its nitrogen stands at the bottom."""
    top = "CA:CH2 C4 90; NA:NH3+ CA 90" if amine else "CA:C C4 90; OA:O CA 30 =; HA:H CA 150"
    places = "; ".join(
        f"{n} {x:.4f},{y:.4f}" for n, (x, y) in zip(("C4", "C5", "C6", "N1:N+", "C2", "C3"), ring_of(6), strict=True)
    )
    m = Mol(
        c,
        at,
        f"{places}; {top}; CB C5 30; OB:O CB -30; CP OB 30; OC:HO C3 150; CM:H3C C2 210; HN:H N1 270",
        "C4-C5 C5=C6 C6-N1 N1=C2 C2-C3 C3=C4",
        b=b,
        **{"width": 1.1, "hi": "CA NA CA-NA" if amine else "CA OA CA=OA", **kw},
    )
    ball(c, m["CP"], 0.085, "P", "energy", 0.6)
    return m
