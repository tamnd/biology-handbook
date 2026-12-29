"""A2, Chapter 3, fig:a2-03-summary (summary.md). Skin renews itself, shades, cools and closes.

Numbers: 39 to 48 days for the epidermis (refs weinstein1984, iizuka1994); 2,426 kJ for one litre of sweat (ref gagnon2013)."""

import numpy as np
from _a2_03 import BLOOD, DERMIS, FIBRE, MELANIN, NUC, WATERP, coil, darker, drop, head, horny, living, oval, say, w

from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.45
PW = (W - 0.04 - 3 * 0.08) / 4
EPI = "#E3C48F"


def renews(c, x):
    a, b, lo, hi = x - 0.42, x + 0.22, 0.72, 1.86
    living(c, a, b, lambda v: np.full_like(np.asarray(v, float), lo), hi - 0.24, 0.16, seed=4)
    horny(c, a, b, hi - 0.24, hi, 6, 0.3)
    c.path([(a, lo), (b, lo)], color="membrane", width=1.4)
    c.arrow((x + 0.40, lo + 0.05), (x + 0.40, hi - 0.02), color="ink", width=1.6)
    say(c, x, 0.42, "in 39 to 48")
    say(c, x, 0.22, "days")


def shades(c, x):
    a, b, lo, hi = x - 0.42, x + 0.42, 0.72, 1.56
    c.polygon([(a, lo), (b, lo), (b, hi), (a, hi)], fill="#D9B78C", color="membrane", width=1.0)
    m = (x, lo + 0.34)
    c.polygon(oval(*m, 0.23, 0.22), fill=NUC, color="dna", width=0.8)
    rng = np.random.default_rng(5)
    for _ in range(46):
        t, r = rng.uniform(0.10, 0.90) * np.pi, rng.uniform(1.22, 1.62)
        c.polygon(sh.place(sh.blob(0.036, 0.018, 0, n=16), (m[0] + 0.23 * r * np.cos(t), m[1] + 0.22 * r * np.sin(t)), rng.uniform(0, 180)), fill=MELANIN, color=None)
    for d in (-0.26, 0, 0.26):
        c.arrow((x + d, 1.98), (x + d, 1.62), color="signal", width=1.8)
    say(c, x, 0.42, "a cap over")
    say(c, x, 0.22, "the nucleus")


def cools(c, x):
    e = darker("#2493B8", 0.2)
    a, b, lo, hi = x - 0.42, x + 0.42, 0.72, 1.60
    c.polygon([(a, lo), (b, lo), (b, hi), (a, hi)], fill=DERMIS, color="ink", width=0.8)
    c.polygon([(a, hi - 0.12), (b, hi - 0.12), (b, hi), (a, hi)], fill=EPI, color="membrane", width=0.8)
    q = coil(x - 0.04, lo + 0.26, 0.25, 0.17, turns=3)
    duct = [tuple(q[-1]), (x + 0.26, lo + 0.45), (x + 0.12, lo + 0.62), (x + 0.16, hi)]
    for u, v in ((3.6, e), (2.2, WATERP)):
        c.path(q, color=v, width=u)
        c.spline(duct, color=v, width=u)
    c.polygon(drop(x + 0.16, hi + 0.08, 0.075), fill=WATERP, color=e, width=0.9)
    for d in (-0.32, -0.12):
        c.spline([(x + d, hi + 0.06), (x + d + 0.04, hi + 0.16), (x + d - 0.04, hi + 0.26), (x + d, hi + 0.36)], color=BLOOD, width=1.2)
    say(c, x, 0.42, "1 litre dries:")
    say(c, x, 0.22, "2,400 kJ")


def closes(c, x):
    a, b, lo, hi = x - 0.42, x + 0.42, 0.72, 1.70
    c.polygon([(a, lo), (b, lo), (b, hi), (a, hi)], fill=DERMIS, color="ink", width=0.8)
    c.polygon([(a, hi - 0.14), (b, hi - 0.14), (b, hi), (a, hi)], fill=EPI, color="membrane", width=0.8)
    rng = np.random.default_rng(3)
    for _ in range(70):
        u, v, t = rng.uniform(a + 0.03, b - 0.03), rng.uniform(lo + 0.05, hi - 0.2), rng.uniform(-0.8, 0.8)
        s = np.linspace(-0.09, 0.09, 5)
        p = np.stack([u + s * np.cos(t), v + s * np.sin(t)], axis=1)
        if (np.abs(p[:, 0] - x) > 0.15).all() and p[:, 0].min() > a and p[:, 0].max() < b and p[:, 1].min() > lo + 0.02 and p[:, 1].max() < hi - 0.16:
            c.path(p, color=FIBRE, width=1.0)
    for v in np.arange(lo + 0.16, hi - 0.17, 0.05):
        c.path([(x - 0.12, v), (x + 0.12, v)], color=tint("signal", 0.12), width=1.2)
    say(c, x, 0.42, "a scar stays")
    say(c, x, 0.22, "weaker")


@figure("a2-03-summary", size=(W, H), aspect="equal",
        alt="Four panels. Renews: rows of cells with an arrow upward, in 39 to 48 days. Shades: three arrows of light fall on a cell whose nucleus lies below a cap of dark grains. Cools: a sweat gland with a drop on the surface; "
            "one litre that dries takes 2,400 kilojoules. Closes: whole skin with a narrow band of level cords in the middle; the scar stays weaker.")
def summary(c):
    c.view(0, W, 0, H)
    for k, (name, draw) in enumerate((("It renews", renews), ("It shades", shades), ("It cools", cools), ("It closes", closes))):
        x0 = 0.02 + k * (PW + 0.08)
        c.rounded_rect(x0, 0.02, x0 + PW, H - 0.02, 0.08, color="muted", width=0.8, fill="white")
        head(c, x0 + PW / 2, H - 0.17, name)
        draw(c, x0 + PW / 2)
