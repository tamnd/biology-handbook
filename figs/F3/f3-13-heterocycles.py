"""F3, Chapter 13, fig:f3-13-heterocycles. Pyridine, pyrrole, imidazole, and the rings of the pyrimidines and the
purines."""

import math

import numpy as np
from _f3_13 import S3, loop, pentagon_places
from _f3_kit import CODE, Mol, dots, f, inch, lines  # noqa: F401
from bhb.figlib import figure


@figure("f3-13-heterocycles",
    size=(5.29, 2.4),
    alt="Five flat ring skeletons in a row, each with a circle inside for the shared ring of electrons."
    " Pyridine: a six-membered ring with one nitrogen, its lone pair drawn as two dots in the plane"
    " pointing out, labelled lone pair in the plane, a base. Pyrrole: a five-membered ring with one"
    " nitrogen carrying an N H, its lone pair drawn pointing into the ring, labelled lone pair in the"
    " ring, not a base. Imidazole: a five-membered ring with two nitrogens, labelled one nitrogen of each"
    " kind. Then the pyrimidine ring, a six-membered ring with two nitrogens, and the purine ring, the"
    " six-membered ring fused to a five-membered ring with four nitrogens in all. A caption reads a"
    " heterocycle is a ring with a different atom; where the nitrogen lone pair sits decides whether the"
    " ring is a base.")
def heterocycles(c):
    inch(c)
    b = 0.28
    m = loop(c, (0.5, 0), "N1 C2 C3 C4 C5 C6", b=b, hi="N1")
    m.lone("N1", 90, color="accent")
    m = loop(c, (1.45, 0), "N1 C2 C3 C4 C5", b=b, more="H1:H N1 90 - 0.85", hi="N1")
    dots(c, m["N1"] - (0, 0.115), 90, "accent")
    m = loop(c, (2.45, 0), "N1 C2 N3 C4 C5", b=b, more="H1:H N1 90 - 0.85", hi="N1 N3")
    dots(c, m["N1"] - (0, 0.115), 90, "accent")
    m.lone("N3", -36, color="accent")
    m = loop(c, (3.55, 0), "C4 C5 C6 N1 C2 N3", b=b, hi="N1 N3")
    m.lone("N1", 270, color="accent")
    m.lone("N3", 150, color="accent")
    n9, n7, c8, middle, out = pentagon_places()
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
    t = math.radians(30)
    turn = np.array([[math.cos(t), -math.sin(t)], [math.sin(t), math.cos(t)]]) @ np.diag([-1, 1])
    spec = "; ".join(f"{k} {(turn @ np.asarray(v))[0]:.4f},{(turn @ np.asarray(v))[1]:.4f}" for k, v in places.items())
    o = np.array([4.6, 0.0])
    h = turn @ np.array([math.cos(math.radians(out)), math.sin(math.radians(out))])
    m = Mol(
        c,
        o,
        spec + f"; H9:H N9 {math.degrees(math.atan2(h[1], h[0])):.1f} - 0.85",
        "N1-C6 C6-C5 C5-C4 C4-N3 N3-C2 C2-N1 C5-N7 N7-C8 C8-N9 N9-C4",
        b=b,
        width=1.1,
        hi="N1 N3 N7 N9",
    )
    c.circle(o, 0.62 * b, color="ink", width=0.8)
    c.circle(o + b * (turn @ middle), 0.48 * b, color="ink", width=0.8)
    for x, words, own in (
        (0.5, "pyridine,|lone pair in|the plane:|a base", 1),
        (1.45, "pyrrole,|lone pair in|the ring:|not a base", 1),
        (2.45, "imidazole,|one nitrogen|of each kind", 1),
        (3.55, "the pyrimidine|ring", 0),
        (4.72, "the purine|ring", 0),
    ):
        lines(c, (x, -0.55), words, pos="below", gap=0, color="accent" if own else "ink")
    lines(
        c,
        (2.63, -1.32),
        "a heterocycle is a ring with a different atom; where the lone pair|sits decides whether it is a base",
        pos="below",
        gap=0,
        color="muted",
    )
