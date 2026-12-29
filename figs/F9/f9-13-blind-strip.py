"""F9, Chapter 13, fig:f9-13-blind-strip (06-a-program-that-predicts-folds.md). The way of one protein through a blind test, in five panels. Not to scale."""

from _f9_13 import FAINT, GREY, fold, lock, rect, say, w
from bhb.figlib import figure

PANELS = 5           # one panel for each step of mech:f9-13-blind-strip

W, H = w(1), 2.0
VW, VH = 0.98, 1.50


def strip(c, x, y, wide=0.50):
    """A strip of paper with small marks for letters."""
    rect(c, x - wide / 2, y - 0.06, x + wide / 2, y + 0.06, fill="white", color="ink", width=0.9)
    n = int(wide / 0.06)
    for k in range(n):
        u = x + (k - (n - 1) / 2) * 0.055
        c.segment((u, y - 0.03), (u, y + (0.035 if k % 3 else 0.01)), color="ink", width=1.0)


@figure("f9-13-blind-strip", size=(W, H), aspect="equal", panels=5, cols=5,
        alt="Five numbered panels from left to right. One, a laboratory box with a folded line and a closed lock, from which a strip of letters comes out. Two, the"
        " strip goes by three arrows to three groups. Three, three folded dashed lines enter a box with a calendar. Four, the lock is open and the folded solid"
        " line comes out. Five, the solid and the dashed line lie over each other, with a score below.")
def blind_strip(a, b, d, e, f):
    for c in (a, b, d, e, f):
        c.view(0, VW, 0, VH)
    rect(a, 0.14, 0.56, 0.84, 1.40, fill=FAINT, color="ink", width=1.1)
    fold(a, 0.41, 1.02, 0.46)
    lock(a, 0.70, 0.72, 0.17)
    a.arrow((0.49, 0.54), (0.49, 0.30), color="accent", width=1.4)
    strip(a, 0.49, 0.18, 0.70)
    a.caption = "keep"
    strip(b, 0.49, 1.24, 0.70)
    for k in range(3):
        x = 0.17 + 0.32 * k
        b.arrow((0.49 + 0.4 * (x - 0.49), 1.14), (x, 0.70), color="accent", width=1.3)
        for dx in (-0.06, 0.06):
            b.polygon([(x + dx - 0.055, 0.30), (x + dx + 0.055, 0.30), (x + dx + 0.045, 0.46), (x + dx - 0.045, 0.46)], fill=GREY, color="ink", width=0.7)
            b.circle((x + dx, 0.52), 0.045, fill="white", color="ink", width=0.8)
    b.caption = "send"
    for k in range(3):
        fold(d, 0.18 + 0.31 * k, 1.22, 0.27, color="accent", width=1.1, dash="dashed", shift=0.05 * (k - 1))
        d.arrow((0.18 + 0.31 * k, 1.02), (0.36 + 0.13 * k, 0.80), color="muted", width=1.0)
    rect(d, 0.20, 0.22, 0.78, 0.76, fill="white", color="ink", width=1.1)
    rect(d, 0.20, 0.62, 0.78, 0.76, fill=GREY, color="ink", width=1.1)
    for i in range(5):
        for j in range(3):
            last = (i, j) == (3, 0)
            rect(d, 0.245 + 0.103 * i, 0.27 + 0.115 * j, 0.32 + 0.103 * i, 0.345 + 0.115 * j, fill="accent" if last else FAINT, color=None)
    d.caption = "predict"
    rect(e, 0.14, 0.14, 0.84, 0.66, fill=FAINT, color="ink", width=1.1)
    lock(e, 0.49, 0.32, 0.22, shut=False)
    e.arrow((0.76, 0.68), (0.76, 0.92), color="accent", width=1.4)
    fold(e, 0.42, 1.14, 0.54)
    e.caption = "open"
    fold(f, 0.49, 1.02, 0.84)
    fold(f, 0.50, 1.02, 0.84, color="accent", width=1.3, dash="dashed", shift=0.035)
    rect(f, 0.10, 0.20, 0.88, 0.32, fill="white", color="ink", width=0.9)
    rect(f, 0.10, 0.20, 0.78, 0.32, fill="accent", color="ink", width=0.9)
    f.caption = "compare"
