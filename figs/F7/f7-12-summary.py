"""F7, Chapter 12, fig:f7-12-summary. Take away, measure the rest, put back, and doubt the tool."""

from _f7_12 import BLUE, CODE, card, gene, head, inch, rod, say  # noqa: F401
from bhb.figlib import figure


W, H = 2.55, 1.5


@figure(
    "f7-12-summary",
    size=(5.29, 3.3),
    alt=(
        "Four panels. Take it away: a chromosome with a gap, and the words needed in this case. How much is left? "
        "A full bar and a short bar of 22. Put it back: four bars, high, low, high, low. Did it hit the right "
        "gene? Two different words that point to one gene."
    ))
def summary(c):
    inch(c)
    for k, title in enumerate(("Take it away", "How much is left?", "Put it back", "Did it hit the right gene?")):
        x = W / 2 + (W + 0.16) * (k % 2)
        y = -(H + 0.13) * (k // 2)
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        head(c, x, y + H / 2 - 0.17, title)
        if k == 0:
            rod(c, x - 0.95, x + 0.95, y + 0.08, 0.1)
            c.rounded_rect(x - 0.24, y - 0.01, x + 0.24, y + 0.17, 0.01, fill="white", color="series2", width=1.2, dash="dashed")
            say(c, x, y - 0.42, "needed in this case")
        elif k == 1:
            low = y - 0.28
            for dx, v in ((-0.45, 100), (0.45, 22)):
                c.rounded_rect(x + dx - 0.2, low, x + dx + 0.2, low + 0.6 * v / 100, 0.005, fill="series1", color="ink", width=0.8)
                say(c, x + dx + 0.24, low + 0.6 * v / 100 - (0.08 if v > 50 else 0.0), str(v), pos="right", gap=0)
            c.segment((x - 0.95, low), (x + 0.95, low), width=0.8)
            say(c, x - 0.45, y - 0.47, "before")
            say(c, x + 0.45, y - 0.47, "after")
        elif k == 2:
            low = y - 0.28
            for j, v in enumerate((51.3, 1, 45, 1)):
                a = x - 0.84 + 0.56 * j
                c.rounded_rect(a - 0.17, low, a + 0.17, low + 0.62 * v / 55 + 0.01, 0.005, fill=BLUE, color="ink", width=0.8)
                say(c, a, y - 0.47, ("with", "without", "back", "empty")[j])
            c.segment((x - 1.1, low), (x + 1.1, low), width=0.8)
        else:
            rod(c, x - 1.0, x + 1.0, y - 0.1, 0.08)
            gene(c, x - 0.5, x + 0.5, y - 0.1, 0.16)
            for s, words, color in ((-1, "word 1", "ink"), (1, "word 2", "series2")):
                c.segment((x + s * 0.62 - 0.27, y + 0.18), (x + s * 0.62 + 0.27, y + 0.18), color=color, width=2.4)
                say(c, x + s * 0.62, y + 0.33, words, color=color)
                c.arrow((x + s * 0.5, y + 0.13), (x + s * 0.28, y + 0.01), color=color, width=1.1)
            say(c, x, y - 0.42, "the same result?")
