"""F11, Chapter 9, fig:f11-09-chapter-map. The place of the chapter in the volume and its seven stops."""

from _f11_09 import CODE, balance, card, cow, house, inch, mid, paw, plant, sack, w  # noqa: F401
from bhb.figlib import figure, tint

PARTS = [("thinking", 0.88), ("people", 0.86), ("other living things", 1.34), ("safety and misuse", 1.36), ("acting", 0.82)]
STOPS = [("a gene in", "the field"), ("safe for", "whom?"), ("who owns", "the harvest?"), ("an animal to", "fit the farm"),
         ("asking", "a village"), ("a village", "decides"), ("bringing", "back", "the lost")]
STEP = 0.77


@figure("f11-09-chapter-map", size=(w(1), 2.5), aspect="equal",
        alt="A bar of five parts at the top reads: thinking, people, other living things, safety and misuse, acting. The "
            "third part is full and marked: you are here. Below it a path has seven stops, each with a small drawing. One, a "
            "gene in the field: a plant. Two, safe for whom: a pair of scales. Three, who owns the harvest: a sack of seed. "
            "Four, an animal to fit the farm: a cow. Five, asking a village: houses. Six, a village decides: a card. Seven, "
            "bringing back the lost: a paw print with a broken outline.")
def chapter_map(c):
    inch(c)
    x = 0.015
    for k, (name, width) in enumerate(PARTS):
        c.path([(x, 2.55), (x + width, 2.55), (x + width, 2.85), (x, 2.85)], closed=True, color="ink", width=1.0,
               fill=tint("ink", 0.75) if k == 2 else "white")
        mid(c, x + width / 2, 2.7, name)
        x += width
    m = 0.015 + 0.88 + 0.86 + 0.67
    c.path([(m - 0.09, 2.41), (m, 2.51), (m + 0.09, 2.41)], closed=True, color="ink", width=0.8, fill="ink")
    mid(c, m, 2.3, "you are here")
    y, xs = 1.55, [0.36 + STEP * k for k in range(7)]
    c.segment((xs[0], 1.3), (xs[6], 1.3), color="muted", width=1.6)
    for k, x in enumerate(xs):
        c.circle((x, 1.3), 0.095, color="ink", width=1.0, fill="white")
        mid(c, x, 1.3, str(k + 1))
        for i, line in enumerate(STOPS[k]):
            mid(c, x, 1.05 - 0.165 * i, line)
    plant(c, xs[0], y, 0.95)
    balance(c, xs[1], y + 0.02, 1.0)
    sack(c, xs[2], y + 0.02, 1.05)
    cow(c, xs[3] - 0.04, y + 0.02, 0.62)
    for dx, s in ((-0.19, 0.72), (0.19, 0.72), (0.0, 1.0)):
        house(c, xs[4] + dx, y + 0.02, s)
    card(c, xs[5], y + 0.01, 1.0)
    paw(c, xs[6], y + 0.02, 1.0)
