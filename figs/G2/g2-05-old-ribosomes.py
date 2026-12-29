"""G2, Chapter 5, fig:g2-05-old-ribosomes. The test of 1961: which ribosomes carry the new RNA? A sketch after Figure 6 of
Brenner, Jacob and Meselson (1961): the new RNA has its peak near drop 43, the light ribosomes have theirs near drop 52."""

import numpy as np
from _g2_05 import CODE, PALE, RNA, inch, say  # noqa: F401
from bhb.figlib import BACK, figure


def peak(x, m, s, h):
    return h * np.exp(-(((x - m) / s) ** 2) / 2)


@figure(
    "g2-05-old-ribosomes",
    size=(5.29, 2.35),
    alt=(
        "Two graphs side by side, with drops from the tube on the horizontal axis, heavy at the left and light at the right. A grey hill at the right in both graphs is the light "
        "ribosomes. In graph a, the new ribosomes that were expected, the orange line of the new RNA has its hill in the same place as the grey one. In graph b, what was seen, the orange "
        "hill stands at the left of the grey one, at the place of the old heavy ribosomes."
    ))
def old_ribosomes(c):
    inch(c)
    xs = np.linspace(30, 60, 121)
    for k, (title, m) in enumerate((("(a)~if ribosomes were new", 52), ("(b)~what was seen", 43))):
        x0, w, h = 0.25 + 2.65 * k, 2.2, 1.25

        def at(x, y, x0=x0, w=w, h=h):
            return x0 + (x - 30) / 30 * w, 0.0 + y * h

        c.path([at(30, 0), *[at(x, y) for x, y in zip(xs, peak(xs, 52, 2.0, 0.72), strict=True)], at(60, 0)], fill=PALE, color="muted", width=1.2, closed=True, layer=BACK)
        c.path([at(x, y) for x, y in zip(xs, 0.03 + peak(xs, m, 2.1, 0.88), strict=True)], color=RNA, width=2.0)
        c.arrow(at(30, 0), (x0 + w + 0.08, 0), width=0.8)
        c.arrow(at(30, 0), (x0, h + 0.15), width=0.8)
        say(c, x0 + 0.02, -0.13, "heavy", pos="right", gap=0)
        say(c, x0 + w + 0.02, -0.13, "light", pos="left", gap=0)
        c.text((x0 + 0.05, h + 0.42), title, pos="right", gap=0)
        c.text((x0 + w / 2, -0.36), "drops from the tube")
    a = 0.25
    c.text((a + 0.62, 0.72), "new RNA")
    c.path([(a + 0.93, 0.72), (a + 1.42, 0.72)], width=0.6)
    b = 2.9
    c.text((b + 0.42, 1.2), "new RNA", pos="center")
    c.text((b + 1.85, 1.08), "light ribosomes", pos="center")
