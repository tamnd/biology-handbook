"""M1, Chapter 16, fig:m1-16-luck (section 1). Agreement with 1,000 scrambled chains for three pairs, from data/M1/globins."""

from collections import Counter

from _m1_16 import GLOBINS, rows, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.5
PAIRS = [("alpha", "beta", 62, "alpha and beta"), ("alpha", "myoglobin", 38, "alpha and myoglobin"), ("myoglobin", "leghaemoglobin", 28, "leghaemoglobin and myoglobin")]
TOP = 150


@figure("m1-16-luck", size=(W, H), aspect="auto", panels=3, cols=1,
        alt="Three histograms one above the other with the same axis: number of places that agree, from 10 to 70. Each shows 1,000 scrambled chains, with the hump near 28 to "
            "30. A vertical line marks the real chain. Alpha and beta: the line stands at 62, far to the right of the hump. Alpha and myoglobin: the line stands at 38, at the "
            "right edge of the hump. Leghaemoglobin and myoglobin: the line stands at 28, in the middle of the hump.")
def luck(*panels):
    table = rows("shuffles.csv", GLOBINS)
    for c, (p, q, real, name) in zip(panels, PAIRS, strict=True):
        r = [t for t in table if {t["first"], t["second"]} == {p, q}]
        n = Counter(int(t["identical"]) for t in r if t["shuffle"] != "0")
        assert sum(n.values()) == 1000 and max(n.values()) < TOP
        assert int([t for t in r if t["shuffle"] == "0"][0]["identical"]) == real
        c.view(6, 74, -62, 185)
        c.axes(10, 70, 0, TOP, xlabel="", ylabel="", xticks=range(10, 71, 10), yticks=(0, 100), over=0, origin=(10, 0))
        for k, v in n.items():
            c.polygon([(k - 0.42, 0), (k + 0.42, 0), (k + 0.42, v), (k - 0.42, v)], fill=tint("ink", 0.60), color=None)
        c.path([(real, 0), (real, 128)], color="accent", width=2.0)
        say(c, real, 158, f"real: {real}", color="accent")
        if c is panels[-1]:
            say(c, 69, 50, "places that agree", pos="left", gap=0)
        c.caption = name
