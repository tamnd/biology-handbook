"""M2, Chapter 14, fig:m2-14-summary. From six parents and from food to the letters, and from the letters to uric acid."""

from _m2_14 import card, inch, lines, needles, ring, sugar
from _m2_14 import PURINE
from bhb.figlib import figure, tint


@figure(
    "m2-14-summary",
    size=(5.3, 3.35),
    alt=(
        "A flow from left to right and back. Six parents of the map give eleven amino acids by short ways; food gives nine, in"
        " colour, because the long ways are lost. Amino acids, carbon dioxide and one carbon at a time on THF give the rings of"
        " the letters. The letters go to RNA and DNA. A letter falls apart into its base; the base goes back to a letter in one"
        " step, or on to uric acid, which has little room in water and can form crystals."
    ))
def summary(c):
    inch(c)
    card(c, 0.0, 2.55, 1.2, 3.1)
    lines(c, (0.6, 2.825), "six parents|on the map")
    card(c, 0.0, 1.65, 1.2, 2.2, color="accent")
    lines(c, (0.6, 1.925), "food made|by plants", color="accent")
    card(c, 1.95, 1.65, 2.95, 3.1, color="ink", width=1.0)
    c.text((2.45, 2.92), "amino acids")
    for k in range(20):
        on = k >= 11
        p = (2.13 + 0.16 * (k % 5), 2.68 - 0.2 * (k // 5) - (0.12 if on else 0))
        if 10 <= k:
            p = (2.13 + 0.16 * ((k - (0 if k < 11 else 11)) % 5), 2.28 if k == 10 else 2.02 - 0.2 * ((k - 11) // 5))
        c.circle(p, 0.055, n=20, fill="accent" if on else "ink", color="accent" if on else "ink", width=0.5)
    c.arrow((1.22, 2.82), (1.92, 2.82), width=1.3)
    c.label((1.57, 2.84), "11", pos="above")
    c.arrow((1.22, 1.925), (1.92, 1.925), color="accent", width=1.6)
    c.label((1.57, 1.945), "9", pos="above", color="accent")
    c.arrow((2.97, 2.375), (3.93, 2.375), width=1.3)
    lines(c, (3.44, 2.68), "one carbon|on THF")
    card(c, 3.95, 1.65, 5.2, 3.1, color="ink", width=1.0)
    c.text((4.57, 2.92), "letters")
    tones = {n: (tint("muted", 0.7), "ink", "ink") for n in PURINE}
    p = ring(c, (4.52, 2.42), 0.2, tones, letters=False, r=0.055)
    s = p["N9"] + (0.05, -0.25)
    c.segment(p["N9"], s, width=1.1, layer=3)
    sugar(c, s, 0.115)
    card(c, 3.95, 0.35, 4.75, 0.9)
    lines(c, (4.35, 0.625), "a free|base")
    c.arrow((4.2, 1.63), (4.2, 0.93), color="muted", width=1.4)
    c.arrow((4.55, 0.92), (4.55, 1.62), color="accent", width=2.0)
    lines(c, (4.64, 1.27), "one step|back", pos="right", align="left", color="accent")
    card(c, 2.1, 0.35, 3.0, 0.9)
    c.text((2.55, 0.625), "uric acid")
    c.arrow((3.93, 0.625), (3.03, 0.625), color="muted", width=1.4)
    card(c, 0.0, 0.25, 1.2, 1.15)
    needles(c, 0.6, 0.86, 0.95, seed=5, n=9)
    c.text((0.6, 0.42), "a crystal")
    c.arrow((2.08, 0.625), (1.23, 0.625), color="muted", width=1.4, dash="densely dashed")
    c.text((1.66, 0.8), "above the limit", color="muted")
