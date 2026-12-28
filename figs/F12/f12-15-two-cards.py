"""F12, Chapter 15, fig:f12-15-two-cards (section 1). How a child gets its two cards, in four steps."""

from _f12_15 import DARK, FAINT, RED, SHADE, SOFT, bust, card, w
from bhb.figlib import figure

PANELS = 4
W, H = w(1), 3.60


def parents(c, given=None):
    """Two parents at the top, each with a wet and a dry card. given: the pair of kinds that are drawn."""
    c.view(-1.27, 1.27, -0.68, 0.68)
    c.polygon([(-1.24, -0.66), (1.24, -0.66), (1.24, 0.66), (-1.24, 0.66)], fill="white", color="muted", width=0.7)
    for m, kw in ((-1, dict(hair="long", hue=DARK, shirt=SHADE)), (1, dict(hair="short", hue=SOFT, shirt=FAINT, beard=False))):
        bust(c, 0.92 * m, 0.30, 0.52, k=0.9, **kw)


def hand(c, m, up=None):
    """The two cards of a parent, beside the head towards the middle. up: the kind that is taken."""
    for i, kind in enumerate(("wet", "dry")):
        x = m * (0.46 - 0.27 * (i if m < 0 else 1 - i)) if m < 0 else 0.19 + 0.27 * i
        card(c, x, 0.40, kind, 0.86, faded=up is not None and kind == up)


def child(c, left, right, hair, hue):
    bust(c, 0.0, -0.28, 0.40, hair=hair, hue=hue, shirt=RED, k=0.85)
    card(c, -0.50, -0.42, left, 0.86)
    card(c, 0.50, -0.42, right, 0.86)


def ways(c):
    """The way of a card from the hand of a parent to the hand of the child."""


def go(c, left, right):
    xl = -0.46 if left == "wet" else -0.19
    xr = 0.19 if right == "wet" else 0.46
    c.arrow((xl, 0.20), (-0.50, -0.22), color="accent", width=1.5)
    c.arrow((xr, 0.20), (0.50, -0.22), color="accent", width=1.5)


@figure("f12-15-two-cards", size=(W, H), aspect="equal", panels=PANELS, cols=2,
        alt="Four drawings of two parents with cards. Panel a: the mother and the father each hold two cards, one with a drop and one with flakes. Panel b: one card of each has left the "
            "hand, the drop from the mother and the flakes from the father. Panel c: a child stands below with these two cards. Panel d: a second child has two cards with flakes.")
def strip(a, b, d, e):
    parents(a)
    hand(a, -1)
    hand(a, 1)
    a.caption = "two cards each"
    parents(b)
    hand(b, -1, "wet")
    hand(b, 1, "dry")
    go(b, "wet", "dry")
    card(b, -0.50, -0.42, "wet", 0.86)
    card(b, 0.50, -0.42, "dry", 0.86)
    b.caption = "one card of each, by lot"
    parents(d)
    hand(d, -1)
    hand(d, 1)
    child(d, "wet", "dry", "short", DARK)
    d.caption = "the child has two again"
    parents(e)
    hand(e, -1, "dry")
    hand(e, 1, "dry")
    go(e, "dry", "dry")
    child(e, "dry", "dry", "plaits", SOFT)
    e.caption = "the next child: a new draw"
