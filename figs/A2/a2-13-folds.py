"""A2, Chapter 13, fig:a2-13-folds (section 5). Three kinds of fold and the surface of the small intestine after each (Helander and Fändriks 2014). Not to one scale."""

import numpy as np

from _a2_13 import GUT, LINING, line, oval, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.55
DARK = tint("rna", 0.45)


def finger(x, y, a, b, lean=0.0):
    """A villus that stands on (x, y), a wide and b high."""
    return sh.spline([(x - a / 2, y), (x - a / 2, y + b * 0.5), (x - a * 0.42, y + b * 0.88), (x + lean, y + b), (x + a * 0.42, y + b * 0.88), (x + a / 2, y + b * 0.5), (x + a / 2, y)], 8)


@figure("a2-13-folds", size=(W, H), aspect="equal",
        alt="Four pictures from left to right, each a closer look at the last, with the surface that the whole small intestine has at that step. First a smooth pipe, "
            "0.23 square metres. Then the pipe with ring folds in its wall, 0.36 square metres. Then one fold covered with villi, 2.3 square metres. Then the rim "
            "of one villus with cells that carry a brush of microvilli, 30 square metres.")
def folds(c):
    c.view(0, W, 0, H)
    step = W / 4
    mid = [step * (k + 0.5) for k in range(4)]
    lo, hi = 0.94, 2.12
    half = 0.46
    # one and two: a pipe cut along its length, seen from the side
    for k in (0, 1):
        x = mid[k]
        c.polygon([(x - half, lo), (x + half, lo), (x + half, hi), (x - half, hi)], fill=LINING, color=None)
        c.polygon([(x - half, hi - 0.12), (x + half, hi - 0.12), (x + half, hi), (x - half, hi)], fill=GUT, color="ink", width=0.9)
        c.polygon([(x - half, lo), (x + half, lo), (x + half, lo + 0.12), (x - half, lo + 0.12)], fill=GUT, color="ink", width=0.9)
        if k:
            for q in np.linspace(-0.34, 0.34, 5):
                for y, m in ((lo + 0.12, 1), (hi - 0.12, -1)):
                    c.polygon(np.vstack([sh.spline([(x + q - 0.055, y - m * 0.01), (x + q - 0.035, y + m * 0.17), (x + q, y + m * 0.22), (x + q + 0.035, y + m * 0.17), (x + q + 0.055, y - m * 0.01)], 6)]), fill=GUT, color="ink", width=0.8)
                line(c, (x + q, lo + 0.34), (x + q + 0.05, (lo + hi) / 2), (x + q, hi - 0.34), color=DARK, width=0.9)
    # three: one ring fold with villi
    x = mid[2]
    ridge = sh.spline([(x - half, lo + 0.10), (x - 0.24, lo + 0.18), (x - 0.13, lo + 0.62), (x, lo + 0.80), (x + 0.13, lo + 0.62), (x + 0.24, lo + 0.18), (x + half, lo + 0.10)], 12)
    d = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(ridge, axis=0).T))])
    for u in np.linspace(0.03, 0.97, 21):
        i = min(int(np.searchsorted(d, u * d[-1])), len(ridge) - 2)
        p, t = ridge[i], ridge[i + 1] - ridge[i - 1]
        ang = np.degrees(np.arctan2(t[1], t[0]))
        c.polygon(sh.place(finger(0, -0.02, 0.066, 0.25), tuple(p), ang), fill=LINING, color="ink", width=0.7)
    c.polygon(np.vstack([ridge, [(x + half, lo), (x - half, lo)]]), fill=GUT, color=None)
    c.path(ridge, color="ink", width=0.7)
    # four: the rim of a villus
    x = mid[3]
    n = 3
    a = 2 * half / n
    for k in range(n):
        x0 = x - half + a * k
        for j in range(8):
            q = x0 + a * (j + 0.5) / 8
            c.segment((q, lo + 0.76), (q, lo + 1.02), color="ink", width=1.9)
            c.segment((q, lo + 0.76), (q, lo + 1.01), color=LINING, width=1.0)
        c.rounded_rect(x0, lo, x0 + a, lo + 0.78, 0.03, fill=LINING, color="ink", width=0.9)
        c.polygon(oval(x0 + a / 2, lo + 0.24, 0.075, 0.13), fill=DARK, color="ink", width=0.6)
    # the way from one to the next
    names = ("smooth pipe", "ring folds", "villi", "microvilli")
    for k, (name, area) in enumerate(zip(names, ("0.23", "0.36", "2.3", "30"))):
        say(c, mid[k], hi + 0.24, name)
        c.text((mid[k], 0.60), r"\strut\textbf{" + area + r"}~$\mathrm{m^2}$", pos="center")
    for k, f in enumerate(("1.57", "6.5", "13")):
        x = step * (k + 1)
        c.arrow((x - 0.24, 0.36), (x + 0.24, 0.36), width=1.4, color="accent")
        c.text((x, 0.16), r"$\times " + f + "$", pos="center")
