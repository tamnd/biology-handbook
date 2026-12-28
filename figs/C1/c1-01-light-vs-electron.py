"""C1, Chapter 1, fig:light-vs-electron. The same corner of a cell by two tools: a light microscope blurs everything

below about 0.2 micrometres, while an electron microscope shows the membrane, the ribosomes and a mitochondrion.
"""

import math

from _c1_01 import CODE, w  # noqa: F401
from bhb.figlib import bio, figure, tint

RIBO = [(0.14, 0.12), (0.2, 0.21), (0.1, 0.27), (0.2, 0.12), (0.2, 0.32), (0.06, 0.18), (0.3, 0.33), (0.42, 0.35)]
assert 0.2 == 200 / 1000 and 0.004 == 4 / 1000


@figure("c1-01-light-vs-electron", size=(w(0.95), 2.5), panels=2, share=False,
        alt="Two panels of the same corner of a cell. On the left, as a light microscope shows it: a soft outline, a"
            " round nucleus and a few large blurs, with a scale bar of 1 micrometre; nothing is sharp below about 0.2"
            " micrometres. On the right, as an electron microscope shows it: the membrane as a sharp double line in the"
            " accent colour, separate ribosome dots and a mitochondrion with inner folds, with a scale bar of 200"
            " nanometres.")
def light_vs_electron(left, right):
    # left: the light-microscope view, soft and blurred
    blob = [(4 + 3.4 * math.cos(math.radians(a)) + 0.3 * math.sin(math.radians(2 * a)),
             4 + 3.2 * math.sin(math.radians(a))) for a in range(0, 360, 20)]
    left.spline(blob, color="ink", width=1.3, closed=True, fill=tint("ink", 0.95))
    left.circle((4.8, 4.6), 1.5, color="muted", width=1.0, fill=tint("ink", 0.82))
    for cx, cy, r in ((2.6, 2.9, 0.75), (5.0, 2.0, 0.65), (2.1, 5.2, 0.6)):       # blurs with no sharp edge
        for k, q in ((0.88, 1.0), (0.8, 0.78), (0.7, 0.5)):
            left.circle((cx, cy), r * q, color=None, fill=tint("ink", k))
    bio.scale_bar(left, (3.4, 0.4), 1.0)
    left.caption = "light microscope"
    # right: the electron-microscope view, sharp parts in micrometres
    top = [(x, 0.4 + 0.02 * math.sin(x * 14)) for x in [i / 40 for i in range(0, 25)]]
    right.spline(top, color="accent", width=1.1)
    right.spline([(x, y + 0.009) for x, y in top], color="accent", width=1.1)
    for cx, cy in RIBO:
        right.circle((cx, cy), 0.012, color=None, fill=tint("ink", 0.2))
    # a mitochondrion: the outer membrane, and the inner one with its folds
    mx, my, a, b = 0.42, 0.19, 0.17, 0.095
    right.spline([(mx + a * math.cos(math.radians(t)), my + b * math.sin(math.radians(t))) for t in range(0, 360, 20)],
                 color="ink", width=1.0, closed=True)
    ia, ib = a - 0.014, b - 0.014
    inner = [(mx + ia * math.cos(math.radians(t)), my + ib * math.sin(math.radians(t))) for t in range(0, 360, 20)]
    right.spline(inner, color="ink", width=0.6, closed=True)
    for k, fx in enumerate((-0.1, -0.05, 0.0, 0.05, 0.1)):          # the folds reach in from both sides in turn
        s = 1 if k % 2 else -1
        edge = ib * math.sqrt(1 - (fx / ia) ** 2)
        right.spline([(mx + fx - 0.008, my + s * edge), (mx + fx - 0.007, my - s * edge * 0.35),
                      (mx + fx + 0.007, my - s * edge * 0.35), (mx + fx + 0.008, my + s * edge)], color="ink", width=0.6)
    bio.scale_bar(right, (0.2, 0.03), 0.2)
    right.caption = "electron microscope"
