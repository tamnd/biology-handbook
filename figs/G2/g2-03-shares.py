"""G2, Chapter 3, fig:g2-03-shares. The shares of heavy, hybrid and light DNA: the curves of semiconservative copying and
the points measured on the bands of Meselson and Stahl (1958)."""

import numpy as np
from _g2_03 import CODE, NEW, OLD, inch, rows, say
from bhb.figlib import BACK, figure

W, H, X = 4.3, 2.5, 4.3  # inches of the plot, and generations on its axis
COLOR = {"heavy": OLD, "hybrid": "ink", "light": NEW}


def share(kind, t):
    t = np.asarray(t, float)
    early = t <= 1
    if kind == "heavy":
        return np.where(early, (2 - 2.0**t) / 2.0**t, 0)
    hybrid = np.where(early, 2 * (2.0**t - 1) / 2.0**t, 2 / 2.0**t)
    return hybrid if kind == "hybrid" else np.where(early, 0, 1 - hybrid)


def measured():
    out = {}
    for r in rows("meselson-stahl-1958", "bands.csv"):
        try:
            t = float(r["generations"])
        except ValueError:
            continue
        out.setdefault(t, {})[r["band"]] = float(r["darkness"])
    return out


@figure(
    "g2-03-shares",
    size=(5.3, 3.3),
    alt=(
        "A graph of the share of the DNA in each band against generations in light medium. The heavy curve falls from 1 "
        "to 0 at one generation. The hybrid curve rises from 0 to 1 at one generation, then falls to one half at two, "
        "one quarter at three and about one eighth at four. The light curve starts at one generation and rises to seven "
        "eighths. Measured points lie on or close to the curves."
    ))
def shares(c):
    inch(c)

    def at(t, s):
        return np.stack([np.asarray(t, float) * W / X, np.asarray(s, float) * H], axis=-1)

    for s in (0.25, 0.5, 0.75, 1):
        c.segment(at(0, s), at(X, s), color="light", width=0.6, layer=BACK)
    c.segment((0, 0), (W, 0), width=1.0)
    c.segment((0, 0), (0, H), width=1.0)
    for t in range(5):
        c.segment(at(t, 0), at(t, 0) - (0, 0.05), width=0.9)
        c.text(at(t, 0) - (0, 0.17), str(t))
    for s, words in ((0, "0"), (0.5, "0.5"), (1, "1")):
        c.label(at(0, s) - (0.05, 0), words, pos="left", gap=2)
    say(c, W / 2, -0.4, "generations in light medium")
    say(c, 0, H + 0.2, "share of the DNA", pos="right", gap=0)
    for kind, t0, t1 in (("heavy", 0, 1), ("hybrid", 0, 1), ("hybrid", 1, X), ("light", 1, X)):
        t = np.linspace(t0, t1, 40)
        c.path(at(t, share(kind, t)), color=COLOR[kind], width=1.8)
    for t, bands in measured().items():
        whole = sum(bands.values())
        for kind, dark in bands.items():
            c.circle(at(t, dark / whole), 0.045, fill="white", color=COLOR[kind], width=1.5)
    say(c, W + 0.08, at(X, share("light", X))[1], "light", pos="right", gap=0, color=NEW)
    say(c, W + 0.08, at(X, share("hybrid", X))[1], "hybrid", pos="right", gap=0)
    say(c, *at(0.2, 0.92), "heavy", pos="right", gap=0, color=OLD)
