"""F7, Chapter 11, fig:f7-11-four-colours. One lane, four colours: the light at the end of the gel against time.

Rule: each letter gives a bell-shaped peak. In (a) its width is 0.24 of the distance between two peaks, in (b) 0.62, with more
noise. The letters are those of the yeast gene PGK1; the light is drawn from the rule and is not a measurement."""

import numpy as np
from _f7_11 import CODE, COLOUR, PGK1, head, inch, letter, say  # noqa: F401
from bhb.figlib import figure

WAY = {"A": "solid", "C": "dashed", "G": "dotted", "T": "solid"}


def trace(c, seq, x0, y0, step, high, width, noise, seed, said):
    rng = np.random.default_rng(seed)
    t = np.linspace(-0.6, len(seq) - 0.4, len(seq) * 14)
    size = rng.uniform(0.78, 1.0, len(seq))
    for a in "ACGT":
        v = np.zeros_like(t)
        for i, b in enumerate(seq):
            if a == b:
                v += size[i] * np.exp(-((t - i) / width) ** 2 / 2)
        v += noise * np.convolve(rng.normal(0, 1, len(t)), np.ones(5) / 5, "same")
        v = np.clip(v, 0, None)
        c.polyline(np.stack([x0 + step * (t + 0.6), y0 + high * v / max(1.0, 1.15)], axis=1), color=COLOUR[a], width=1.5, dash=WAY[a])
    for i, b in enumerate(said):
        letter(c, x0 + step * (i + 0.6), y0 - 0.15, b)
    c.arrow((x0 - 0.02, y0), (x0 + step * (len(seq) + 0.45), y0), color="ink", width=0.9)
    c.arrow((x0 - 0.02, y0), (x0 - 0.02, y0 + high + 0.12), color="ink", width=0.9)


@figure(
    "f7-11-four-colours",
    size=(5.29, 3.5),
    alt=(
        "Two curves of light against time, each made of four coloured lines. (a) Early: twenty narrow peaks stand apart, and "
        "below each stands its letter, A T G T C T T T A T C T T C A A A G T T. (b) Late: the peaks are wide and run into each "
        "other. The same letters stand below, but three of them are replaced by N."
    ))
def four_colours(c):
    inch(c)
    seq = PGK1[:20]
    head(c, 0, 3.42, "(a)~Early", pos="right", gap=0)
    trace(c, seq, 0.3, 2.12, 0.236, 1.05, 0.24, 0.012, 1, seq)
    head(c, 0, 1.6, "(b)~Late", pos="right", gap=0)
    said = list(seq)
    for i in (6, 15, 16):
        said[i] = "N"
    trace(c, seq, 0.3, 0.42, 0.236, 0.95, 0.62, 0.06, 2, said)
    say(c, 5.1, 0.05, "time", pos="left", gap=0)
    for y in (2.12, 0.42):
        c.text((0.13, y + 0.5), r"\rotatebox{90}{light}")
