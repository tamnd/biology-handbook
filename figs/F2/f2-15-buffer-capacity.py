"""F2, Chapter 15, fig:buffer-capacity. A buffer is strongest at its pKa and useful within one step of it."""

from _f2_15 import CODE, w  # noqa: F401
from bhb.figlib import figure

PKA = 7.0


def cap(x):
    a = 10 ** ((x - PKA) / 2)
    return 4.0 / (a + 1 / a) ** 2


@figure("f2-15-buffer-capacity", size=(w(0.85), 2.7), aspect="auto",
        alt="A graph with pH along the bottom and buffer capacity up the side. A single hump rises to a peak and"
            " falls away on both sides. The peak sits above the point marked pKa on the horizontal axis. A shaded"
            " band one pH step wide on each side of the peak, from pKa minus one to pKa plus one, is marked the useful"
            " range. Outside the band the curve is low, marked one partner too scarce. The curve is schematic.")
def buffer_capacity(c):
    c.axes(4, 10, 0, 1.2, xlabel=r"\mathrm{pH}", ylabel=r"\text{buffer capacity}",
           xticks=(PKA,), xticklabels=[r"$\mathrm{p}K_\mathrm{a}$"], yticks=())
    # the useful range, one step each side of the peak
    c.region([(6, 0), (8, 0), (8, 1.1), (6, 1.1)], color="accent", k=0.16)
    c.text((7, 1.18), "the useful range", pos="above", size="footnotesize", color="mutedtext")
    c.function(cap, 4, 10, n=180, color="accent", width=1.5)
    c.helper((PKA, 0), (PKA, 1.0))
    c.text((4.9, 0.18), "one partner too scarce", pos="center", size="scriptsize", color="mutedtext")
