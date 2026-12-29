"""F11, Chapter 15, fig:number-with-a-range. One number told in three ways, and the trust that each way got
[@vanderbles2020], experiment 1."""

from _f11_15 import CODE, box, mid, w, words  # noqa: F401
from bhb.figlib import figure, tint

X0, V0, UNIT = 0.35, 1900, 2.0 / 650     # inches for one tiger, from 1,900 to 2,550
B0, BAR = 3.25, 1.75 / 6                 # inches for one step of the scale from 1 to 7
ROWS = [(2.0, "an average of 2,226", 4.52, "4.5"), (1.35, "2,226 (1,945 to 2,491)", 4.31, "4.3"),
        (0.7, "2,226, perhaps higher or lower", 3.51, "3.5")]


def at(v):
    return X0 + (v - V0) * UNIT


@figure("f11-15-number-with-a-range", size=(w(1), 2.7), aspect="equal",
        alt="Three rows. A point at 2,226 tigers: an average of 2,226. The same point with a bar from "
            "1,945 to 2,491. The point in a grey cloud: perhaps higher or lower. On the right the trust in "
            "the number on a scale from 1 to 7: 4.5, 4.3 and 3.5.")
def number_with_a_range(c):
    words(c, 0.02, 2.58, "tigers in India")
    words(c, B0 - 0.05, 2.58, "trust in the number")
    c.segment((at(1900), 0.42), (at(2550), 0.42), color="ink", width=1.0)
    for v, name in ((2000, "2,000"), (2250, "2,250"), (2500, "2,500")):
        c.segment((at(v), 0.42), (at(v), 0.36), color="ink", width=1.0)
        c.segment((at(v), 0.42), (at(v), 2.1), color=tint("muted", 0.7), width=0.5)
        mid(c, at(v), 0.25, name)
    for v in range(1, 8):
        c.segment((B0 + (v - 1) * BAR, 0.42), (B0 + (v - 1) * BAR, 0.36), color="ink", width=1.0)
        mid(c, B0 + (v - 1) * BAR, 0.25, str(v))
    c.segment((B0, 0.42), (B0 + 6 * BAR, 0.42), color="ink", width=1.0)
    words(c, B0 - 0.1, 0.06, "not at all")
    words(c, B0 + 6 * BAR + 0.1, 0.06, "very much", pos="left")
    m = at(2226)
    for k, (y, name, trust, label) in enumerate(ROWS):
        words(c, 0.12, y + 0.26, name)
        if k == 1:
            c.segment((at(1945), y), (at(2491), y), color="ink", width=1.6)
            for v in (1945, 2491):
                c.segment((at(v), y - 0.07), (at(v), y + 0.07), color="ink", width=1.6)
        if k == 2:
            for r in range(6):
                half = 0.98 - 0.16 * r
                c.rounded_rect(m - half, y - 0.1 + 0.008 * r, m + half, y + 0.1 - 0.008 * r, 0.08, color=tint("muted", 0.8 - 0.09 * r),
                               width=0.1, fill=tint("muted", 0.8 - 0.09 * r))
        c.circle((m, y), 0.06, color="ink", width=0.8, fill="ink")
        box(c, B0, y - 0.12, B0 + (trust - 1) * BAR, y + 0.12, fill=tint("series1", 0.5))
        words(c, B0 + (trust - 1) * BAR + 0.04, y, label)
