"""C1, Chapter 7, fig:across-scales (08-across-scales.md). Five stops on a line: a virus (a ring of genes, no cell), a
bacterium (its DNA looped free, no nucleus), a yeast cell (a small walled nucleus), a human cell (a large nucleus of
folded chromosomes), and a fern cell (a huge nucleus holding about fifty times the human length). Under each, the DNA
thread length as a round word. The length does not track how complex the living thing looks. Not to scale."""

import numpy as np

from bhb.figlib import figure, tint

from _c1_07 import DNA, SKIN, read_genomes, thread_length_m

CODE = "C1"
XS = (-10.0, -5.0, 0.0, 5.0, 10.0)

# A check that the round words match numbers.yaml: both sets of the human and the fern genome.
_g = read_genomes()
assert 1.9 < 2 * thread_length_m(_g["human-genome"]) < 2.2       # about 2 m
assert 100 < 2 * thread_length_m(_g["largest-known-genome"]) < 115  # about 100 m


def wavy_loop(c, cx, cy, r, color, n=60):
    """A closed loop of DNA, drawn loose."""
    t = np.linspace(0, 2 * np.pi, n)
    rr = r * (1 + 0.18 * np.sin(5 * t))
    c.polyline(np.stack([cx + rr * np.cos(t), cy + rr * np.sin(t)], axis=1), color=color, width=1.0)


def folded(c, cx, cy, r, k):
    """k short folded chromosomes scattered in a nucleus of radius r."""
    rng = np.random.RandomState(k)
    for _ in range(k):
        a, rad = rng.rand() * 2 * np.pi, r * 0.6 * np.sqrt(rng.rand())
        x, y = cx + rad * np.cos(a), cy + rad * np.sin(a)
        c.spline([(x - 0.18, y - 0.18), (x + 0.12, y), (x - 0.06, y + 0.2)], color=DNA, width=1.4)


@figure("c1-07-across-scales", size=(4.9, 2.6),
        alt="Five stops on a line. A virus, a tiny ring of genes with no cell. A bacterium with its DNA looped free, "
            "no nucleus. A yeast cell with a small walled nucleus. A human cell with a large nucleus of folded "
            "chromosomes. A fern cell with a huge nucleus. Under each, the DNA length: a few genes, about one "
            "millimetre, about four millimetres, about two metres, about one hundred metres.")
def across_scales(c):
    c.segment((-11.5, 0), (11.5, 0), color="muted", width=0.8)
    for x in XS:
        c.segment((x, -0.15), (x, 0.15), color="muted", width=0.8)

    # 1: a virus, a tiny ring of genes, no cell.
    c.circle((XS[0], 1.0), 0.32, color=SKIN, width=1.2)
    wavy_loop(c, XS[0], 1.0, 0.16, DNA, n=30)

    # 2: a bacterium, DNA looped free, no nucleus.
    c.rounded_rect(XS[1] - 0.9, 0.5, XS[1] + 0.9, 1.6, 0.5, fill=tint(SKIN, 0.9), color=SKIN, width=1.2)
    wavy_loop(c, XS[1], 1.05, 0.4, DNA)

    # 3: a yeast cell, a small walled nucleus.
    c.circle((XS[2], 1.1), 1.0, fill=tint(SKIN, 0.95), color=SKIN, width=1.2)
    c.circle((XS[2], 1.1), 1.1, color=tint(SKIN, 0.4), width=0.9)      # the wall
    c.circle((XS[2], 1.1), 0.42, fill=tint(DNA, 0.7), color=DNA, width=1.0)

    # 4: a human cell, a large nucleus of folded chromosomes.
    c.circle((XS[3], 1.3), 1.45, fill=tint(SKIN, 0.95), color=SKIN, width=1.2)
    c.circle((XS[3], 1.3), 0.9, fill=tint(DNA, 0.82), color=DNA, width=1.1)
    folded(c, XS[3], 1.3, 0.9, 7)

    # 5: a fern cell, a huge nucleus holding about fifty times the human length.
    c.circle((XS[4], 1.4), 1.6, fill=tint(SKIN, 0.95), color=SKIN, width=1.2)
    c.circle((XS[4], 1.4), 1.3, fill=tint(DNA, 0.82), color=DNA, width=1.1)
    folded(c, XS[4], 1.4, 1.3, 16)

    names = ("virus", "bacterium", "yeast", "human cell", "fern cell")
    lengths = ("a few genes", "about 1 mm", "about 4 mm", "about 2 m", "about 100 m")
    for x, nm, ln in zip(XS, names, lengths):
        c.text((x, -0.4), nm, pos="below", size="footnotesize")
        c.text((x, -1.1), ln, pos="below", color="muted", size="footnotesize")
    c.label((0, -2.2), r"\itshape not to scale", pos="below", math=False, color="muted")
