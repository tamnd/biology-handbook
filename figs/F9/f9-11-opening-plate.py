"""F9, Chapter 11, fig:f9-11-opening-plate (index.md). The collection of 1940 in 250 squares, and one packet of 100 grains."""

from _f9_11 import GOLD, GREEN, LEAF, STRAW, WOOD, grain, rect, w, words
from bhb.figlib import figure, tint

# Thousands of samples in 1940 (Loskutov, 1999); the rest is 250 less the sum.
KINDS = [("wheat 36", 36, GOLD), ("maize 10", 10, STRAW), ("legumes 23", 23, GREEN), ("vegetables 18", 18, LEAF),
         ("fruit 12", 12, "accent"), ("forage plants 23", 23, tint(WOOD, 0.35)), ("all others 128", 128, "white")]
P = 0.36


@figure("f9-11-opening-plate", size=(w(1), 2.5), aspect="equal",
        alt="Left: 250 small squares, each for 1,000 samples: 36 wheat, 10 maize, 23 legumes, 18 vegetables, 12 fruit, "
            "23 forage plants and 128 white squares for all others. Right: an open paper packet and 100 grains in ten "
            "rows of ten.")
def opening_plate(c):
    c.view(0, 15.87, 0.75, 8.25)
    fills = [f for _, n, f in KINDS for _ in range(n)]
    assert len(fills) == 250
    x0, y0 = 0.2, 6.95
    words(c, x0, 7.75, ["250 squares, 1,000 samples each"], pos="right", color="ink")
    for k, f in enumerate(fills):
        x, y = x0 + P * (k % 25), y0 - P * (k // 25)
        rect(c, x, y - 0.29, x + 0.29, y, fill=f, color="ink" if f != "white" else "muted", width=0.45)
    for k, (name, _, f) in enumerate(KINDS):
        x, y = x0 + 3.15 * (k % 3), 2.55 - 0.72 * (k // 3)
        rect(c, x, y - 0.15, x + 0.3, y + 0.15, fill=f, color="ink" if f != "white" else "muted", width=0.6)
        words(c, x + 0.36, y, [name], pos="right")
    # the packet: a sheet that was folded in three, open
    a, b, d, e = 10.35, 15.6, 1.35, 6.95
    words(c, (a + b) / 2, 7.75, ["one packet, 100 grains"], color="ink")
    c.polygon([(a, d), (b, d), (b, e), (a, e)], fill=tint(STRAW, 0.8), color="ink", width=0.9)
    for x in (a + 0.42, b - 0.42):
        c.path([(x, d), (x, e)], color="muted", width=0.5, dash="dashed")
    c.path([(a, d + 0.45), (b, d + 0.45)], color="muted", width=0.5, dash="dashed")
    for i in range(10):
        for j in range(10):
            turn = 0.5 * (((i * 7 + j * 3) % 11) / 11 - 0.5)
            grain(c, a + 0.72 + 0.423 * i, d + 0.8 + 0.49 * j, 0.33, turn, STRAW, 0.5)
