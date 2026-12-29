"""G2, Chapter 14, fig:g2-14-kernel-break (section 1). One break at Ds takes three markers with it."""

import numpy as np

from _g2_14 import BRONZE, CREAM, ELEM, HOST, KERNEL, bar, cross, head, inch, kernel, lead, put, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.02
GENES = [0.24, 0.62, 1.00]
DS, CEN, END = 1.33, 1.60, 1.82
UP, LOW = 1.98, 1.10
SECOND = tint("wall", 0.55)


def arm(c, x, y, a=0.0, b=END, first=True):
    """The arm of a chromosome from a to b, with x at its free end."""
    c.path([(x + a, y - 0.08), (x + b, y - 0.08), (x + b, y + 0.08), (x + a, y + 0.08)], closed=True, fill=HOST if first else SECOND, color=None)
    for m in (-1, 1):
        c.path([(x + a, y + m * 0.08), (x + b, y + m * 0.08)], color="ink", width=0.9)
    if a == 0:
        c.path([(x, y - 0.08), (x, y + 0.08)], color="ink", width=0.9)
    for u in GENES:
        if a < u < b:
            c.path([(x + u - 0.05, y - 0.08), (x + u + 0.05, y - 0.08), (x + u + 0.05, y + 0.08), (x + u - 0.05, y + 0.08)], closed=True, fill="ink", color="ink", width=0.6)
    if a < CEN < b:
        c.circle((x + CEN, y), 0.11, n=48, fill=tint("ink", 0.35), color="ink", width=0.9)
    if first and a <= DS <= b:
        bar(c, x + max(DS - 0.06, a), x + DS + 0.06, y, 0.22, fill=ELEM)


@figure("g2-14-kernel-break", size=(W, H), aspect="equal",
        alt="Left: two copies of a chromosome arm. The upper one carries I, Bz, Wx, then the mark Ds and the centromere as a round dot. The lower one carries C, bz, wx and a centromere. Middle: the upper "
            "arm has broken at Ds, and the piece with I, Bz and Wx lies apart and is crossed out. Right: a pale kernel with a bronze patch, and beside it the same kernel cut and stained with iodine: blue "
            "all over, with a red-brown patch below the bronze one.")
def kernel_break(c):
    inch(c, W, H)
    x1, x2, x3 = 0.03, 2.02, 4.62
    head(c, x1, H - 0.12, "before the break", "right")
    head(c, x2, H - 0.12, "after it", "right")
    head(c, x3, H - 0.12, "the kernel")
    # before
    for u, a, b in zip(GENES, ("I", "Bz", "Wx"), ("C", "bz", "wx")):
        say(c, x1 + u, UP + 0.24, r"\textit{" + a + "}")
        say(c, x1 + u, LOW - 0.24, r"\textit{" + b + "}")
        say(c, x2 + u - 0.02, LOW - 0.24, r"\textit{" + b + "}")
        say(c, x2 + u - 0.02, UP + 0.62, r"\textit{" + a + "}")
    say(c, x1 + DS, UP + 0.24, "Ds")
    say(c, x2 + DS + 0.02, UP + 0.20, "Ds")
    arm(c, x1, UP)
    arm(c, x1, LOW, first=False)
    say(c, x1 + 1.36, 1.52, "centromere")
    lead(c, (x1 + CEN, 1.62), (x1 + CEN, UP - 0.13))
    lead(c, (x1 + CEN, 1.42), (x1 + CEN, LOW + 0.13))
    c.arrow((1.88 + 0.01, 1.52), (2.16, 1.52), color="ink", width=1.5)
    # after
    arm(c, x2 - 0.02, UP + 0.38, 0.0, 1.24)
    arm(c, x2 - 0.02, UP, DS - 0.06, END)
    arm(c, x2 - 0.02, LOW, first=False)
    cross(c, x2 + 0.30, UP + 0.07, 0.08)
    say(c, x2 + 0.46, UP + 0.07, "lost", "right")
    # the kernels
    s = 0.98
    kernel(c, x3, 2.18, s, fill=CREAM)
    patch = np.array([(0.02, 0.36), (0.22, 0.34), (0.30, 0.16), (0.18, 0.02), (0.03, 0.08), (-0.05, 0.22)])
    c.path(put(x3, 2.18, s)(sh.spline(patch, 6, closed=True)), closed=True, fill=BRONZE, color=None)
    kernel(c, x3, 0.88, s, fill=tint("dna", 0.12))
    c.path(put(x3, 0.88, s)(sh.spline(patch * [1.0, 1.0], 6, closed=True)), closed=True, fill=tint("rna", 0.18), color=None)
    c.path(put(x3, 0.88, s)(sh.spline(KERNEL, 6, closed=True)), closed=True, color="ink", width=1.0)
    c.path([(3.92, 0.10), (3.92, H - 0.05)], color="light", width=0.6)
    say(c, x3, 1.53, "bronze patch")
    say(c, x3, 0.23, "starch in iodine:")
    say(c, x3, 0.05, "red-brown patch")
    say(c, 0.03, 0.33, "all other cells: pale layer, blue starch", "right")
    say(c, 0.03, 0.11, "after the loss: bronze layer, red-brown starch", "right")
