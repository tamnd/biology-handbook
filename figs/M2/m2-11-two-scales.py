"""M2, Chapter 11, fig:m2-11-two-scales. The milestone: one balance with all atoms, one with the atoms of the fat only.

The area of a block goes with its mass, and the fractions come from the masses of the atoms (C55H104O6 + 78 O2)."""

from _m2_11 import inch, lines
from bhb.figlib import figure, tint

K = 0.026  # square inches for each kilogram


def balance(c, x, y, half, pan):
    """An equal-armed balance; its pans are at the height y."""
    top = y + 1.22
    c.polygon([(x - 0.24, y - 0.42), (x + 0.24, y - 0.42), (x + 0.05, y - 0.3), (x - 0.05, y - 0.3)], fill="ink", color="ink", width=0.5)
    c.segment((x, y - 0.32), (x, top + 0.08), width=2.2)
    c.segment((x - half, top), (x + half, top), width=2.0)
    c.circle((x, top), 0.05, n=24, fill="white", color="ink", width=1.2, layer=5)
    for s in (-1, 1):
        a = x + s * half
        c.path([(a - pan, y), (a, top), (a + pan, y)], color="muted", width=0.8, layer=1)
        c.segment((a - pan - 0.03, y), (a + pan + 0.03, y), width=2.4)


def block(c, x, y, kg, words, own=0.0, wide=None):
    """A block with its left foot at x; `own` is the part of its mass that comes from the fat. Gives back its width."""
    w = wide or (kg * K) ** 0.5
    h = kg * K / w
    c.polygon([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], fill="white", color="ink", width=0.9, layer=2)
    if own:
        k = own / kg * h
        c.polygon([(x, y), (x + w, y), (x + w, y + k), (x, y + k)], fill=tint("accent", 0.45), color="accent", width=0.9, layer=3)
        c.path([(x, y), (x + w, y), (x + w, y + h), (x, y + h)], closed=True, color="ink", width=0.9, layer=4)
    if words:
        lines(c, (x + w / 2, y + h / 2 if own == kg else y + h * (1 + own / kg) / 2), words)
    return w


@figure(
    "m2-11-two-scales",
    size=(5.28, 2.95),
    alt=(
        "Two balances with level beams. Balance a: on the left pan a coloured block, 10 kilograms of fat, and a white block, 29 kilograms"
        " of oxygen. On the right pan a block of 28 kilograms of carbon dioxide, less than a third of it coloured, and a block of 11"
        " kilograms of water, about a seventh of it coloured. Balance b: on the left pan 10 kilograms of fat, on the right pan a block"
        " of 8.4 kilograms that leaves as gas and a small block of 1.6 kilograms that leaves as water, all coloured."
    ))
def scales(c):
    inch(c)
    y = 0.0
    balance(c, 1.55, y, 0.8, 0.72)
    w = block(c, 0.04, y + 0.02, 10, "10 kg|fat", own=10)
    block(c, 0.04 + w + 0.04, y + 0.02, 29, "29 kg|oxygen")
    w = block(c, 1.64, y + 0.02, 28, "28 kg|carbon|dioxide", own=8.4)
    block(c, 1.64 + w + 0.04, y + 0.02, 11, "11 kg|water", own=1.6)
    c.label((0.75, y - 0.16), r"\mathrm{C_{55}H_{104}O_6 + 78\,O_2}", pos="center")
    c.label((2.35, y - 0.16), r"\mathrm{55\,CO_2 + 52\,H_2O}", pos="center")
    c.text((1.55, y - 0.62), "(a)~all atoms")
    x = 4.25
    balance(c, x, y, 0.5, 0.42)
    block(c, x - 0.5 - 0.27, y + 0.02, 10, "10 kg|fat", own=10)
    w = block(c, x + 0.13, y + 0.02, 8.4, "8.4 kg", own=8.4)
    block(c, x + 0.13 + w + 0.03, y + 0.02, 1.6, "", own=1.6)
    lines(c, (x + 0.5, y - 0.21), "8.4 kg as gas|1.6 kg as water")
    c.text((x, y - 0.62), "(b)~the atoms of the fat")
