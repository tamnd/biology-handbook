"""F2, Chapter 15, fig:henderson-hasselbalch. The pH sits at the pKa when the pair is equal, and one step away

at a ratio of ten."""

import math

from _f2_15 import CODE, w  # noqa: F401
from bhb.figlib import figure


@figure("f2-15-henderson-hasselbalch", size=(w(0.85), 2.9), aspect="auto",
        alt="A vertical pH scale with the point pKa marked in the middle. Three mixtures are drawn beside it. At the"
            " middle, where base equals acid in a one to one ratio, the pH equals pKa. One step up, where base is ten"
            " times the acid in a ten to one ratio, the pH is pKa plus one. One step down, where acid is ten times the"
            " base in a one to ten ratio, the pH is pKa minus one. A curve links the ratio to the pH, flat and gentle"
            " near the middle.")
def henderson_hasselbalch(c):
    c.axes(0, 1, 5.6, 8.4, xlabel=r"\text{fraction that is base}", ylabel=r"\mathrm{pH}",
           xticks=(0, 0.5, 1), yticks=(6, 7, 8), yticklabels=[r"$\mathrm{p}K_\mathrm{a}{-}1$",
           r"$\mathrm{p}K_\mathrm{a}$", r"$\mathrm{p}K_\mathrm{a}{+}1$"])
    c.function(lambda f: 7 + math.log10(f / (1 - f)), 0.04, 0.96, n=160, color="accent", width=1.4)
    # the three mixtures
    for f, ph, ratio in ((0.5, 7.0, "1 : 1"), (10 / 11, 8.0, "10 : 1"), (1 / 11, 6.0, "1 : 10")):
        c.point((f, ph), color="ink", r=2.2)
        c.helper((0, ph), (f, ph))
    c.label((0.5, 7.0), r"1{:}1", pos="below right", size="scriptsize", color="ink")
    c.label((10 / 11, 8.0), r"10{:}1", pos="below right", size="scriptsize", color="ink")
    c.label((1 / 11, 6.0), r"1{:}10", pos="above right", size="scriptsize", color="ink")
    c.text((0.5, 8.3), "base to acid", pos="center", size="footnotesize", color="mutedtext")
