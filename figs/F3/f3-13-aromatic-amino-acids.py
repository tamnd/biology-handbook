"""F3, Chapter 13, fig:f3-13-aromatic-amino-acids. The side chains of phenylalanine, tyrosine and tryptophan."""

import math

import numpy as np
from _f3_13 import S3, loop, ring_of
from _f3_kit import CODE, Mol, f, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-13-aromatic-amino-acids",
    size=(5.02, 2.4),
    alt="Three amino acid side chains drawn in a row, each on a short stub from a backbone carbon."
    " Phenylalanine: a six-membered benzene ring with a circle inside, joined by one carbon to the"
    " backbone. Tyrosine: the same benzene ring carrying an O H group at the far side, labelled a phenol."
    " Tryptophan: a benzene ring fused to a five-membered ring that carries one nitrogen with an N H,"
    " labelled an indole. A note reads three amino acids carry an aromatic ring; the rings take up"
    " ultraviolet light near 280 nm.")
def aromatic_amino_acids(c):
    inch(c)
    b = 0.27

    def stub(x):
        c.segment((x - 0.3, 0.92), (x + 0.3, 0.92), color="protein", width=3.0)
        c.text((x + 0.36, 0.92), "backbone", pos="right", gap=0, color="protein") if x < 1 else None

    for x, oh in ((0.7, 0), (2.3, 1)):
        stub(x)
        loop(
            c,
            (x, 0.06),
            "C1 C2 C3 C4 C5 C6",
            b=b,
            more="C7 C1 90; C8 C7 90" + ("; O4:OH C4 270" if oh else ""),
            hi="O4 C4-O4",
        )
    c.text((0.7, -0.82), "phenylalanine", pos="center")
    lines(c, (2.3, -0.82), "tyrosine,|a phenol", pos="center")
    x = 4.0
    stub(x)
    _s72, _c72 = 0.951, 0.309
    at = (x + 0.0, 0.02)
    np.array([0.0, -1.0])
    _C3, _C3A = np.array([0.0, 1.0]), None
    ring5 = ring_of(5, start=90)
    spec = "; ".join(f"{n} {p[0]:.4f},{p[1]:.4f}" for n, p in zip(("C3", "C2", "N1", "C7A", "C3A"), ring5, strict=True))
    p7, p3 = np.array(ring5[3]), np.array(ring5[4])
    d = p3 - p7
    n = np.array([-d[1], d[0]])
    mid = (p7 + p3) / 2 + S3 * n
    six = [
        mid + 1.0 * np.array([math.cos(t), math.sin(t)])
        for t in (math.atan2(*(p7 - mid)[::-1]) + math.radians(60 * k) * (-1) for k in range(1, 5))
    ]
    if np.linalg.norm(six[-1] - p3) > 1.05:
        six = [
            mid + 1.0 * np.array([math.cos(t), math.sin(t)])
            for t in (math.atan2(*(p7 - mid)[::-1]) + math.radians(60 * k) for k in range(1, 5))
        ]
    spec += "; " + "; ".join(f"{q} {p[0]:.4f},{p[1]:.4f}" for q, p in zip(("C7", "C6", "C5", "C4"), six, strict=True))
    Mol(
        c,
        at,
        spec + "; CB1 C3 90 - 1.0; CB2 CB1 90 - 1.35; H1:H N1 -54 - 0.8",
        "C3-C2 C2-N1 N1-C7A C7A-C3A C3A-C3 C7A-C7 C7-C6 C6-C5 C5-C4 C4-C3A",
        b=b,
        width=1.1,
        hi="N1 H1 N1-H1",
    )
    c.circle(at, 0.48 * b, color="ink", width=0.8)
    c.circle(np.array(at) + b * mid, 0.62 * b, color="ink", width=0.8)
    lines(c, (3.9, -0.82), "tryptophan,|an indole", pos="center")
    lines(
        c,
        (2.35, -1.1),
        "three amino acids carry an aromatic ring;|the rings take up ultraviolet light near 280 nm",
        pos="below",
        gap=0,
        color="muted",
    )
