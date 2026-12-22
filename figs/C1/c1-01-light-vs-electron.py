"""C1, Chapter 1, fig:light-vs-electron. The same corner of a cell by two tools: a light microscope blurs everything

below about 0.2 micrometres, while an electron microscope shows the membrane, the ribosomes and a mitochondrion.
"""

import math

from _c1_01 import CODE, w  # noqa: F401
from bhb.figlib import bio, figure, tint

RIBO = [(0.14, 0.12), (0.22, 0.2), (0.1, 0.26), (0.3, 0.1), (0.2, 0.33), (0.08, 0.18), (0.27, 0.28)]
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
    left.circle((4.6, 4.4), 1.7, color="muted", width=1.0, fill=tint("ink", 0.82))
    for cx, cy, r in ((2.6, 2.6, 1.1), (5.6, 2.3, 0.9), (2.4, 5.4, 0.8)):
        left.circle((cx, cy), r, color=None, fill=tint("ink", 0.7))
    bio.scale_bar(left, (1.4, 0.4), 1.0)
    left.caption = "light microscope"

    # right: the electron-microscope view, sharp parts in micrometres
    top = [(x, 0.4 + 0.03 * math.sin(x * 22)) for x in [i / 40 for i in range(0, 25)]]
    outer = [(x, y + 0.006) for x, y in top]
    right.spline(top, color="accent", width=1.1)
    right.spline(outer, color="accent", width=1.1)
    for cx, cy in RIBO:
        right.circle((cx, cy), 0.012, color=None, fill=tint("ink", 0.2))
    # a mitochondrion with a double wall and inner folds
    mito = [(0.43 + 0.13 * math.cos(math.radians(a)), 0.16 + 0.08 * math.sin(math.radians(a)))
            for a in range(0, 360, 20)]
    right.spline(mito, color="ink", width=1.0, closed=True)
    right.spline([(x, y) for x, y in ((0.45 + 0.11 * math.cos(math.radians(a)),
                 0.16 + 0.065 * math.sin(math.radians(a))) for a in range(0, 360, 20))],
                 color="ink", width=0.5, closed=True)
    for fx in (0.37, 0.43, 0.49):
        right.segment((fx, 0.1), (fx + 0.02, 0.22), color="ink", width=0.5)
    bio.scale_bar(right, (0.1, 0.03), 0.2)
    right.caption = "electron microscope"
