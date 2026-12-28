"""G1, Chapter 2, fig:opening-plate. Mendel's seven features of the pea, each in its two forms, with his counts in the

second generation. In every pair the dominant form, drawn in the accent colour, returns about three times as often.
"""

import math

from _g1_02 import CODE, pod, round_seed, w, wrinkled_seed  # noqa: F401
from bhb.figlib import figure, tint

DOM = tint("accent", 0.5)
PALE = tint("ink", 0.22)


def flowerlet(c, x, y, r=0.17, fill="white"):
    for a in range(0, 360, 72):
        px = x + r * math.cos(math.radians(a + 90))
        py = y + r * math.sin(math.radians(a + 90))
        c.circle((px, py), 0.5 * r, color="ink", width=0.8, fill=fill)
    c.circle((x, y), 0.32 * r, color="ink", width=0.8, fill=fill)


def coat(c, x, y, fill):
    round_seed(c, x, y, r=0.24, fill=fill)
    c.circle((x, y), 0.16, color="ink", width=0.7)


def flower_on_stem(c, x, y, at_tip, fill):
    c.segment((x, y - 0.28), (x, y + 0.28), color="muted", width=1.2)
    flowerlet(c, x, y + (0.28 if at_tip else -0.02), fill=fill)


def stem(c, x, y, tall, fill):
    h = 0.5 if tall else 0.22
    c.segment((x, y - 0.28), (x, y - 0.28 + h), color="ink", width=2.2 if tall else 2.2)
    c.circle((x, y - 0.28 + h), 0.06, color="ink", width=0.8, fill=fill)


FEATURES = [
    (["shape of", "the seed"], "round", "wrinkled", "5474 : 1850",
     lambda c, x, y: round_seed(c, x, y, r=0.24, fill=DOM),
     lambda c, x, y: wrinkled_seed(c, x, y, r=0.24, fill="white")),
    (["colour of", "the seed"], "yellow", "green", "6022 : 2001",
     lambda c, x, y: round_seed(c, x, y, r=0.24, fill=DOM),
     lambda c, x, y: round_seed(c, x, y, r=0.24, fill=PALE)),
    (["coat of", "the seed"], "grey-brown", "white", "705 : 224",
     lambda c, x, y: coat(c, x, y, DOM),
     lambda c, x, y: coat(c, x, y, "white")),
    (["shape of", "the pod"], "inflated", "pinched", "882 : 299",
     lambda c, x, y: pod(c, x, y, length=0.7, kind="inflated", fill=DOM),
     lambda c, x, y: pod(c, x, y, length=0.7, kind="pinched", fill="white")),
    (["colour of", "unripe pod"], "green", "yellow", "428 : 152",
     lambda c, x, y: pod(c, x, y, length=0.7, kind="inflated", fill=DOM),
     lambda c, x, y: pod(c, x, y, length=0.7, kind="inflated", fill=PALE)),
    (["place of", "the flower"], "on stem", "at tip", "651 : 207",
     lambda c, x, y: flower_on_stem(c, x, y, False, DOM),
     lambda c, x, y: flower_on_stem(c, x, y, True, "white")),
    (["length of", "the stem"], "tall", "short", "787 : 277",
     lambda c, x, y: stem(c, x, y, True, DOM),
     lambda c, x, y: stem(c, x, y, False, "white")),
]


@figure("g1-02-opening-plate", size=(w(1), 2.9), aspect="equal",
        alt="Seven columns, one for each of Mendel's pea features. Each column names the feature, then shows its two"
            " forms one above the other: the dominant form on top, drawn in the accent colour, with its name, and the"
            " recessive form below, pale, with its name. Under each column are Mendel's second-generation counts, the"
            " dominant count first. Seed shape: a round seed and a wrinkled seed, 5474 to 1850. Seed colour: 6022 to"
            " 2001. Seed coat: a seed with a coat ring, 705 to 224. Pod shape: a plump pod and a nipped pod, 882 to"
            " 299. Unripe pod colour: 428 to 152. Flower place, on the stem or at the tip: 651 to 207. Stem length,"
            " tall or short: 787 to 277. In every pair the dominant form returns about three times as often.")
def opening_plate(c):
    for i, (name, dom_w, rec_w, count, dom_icon, rec_icon) in enumerate(FEATURES):
        x = 1.3 + 2.0 * i
        for k, line in enumerate(name):
            c.text((x, 5.2 - 0.34 * k), line, pos="center", size="footnotesize")
        dom_icon(c, x, 4.1)
        c.text((x, 3.6), dom_w, pos="below", size="footnotesize", color="mutedtext")
        rec_icon(c, x, 2.45)
        c.text((x, 1.95), rec_w, pos="below", size="footnotesize", color="mutedtext")
        c.text((x, 0.75), count, pos="center", size="footnotesize")
    c.segment((0.5, 1.2), (14.1, 1.2), color="light", width=0.7)
