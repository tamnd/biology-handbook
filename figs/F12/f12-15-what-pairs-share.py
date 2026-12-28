"""F12, Chapter 15, fig:f12-15-what-pairs-share (section 4). Four kinds of pairs: how many cards they share, and whether they share a home."""

from _f12_15 import RED, bust, head, house, say, w
from bhb.figlib import figure

W, H = w(1), 3.14
ROW, TOP = 0.70, 2.72
KID = dict(k=0.75)
SAME = {"identical": range(8), "half": (0, 3, 4, 6), "none": ()}
HALF2 = (1, 2, 4, 7)


def cards(c, x, y, shared):
    """Two rows of eight small cards, one row for each of the pair. A filled card is one that both hold."""
    for r in (0, 1):
        for i in range(8):
            u, v = x + 0.155 * i, y + (0.115 if r == 0 else -0.115)
            on = i in shared
            c.polygon([(u - 0.055, v - 0.085), (u + 0.055, v - 0.085), (u + 0.055, v + 0.085), (u - 0.055, v + 0.085)], fill=RED if on else "white", color="ink" if on else "muted", width=0.8)
            if on:
                c.circle((u, v), 0.018, fill="ink", color=None)


@figure("f12-15-what-pairs-share", size=(W, H), aspect="equal",
        alt="A table of four pairs of people. Identical twins who grow up together share all eight cards and one house. Non-identical twins share about half of the cards and one house. An adopted "
            "child and a child of the same house share no card of the family and one house. A parent and a child who live apart share half of the cards and have two houses.")
def pairs(c):
    c.view(0, W, 0, H)
    head(c, 1.10, H - 0.12, "the pair")
    head(c, 3.13, H - 0.12, "cards")
    head(c, 4.60, H - 0.12, "home")
    c.segment((0.04, H - 0.27), (W - 0.04, H - 0.27), color="ink", width=1.0)
    rows = [("identical", "twins (one egg)", SAME["identical"], 1, (dict(hair="plaits", hue="ink", brow=2.0), dict(hair="plaits", hue="ink", brow=2.0))),
            ("other", "twins (two eggs)", SAME["half"], 1, (dict(hair="short", hue="ink"), dict(hair="long", hue=RED))),
            ("one of them", "adopted", SAME["none"], 1, (dict(hair="short", hue="ink", brow=2.0), dict(hair="curls", hue=RED))),
            ("child, parent", "apart", HALF2, 2, (dict(hair="long", hue="ink"), dict(hair="short", hue="ink", beard=True)))]
    for i, (one, two, shared, homes, kids) in enumerate(rows):
        y = TOP - ROW * i - 0.26
        for x, kw in zip((0.26, 0.68), kids, strict=True):
            bust(c, x, y + 0.08, 0.36, shirt="white", **KID, **kw)
        say(c, 1.02, y + 0.10, one, pos="right")
        say(c, 1.02, y - 0.10, two, pos="right")
        cards(c, 2.59, y, shared)
        if homes == 1:
            house(c, 4.60, y - 0.24, 0.48)
        else:
            house(c, 4.32, y - 0.22, 0.42, filled=True)
            house(c, 4.88, y - 0.22, 0.42, filled=False)
        if i < 3:
            c.segment((0.04, y - 0.35), (W - 0.04, y - 0.35), color="light", width=0.7)
