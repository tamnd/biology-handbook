"""M1, Chapter 6, fig:m1-06-anfinsen-strip (section 2). Ribonuclease opened and closed again in two ways. The folded shape is the course of the chain in entry 7RSA; the open shapes are drawn freely."""

import numpy as np

from _m1_06 import BRIDGES, View, bridge, inch, looking, native, say, spin, trace
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

PANELS = 4
W, H = 5.24, 3.55
PW, PH = 2.58, 1.42
CYS = sorted(n for p in BRIDGES for n in p)


def walk(seed, box, step, turn):
    """A smooth thread of 124 places that stays in a box round 0."""
    rs = np.random.RandomState(seed)
    p, a = [np.array([-box[0] * 0.95, 0.0])], 0.0
    drift = 0.0
    for _ in range(123):
        drift = 0.8 * drift + rs.normal(0, turn)
        a += drift
        q = p[-1] + step * np.array([np.cos(a), np.sin(a)])
        far = max(abs(q[0]) / box[0], abs(q[1]) / box[1])
        if far > 0.8:
            home = np.arctan2(*(-q / np.square(box))[::-1])
            a += 0.35 * np.sin(home - a) * far
        p.append(q)
    return np.array(p)


def thread(c, pts, width=2.2):
    fine = sh.spline(pts, 4)
    for k in range(0, len(fine) - 1, 12):
        c.path(fine[k:k + 13], color="white", width=width + 2.0)
        c.path(fine[max(k - 1, 0):k + 14], color="protein", width=width)


@figure("m1-06-anfinsen-strip", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four panels. Panel a: the chain of ribonuclease in its folded course with four bridges, marked 100 percent. Panel b: the chain as an open thread with eight "
            "dots and no bridge, marked 0 percent. Panel c: the folded course with the same four bridges as in panel a, marked about 95 percent. Panel d: a tangled thread with four "
            "bridges in other places than in panel a, marked about 1 percent.")
def strip(*panels):
    chain, _, _ = native()
    rot, mid = looking(chain)
    words = ("as it comes from the cow", "urea and thiol: open", "both removed, air: folded", "air while urea stays: scrambled")
    done = (r"100\%", r"0\%", r"about 95\%", r"about 1\%")
    for c, t, d in zip(panels, words, done, strict=True):
        inch(c)
        c.view(0, PW, 0, PH)
        c.caption = t
        say(c, PW - 0.01, 0.12, d, pos="left")
    for c in (panels[0], panels[2]):
        at = trace(View(c, rot, mid, (1.15, 0.70), 0.033), chain, "protein", 2.0)
        for a, b in BRIDGES:
            bridge(c, at[a], at[b], width=2.2)
    open_ = walk(OPEN, (1.15, 0.55), 0.062, 0.16) + [1.22, 0.76]
    thread(panels[1], open_)
    for n in CYS:
        panels[1].circle(open_[n - 1], 0.05, fill="accent", color="white", width=0.6)
    wrong = walk(WRONG, (0.62, 0.52), 0.062, 0.24) + [1.15, 0.72]
    thread(panels[3], wrong)
    for a, b in PAIRS:
        bridge(panels[3], wrong[a - 1], wrong[b - 1], width=2.2)


def _pairings(items):
    if not items:
        yield []
        return
    a, *rest = items
    for i, b in enumerate(rest):
        for more in _pairings(rest[:i] + rest[i + 1:]):
            yield [(a, b), *more]


def _search():
    """The open thread that crosses itself least, and the tangle in which four wrong bridges are short."""
    def crossings(p):
        d = np.hypot(*(p[:, None] - p[None]).transpose(2, 0, 1))
        i, j = np.indices(d.shape)
        return (d[np.abs(i - j) > 4] < 0.05).sum()
    size = lambda p, b: np.all(np.abs(p) < np.array(b) * 1.02)
    o = min((s for s in range(3000) if size(walk(s, (1.15, 0.55), 0.062, 0.16), (1.15, 0.6))), key=lambda s: crossings(walk(s, (1.15, 0.55), 0.062, 0.16)))
    best = (9, 0, None)
    for s in range(1500):
        p = walk(s, (0.62, 0.52), 0.062, 0.24)
        if not size(p, (0.66, 0.58)):
            continue
        for pairs in _pairings(CYS):
            if set(pairs) & set(BRIDGES):
                continue
            ds = [np.hypot(*(p[a - 1] - p[b - 1])) for a, b in pairs]
            m = max(ds)
            if m < best[0] and min(ds) > 0.1:
                best = (m, s, pairs)
    return o, best[1], best[2]


OPEN, WRONG, PAIRS = _search()
