"""F6, Chapter 6, fig:f6-06-known-answer (01-a-known-answer-first.md). A balance and a function, each checked with a
known answer."""

from _f6_06 import GLASS, balance, head, say, tile, w
from bhb.figlib import figure, tint

W, H = w(1), 2.62


def known(c, y, value, words):
    head(c, 3.21, y, "=")
    c.rounded_rect(3.42, y - 0.29, 5.20, y + 0.29, 0.06, fill="white", color="ink", width=1.4)
    head(c, 3.66, y, value)
    say(c, 3.86, y, words, pos="right")


@figure("f6-06-known-answer", size=(W, H), aspect="equal",
        alt="Two rows that match. In the upper row a brass weight marked 5 g stands on a balance whose display shows 5.00, and an equals sign leads to the known answer 5. In the lower row the four letters T, C, G, A go into a box named "
            "gcFraction. Out of it comes 0.5, and an equals sign leads to the known answer 0.5, two of four.")
def known_answer(c):
    c.view(0, W, 0, H)
    # the balance
    y = 1.28
    g = balance(c, 2.07, y, 1.32)
    c.text(tuple(g.mean(axis=0)), r"\strut\texttt{5.00}")
    say(c, 2.07, y + 0.47 * 1.32 + 0.165, "5 g")
    known(c, y + 0.27, "5", "the weight is known")
    c.segment((0.10, 1.10), (W - 0.10, 1.10), color="light", width=0.8)
    # the function
    y = 0.55
    for i, letter in enumerate("TCGA"):
        tile(c, 0.22 + 0.30 * i, y, letter)
    c.arrow((1.31, y), (1.55, y), width=1.2)
    c.rounded_rect(1.59, y - 0.24, 2.55, y + 0.24, 0.07, fill=GLASS, color="ink", width=1.1)
    c.text((2.07, y), r"\strut\texttt{gcFraction}")
    c.arrow((2.59, y), (2.80, y), width=1.2)
    c.text((2.97, y), r"\strut\texttt{0.5}")
    known(c, y, "0.5", "two of four")
