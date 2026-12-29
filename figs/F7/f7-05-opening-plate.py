"""F7, Chapter 5, fig:f7-05-opening-plate. Muddy water after an hour in a jar and after five minutes in a rotor."""

import numpy as np
from _f7_05 import CODE, GLASS, MUD, SAND, SHADE, SILT, TEA, WATER, Tube, inch, lines, lump, say  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.tikz import MAIN


@figure(
    "f7-05-opening-plate",
    size=(5.29, 3.5),
    alt=(
        "On the left a wide jar with a layer of sand, a layer of finer grains and brown water above them, one hour on "
        "the table. On the right a thin tube with a pointed bottom, a small brown lump in the point and clear water "
        "above it, five minutes in the rotor."
    ))
def plate(c):
    inch(c)
    rng = np.random.default_rng(4)
    x0, x1, y0, y1 = 0.12, 1.92, 0.5, 3.16
    # the jar
    c.rounded_rect(x0, y0, x1, y0 + 2.28, 0.09, fill=TEA, color=None)
    c.polygon([(x0, y0 + 1.5), (x1, y0 + 1.5), (x1, y0 + 2.28), (x0, y0 + 2.28)], fill=TEA, color=None, width=0)
    c.rounded_rect(x0, y0, x1, y0 + 0.74, 0.09, fill=SILT, color=None)
    c.polygon([(x0, y0 + 0.66), (x1, y0 + 0.66), (x1, y0 + 0.75), (x0, y0 + 0.75)], fill=SILT, color=None, width=0)
    c.rounded_rect(x0, y0, x1, y0 + 0.44, 0.09, fill=SAND, color=None)
    c.polygon([(x0, y0 + 0.36), (x1, y0 + 0.36), (x1, y0 + 0.44), (x0, y0 + 0.44)], fill=SAND, color=None, width=0)
    grains = []
    for j in range(5):
        for i in range(19):
            x = x0 + 0.075 + 0.0915 * (i + 0.5 * (j % 2)) + rng.uniform(-0.012, 0.012)
            if x < x1 - 0.04:
                grains.append(lump(rng, x, y0 + 0.055 + 0.082 * j + rng.uniform(-0.01, 0.01), 0.036))
    c.shapes(grains, fill="#EAD7AE", color="#9B7C46", width=0.5, layer=MAIN)
    c.stipple(np.stack([rng.uniform(x0 + 0.04, x1 - 0.04, 420), rng.uniform(y0 + 0.47, y0 + 0.73, 420)], axis=1), 0.017, color="#6E4A26", layer=MAIN)
    high = rng.uniform(0, 1, 420) ** 1.25
    c.stipple(np.stack([rng.uniform(x0 + 0.04, x1 - 0.04, 420), y0 + 0.78 + 1.46 * high], axis=1), 0.012, color="#8A6138", layer=MAIN)
    c.rounded_rect(x0, y0, x1, y1 - 0.18, 0.09, color=GLASS, width=1.4)
    c.rounded_rect(x0 - 0.03, y1 - 0.2, x1 + 0.03, y1 + 0.04, 0.04, fill=SHADE, color=GLASS, width=1.2)
    c.segment((x0 - 0.1, y0 - 0.03), (5.1, y0 - 0.03), color="muted", width=1.6)
    # the tube, in a small stand
    t = Tube(4.35, y0 + 0.03, 0.56, 2.5, cone=0.34)
    t.fill(c, 0, 2.18, WATER)
    t.fill(c, 0, 0.3, MUD)
    spots = [(t.x + u, t.y + v) for u, v in zip(rng.uniform(-0.2, 0.2, 260), rng.uniform(0.01, 0.29, 260), strict=True)]
    c.stipple([p for p in spots if t.holds(*p, rim=0.014)], 0.016, color="#4F3215", layer=MAIN)
    t.draw(c, width=1.4, lid=True)
    for v in (0.95, 1.95):
        for s in (-1, 1):
            c.rounded_rect(*sorted((t.x + s * 0.31, t.x + s * 0.52))[:1], t.y + v - 0.045, sorted((t.x + s * 0.31, t.x + s * 0.52))[1], t.y + v + 0.045, 0.02, fill="#EFE7DA", color="muted", width=0.8)
    for s in (-1, 1):
        c.rounded_rect(t.x + s * 0.55 - 0.05, y0, t.x + s * 0.55 + 0.05, y0 + 2.2, 0.02, fill="#EFE7DA", color="muted", width=0.8)
    # words
    for y, words in ((y0 + 1.55, "brown water"), (y0 + 0.6, "finer grains"), (y0 + 0.22, "sand")):
        c.segment((x1 + 0.03, y), (x1 + 0.17, y), color="muted", width=0.8)
        say(c, x1 + 0.2, y, words, pos="right", gap=0)
    for y, words, w in ((y0 + 1.55, "clear water", 0.24), (y0 + 0.17, "lump", 0.09)):
        c.segment((3.62, y), (t.x - w, y), color="muted", width=0.8)
        say(c, 3.59, y, words, pos="left", gap=0)
    say(c, (x0 + x1) / 2, 0.24, "one hour on the table")
    say(c, t.x, 0.24, "five minutes in the rotor")
