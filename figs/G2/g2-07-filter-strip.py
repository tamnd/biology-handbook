"""G2, Chapter 7, fig:g2-07-filter-strip. The filter test with one word of three letters, in four steps."""

import math

from _g2_07 import CODE, PALE, PLUM, RED, RNA, SHADE, card, codon, head, inch, ribosome, trna  # noqa: F401
from bhb.figlib import BACK, figure, tint

PANELS = 4
W = 1.27
FILLS = (tint("series1", 0.6), tint("series3", 0.6), tint("series4", 0.6))


def word(c, x, y):
    c.segment((x - 0.17, y), (x + 0.17, y), color=RNA, width=2.0)
    for dx in (-0.12, 0, 0.12):
        c.text((x + dx, y + 0.075), r"\smash{U}\vphantom{H}")


def loaded(c, x, y):
    """A ribosome with the word on its small part and the right transfer RNA on the word."""
    c.rounded_rect(x - 0.33, y - 0.24, x + 0.33, y - 0.02, 0.1, fill=SHADE, color="ink", width=0.9)
    c.rounded_rect(x - 0.42, y + 0.0, x + 0.42, y + 0.68, 0.24, fill=PALE, color="ink", width=0.9)
    word(c, x - 0.05, y + 0.01)
    trna(c, x - 0.05, y + 0.19, 0.8, fill=RED, star=True)


@figure(
    "g2-07-filter-strip",
    size=(5.29, 2.1),
    alt=(
        "Four panels. Mix: a grey ribosome of two round parts, a short strip with three letters U, and four L-shaped "
        "transfer RNAs with coloured beads, one of them red with a star. Pair: the strip lies on the small part of the "
        "ribosome and the L-shaped RNA with the red bead stands on it. Filter: the ribosome with its RNA lies on a dashed "
        "line, and two L-shaped RNAs have passed below it. Count: a film with the ribosome under a counter with a dial."
    ))
def filter_strip(c):
    inch(c)
    for k, title in enumerate(("Mix", "Pair", "Filter", "Count")):
        x = k * 1.34
        card(c, x - W / 2, -0.95, x + W / 2, 0.8)
        head(c, x, 0.95, f"{k + 1} {title}")
    # mix
    ribosome(c, -0.17, -0.02, 0.75)
    word(c, 0.38, 0.12)
    trna(c, -0.5, -0.8, 0.8, fill=FILLS[0])
    trna(c, 0.1, -0.8, 0.8, fill=RED, star=True)
    trna(c, 0.2, -0.3, 0.7, fill=FILLS[1])
    trna(c, -0.5, 0.44, 0.7, fill=FILLS[2])
    # pair
    loaded(c, 1.34, -0.25)
    # filter
    loaded(c, 2.68, 0.02)
    c.segment((2.68 - 0.56, -0.26), (2.68 + 0.56, -0.26), color="ink", width=2.0, dash="dashed")
    trna(c, 2.68 - 0.45, -0.83, 0.75, fill=FILLS[0])
    trna(c, 2.68 + 0.12, -0.83, 0.75, fill=FILLS[1])
    # count
    x = 4.02
    c.rounded_rect(x - 0.42, 0.2, x + 0.42, 0.7, 0.05, fill=PALE, color="ink", width=1.0)
    c.arc((x, 0.32), 0.26, 20, 160, color="ink", width=1.0)
    for a in (30, 60, 90, 120, 150):
        u = (math.cos(math.radians(a)), math.sin(math.radians(a)))
        c.segment((x + 0.21 * u[0], 0.32 + 0.21 * u[1]), (x + 0.26 * u[0], 0.32 + 0.26 * u[1]), width=0.7)
    c.arrow((x, 0.32), (x + 0.17, 0.47), color="series5", width=1.2)
    loaded(c, x, -0.63)
    c.segment((x - 0.56, -0.9), (x + 0.56, -0.9), color="ink", width=2.0, dash="dashed")
