"""F9, Chapter 1, fig:f9-01-whale-view. How far each method of counting reaches from the edge of the fixed ice (Albert 2000)."""

import random

from _f9_01 import CODE, GREY, PALE, WATER, rect, small_whale, w, words  # noqa: F401
from bhb.figlib import figure, tint

X0, K = 2.6, 0.63          # the edge of the fixed ice, and the units of the drawing for one kilometre


def km(d):
    return X0 + K * d


@figure("f9-01-whale-view", size=(w(1), 3.35), aspect="equal",
        alt="A map view to scale, 0 to 20 kilometres from the edge of the fixed ice. Bars show how far each method reaches:"
            " observers 3 kilometres, hydrophones in 1982 10 kilometres, later 15 to 20 kilometres. Whales are spread"
            " over the whole width, and only a few lie in the band that the observers see.")
def whale_view(c):
    c.view(0, 15.87, 0, 10.05)
    y0, y1 = 4.95, 9.95
    rect(c, X0, y0, km(20), y1, fill=PALE, color="muted", width=0.6)
    rect(c, X0, y0, km(3), y1, fill=tint("accent", 0.72), color="accent", width=0.8)
    c.polygon([(0.1, y0), (X0, y0), (X0, y1), (0.1, y1)], fill="white", width=1.0)
    words(c, 1.35, 7.45, ["fixed", "ice"], 0.5, color="ink")
    rng = random.Random(4)
    spots = []
    while len(spots) < 24:
        d, y = rng.uniform(0.7, 19.4), rng.uniform(y0 + 0.65, y1 - 0.6)
        if len([1 for e, _ in spots if e < 3]) >= 3 and d < 3.8:
            continue
        if 2.3 < d < 3.8:
            continue
        if all(abs(km(d) - km(e)) > 0.62 or abs(y - v) > 1.25 for e, v in spots):
            spots.append((d, y))
    for d, y in spots:
        small_whale(c, km(d), y, 0.46, 90 + rng.uniform(-12, 12))
    for d in (0, 5, 10, 15, 20):
        c.segment((km(d), y0), (km(d), y0 - 0.16), color="ink", width=0.9)
        c.text((km(d), y0 - 0.48), str(d), pos="center", size="footnotesize")
    c.text((km(10), 3.88), "\\strut kilometres from the edge of the fixed ice", pos="center", size="footnotesize")
    rect(c, X0, 2.55, km(3), 3.15, fill="accent")
    c.text((km(3) + 0.2, 2.85), "\\strut seen by the observers: 3 km", pos="right", size="footnotesize")
    rect(c, X0, 1.45, km(10), 2.05, fill=GREY)
    c.text((km(10) + 0.2, 1.75), "\\strut heard in 1982: 10 km", pos="right", size="footnotesize")
    rect(c, X0, 0.35, km(15), 0.95, fill=GREY)
    c.path([(km(15), 0.35), (km(20), 0.35), (km(20), 0.95), (km(15), 0.95)], color="ink", width=0.9, dash="dashed")
    c.text(((X0 + km(15)) / 2, 0.65), "\\strut heard later: 15 to 20 km", pos="center", size="footnotesize", color="ink")
