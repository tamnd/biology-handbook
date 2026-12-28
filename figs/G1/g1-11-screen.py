"""G1, Chapter 11, fig:screen. A genetic screen in three steps: treat with a mutagen to raise the rate, breed and
look through the offspring one by one, and keep the rare ones whose phenotype has changed. The mutagen does not aim;
the choice of phenotype does.
"""

from _g1_11 import CODE, dish, worm, w  # noqa: F401
from bhb.figlib import figure


@figure("g1-11-screen", size=(w(0.9), 2.9), aspect="equal",
        alt="A genetic screen in three steps, left to right, joined by arrows. Step one, labelled treat with a"
            " mutagen: a flask of worms with a burst of rays beside it. Step two, labelled breed and look one by one: a"
            " row of many worms, most drawn straight and alike in the muted colour, with a few drawn coiled or bent in"
            " the accent colour. Step three, labelled keep the mutants: the few odd-shaped worms gathered into a small"
            " dish on their own, the normal ones left behind. A note below reads the mutagen makes many random changes;"
            " the phenotype you watch for picks the few you want.")
def screen(c):
    ymid = 2.0

    # step 1: flask with rays
    c.polygon([(0.9, ymid - 0.5), (1.7, ymid - 0.5), (1.5, ymid + 0.3), (1.1, ymid + 0.3)],
              fill="white", color="ink", width=1.0)
    worm(c, 1.3, ymid - 0.25, s=0.55, colour="muted")
    for dy in (0.25, 0.0, -0.25):
        c.arrow((0.3, ymid + 0.75 + dy * 0.8), (0.85, ymid + 0.15 + dy * 0.8), color="accent", width=0.9)
    c.text((1.3, ymid - 0.75), "treat with a mutagen", pos="below", size="footnotesize")

    c.arrow((2.0, ymid), (2.8, ymid), color="muted", width=1.0)

    # step 2: a row of offspring, most straight, a few coiled
    kinds = [False, False, True, False, False, False, True, False]
    for i, coiled in enumerate(kinds):
        col = "accent" if coiled else "muted"
        wx = 3.2 + 0.75 * i
        wy = ymid + (0.15 if i % 2 else -0.15)
        worm(c, wx, wy, s=0.75, colour=col, coiled=coiled)
    c.text((5.3, ymid - 0.75), "breed and look one by one", pos="below", size="footnotesize")

    c.arrow((9.5, ymid), (10.3, ymid), color="muted", width=1.0)

    # step 3: the kept mutants in a dish
    dish(c, 11.0, ymid, 0.6, [], colour="ink")
    worm(c, 10.8, ymid + 0.15, s=0.6, colour="accent", coiled=True)
    worm(c, 11.2, ymid - 0.18, s=0.6, colour="accent", coiled=True)
    c.text((11.0, ymid - 0.75), "keep the mutants", pos="below", size="footnotesize")

    c.text((6.0, 0.25), "the mutagen makes random changes; the phenotype you watch for picks the few you want",
           pos="center", size="footnotesize", color="mutedtext")
