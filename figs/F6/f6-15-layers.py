"""F6, Chapter 15, fig:f6-15-layers (05-a-plot-built-in-layers.md). A picture grows layer by layer; the last panel is another choice."""

import numpy as np

from _f6_15 import HUE, KINDS, PALE, birds, code, lines, mark, rect, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.55
L = lines()
B = birds()


def band(kind=None, n=30):
    """The 95 percent band of the mean of a fitted line, as geom_smooth draws it (t is near 1.97 for these numbers of birds)."""
    v = np.array([b[1:] for b in B if kind in (None, b[0])])
    s, a, p, q = L[kind or "all"]
    x = np.linspace(p, q, n)
    d = v[:, 0] - v[:, 0].mean()
    e = np.sqrt(((v[:, 1] - a - s * v[:, 0]) ** 2).sum() / (len(v) - 2))
    half = 1.98 * e * np.sqrt(1 / len(v) + (x - v[:, 0].mean()) ** 2 / (d * d).sum())
    return x, a + s * x, half


@figure("f6-15-layers", size=(W, H), aspect="equal",
        alt="Four small plots. One, only two axes on an empty field, from ggplot with aes. Two, the 342 penguins as circles, "
            "squares and triangles, from geom_point. Three, one line with a pale band through all of them, from geom_smooth. "
            "Four, the same layers with the colour in the first line: three lines, one for each species.")
def layers(c):
    c.view(0, W, 0, H)
    wide, tall = 2.12, 1.18
    names = ("ggplot(birds, aes(...))", r"+ geom\_point()", r"+ geom\_smooth(...)", "colour in the first line")
    for i, name in enumerate(names):
        x0, y0 = (0.34, 2.98)[i % 2], (2.06, 0.26)[i // 2]

        def at(f, m, x0=x0, y0=y0):
            return x0 + (f - 168) / 67 * wide, y0 + (m - 2500) / 4000 * tall
        rect(c, x0, y0, x0 + wide, y0 + tall, fill=PALE, color=None)
        for f in (180, 200, 220):
            c.segment(at(f, 2500), at(f, 6500), color="white", width=0.9)
        for m in (3000, 4000, 5000, 6000):
            c.segment(at(168, m), at(235, m), color="white", width=0.9)
        say(c, x0 - 0.02, y0 + tall + 0.15, rf"\textbf{{{i + 1}}}", pos="right")
        (say if i == 3 else code)(c, x0 + 0.17, y0 + tall + 0.15, name, pos="right")
        say(c, x0 + wide / 2, y0 - 0.12, "flipper")
        say(c, x0 - 0.12, y0 + tall / 2, "mass", turn=True)
        if i:
            for kind, f, m in B:
                mark(c, *at(f, m), kind, 0.022, width=0.3)
        for kind in ((None,) if i == 2 else KINDS if i == 3 else ()):
            x, y, half = band(kind)
            up = [at(*q) for q in zip(x, y + half, strict=True)]
            down = [at(*q) for q in zip(x, y - half, strict=True)]
            c.polygon(up + down[::-1], fill=tint("ink", 0.72), color=None)
            c.segment(at(x[0], y[0]), at(x[-1], y[-1]), color="ink" if kind is None else HUE[kind], width=1.9)
