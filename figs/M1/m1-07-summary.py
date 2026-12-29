"""M1, Chapter 7, fig:m1-07-summary. Three ways to be strong, on three cards."""

import numpy as np

from _m1_07 import curve, head, inch, rope, say, sh, sheets, tendon, tint, w, wavy
from bhb.figlib import figure

W, H = w(1), 3.02
CW, SPACE = 1.65, 0.13


@figure("m1-07-summary", size=(W, H), aspect="equal",
        alt="Three cards side by side. Card 1, collagen: a rope of three strands, with the words: glycine at each third place. Card 2, keratin: two coiled helices, with the "
            "words: an oily stripe, tied by sulfur. Card 3, silk: stacked sheets with loose chains between them, with the words: small side chains, closely packed. Under "
            "each card stands a thing: a tendon, a hair, a cocoon.")
def summary(c):
    inch(c, W, H)
    cards = [("1  collagen", ("glycine at each", "third place"), "tendon"), ("2  keratin", ("an oily stripe,", "tied by sulfur"), "hair"),
             ("3  silk", ("small side chains,", "closely packed"), "cocoon")]
    top, low = H - 0.03, 1.13
    for k, (name, words, thing) in enumerate(cards):
        x0 = 0.02 + k * (CW + SPACE)
        x = x0 + CW / 2
        c.rounded_rect(x0, low, x0 + CW, top, 0.10, fill="white", color="muted", width=0.9)
        head(c, x, top - 0.18, name)
        for j, line in enumerate(words):
            say(c, x, low + 0.44 - 0.23 * j, line)
        say(c, x, 0.14, thing)
    y = 2.18
    x = 0.02 + CW / 2
    rope(c, x - 0.68, x + 0.68, y, 0.13, 0.95, 1, width=6.0, casing=1.0)
    x += CW + SPACE
    rope(c, x - 0.68, x + 0.68, y, 0.15, 1.15, -1, [tint("ink", 0.15), tint("ink", 0.60)], 8.0, 1.2, start=30)
    x += CW + SPACE
    for m in (-1, 1):
        sheets(c, x + 0.40 * m, y, 0.62, 4, "accent")
    for j, yy in enumerate((-0.12, 0.04, 0.12)):
        c.path(wavy(x - 0.15, x + 0.15, y + yy, 0.022, 2 + 0.5 * j), color="protein", width=1.1)
        c.path(wavy(x - 0.74, x - 0.65, y + yy, 0.015, 1), color="protein", width=1.1)
        c.path(wavy(x + 0.65, x + 0.74, y + yy, 0.015, 1), color="protein", width=1.1)
    # the three things
    y = 0.62
    tendon(c, 0.02 + CW / 2, y, 1.0)
    x = 0.02 + CW / 2 + CW + SPACE
    for d, wide in ((0.0, 3.0), (0.14, 2.2), (-0.13, 2.2)):
        c.path(curve([(x - 0.62, y - 0.10 + d), (x - 0.25, y + 0.10 + d), (x + 0.18, y - 0.06 + 0.6 * d), (x + 0.62, y + 0.12 + 0.4 * d)]), color="ink", width=wide)
    x += CW + SPACE
    rs = sh.rng("m1-07-cocoon")
    body = sh.blob(0.42, 0.23, rough=0, n=80, power=2.3) + (x, y)
    c.path(body, closed=True, fill=tint("membrane", 0.86), color="membrane", width=1.2)
    for _ in range(9):
        a = rs.rand() * 2 * np.pi
        p = np.array([[0.36 * np.cos(a + t) * f, 0.18 * np.sin(a + t) * f] for t, f in ((0, 0.95), (0.9, 0.55), (2.0, 0.75), (3.0, 0.9))])
        c.path(curve(p) + (x, y), color=tint("membrane", 0.45), width=0.8)
    c.path(curve([(x + 0.41, y - 0.03), (x + 0.55, y - 0.16), (x + 0.66, y - 0.02), (x + 0.78, y - 0.14)]), color="membrane", width=1.0)
