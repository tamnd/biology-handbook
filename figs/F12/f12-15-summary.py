"""F12, Chapter 15, fig:f12-15-summary (summary.md). One of two, cards and table, and a risk that is no verdict."""

from _f12_15 import RED, SOFT, bust, card, head, say, table_icon, w
from bhb.figlib import figure

W, H, LOW = w(1), 2.40, 0.12
A, B = 1.80, 3.56
ILL = 7


@figure("f12-15-summary", size=(W, H - LOW), aspect="equal",
        alt="Three panels. One of two: a card with a drop and a card with flakes, and a child under them. Cards and table: a row of cards, a plus sign and a table with a pot. A risk: 100 small "
            "circles, 7 of them filled.")
def summary(c):
    c.view(0, W, LOW, H)
    for x in (A, B):
        c.segment((x, LOW + 0.04), (x, H - 0.06), color="light", width=0.8)
    for x0, x1, t in ((0, A, "One of two"), (A, B, "Cards and table"), (B, W, "A raised risk")):
        head(c, (x0 + x1) / 2, H - 0.13, t)
    m = A / 2
    for s, kind in ((-1, "wet"), (1, "dry")):
        card(c, m + 0.36 * s, 1.84, kind, 0.95)
        c.arrow((m + 0.36 * s, 1.61), (m + 0.20 * s, 1.40), color="accent", width=1.4)
    bust(c, m, 1.07, 0.50, hair="short", hue=SOFT, shirt=RED, k=0.9)
    say(c, m, 0.42, "one card from each")
    say(c, m, 0.24, "parent, by lot")
    m = (A + B) / 2
    for i in range(6):
        card(c, m - 0.575 + 0.23 * i, 1.84, "wet" if i in (0, 3, 4) else "dry", 0.72)
    c.segment((m - 0.08, 1.50), (m + 0.08, 1.50), color="ink", width=1.8)
    c.segment((m, 1.42), (m, 1.58), color="ink", width=1.8)
    table_icon(c, m, 0.62, 0.62)
    say(c, m, 0.42, "height: many genes,")
    say(c, m, 0.24, "food and health")
    m = (B + W) / 2
    for i in range(100):
        u, v = m - 0.585 + 0.13 * (i % 10), 1.91 - 0.13 * (i // 10)
        c.circle((u, v), 0.046, fill="accent" if i in range(ILL) else "white", color="ink", width=0.8)
    say(c, m, 0.42, "7 or 8 of 100 have it,")
    say(c, m, 0.24, "about 92 do not")
