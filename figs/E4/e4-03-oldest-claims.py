"""E4, Chapter 3, fig:e4-03-oldest-claims (06-the-wedges-of-isua.md). The old claims on one time line, in millions of years. Dates from the
sources of the text and the table; the border of the eons after the chart of the International Commission on Stratigraphy (2026)."""

from _e4_03 import CODE, say, sign, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 3.2
X0, X1 = 0.12, 5.12
AXIS, TOP = 0.5, 2.78
CLAIMS = [  # words, age (or oldest and youngest), accepted, side of the words
    ("iron threads, Quebec", (4280, 3770), False, "right"), ("carbon in one zircon", 4100, False, "right"), ("graphite and wedges, Isua", 3700, False, "left"),
    ("domes and mats, Dresser", 3480, True, "left"), ("threads, Apex chert", 3465, False, "left"), ("seven shapes, Strelley Pool", 3430, True, "left"), ("hollow balls, Moodies", 3200, True, "left")]


def X(age):
    return X0 + (X1 - X0) * (4540 - age) / 1440


@figure("e4-03-oldest-claims", size=(W, H), aspect="equal",
        alt="A time line from 4,540 to 3,100 million years ago. Hollow signs: iron threads of Quebec, a bar from 4,280 to 3,770; carbon in one zircon at 4,100; graphite and wedges of Isua"
            " at 3,700; threads of the Apex chert at 3,465. Full signs: Dresser at 3,480, Strelley Pool at 3,430, Moodies at 3,200.")
def claims(c):
    c.view(0, W, 0, H)
    c.polygon([(X(4540), AXIS), (X(4031), AXIS), (X(4031), TOP), (X(4540), TOP)], fill=tint("muted", 0.72), color=None)
    c.polygon([(X(4031), AXIS), (X1, AXIS), (X1, TOP), (X(4031), TOP)], fill=tint("muted", 0.9), color=None)
    say(c, (X(4540) + X(4031)) / 2, TOP - 0.13, "Hadean")
    say(c, (X(4031) + X1) / 2, TOP - 0.13, "Archean")
    c.segment((X0, AXIS), (X1, AXIS), color="ink", width=1.0)
    for v in (4500, 4300, 4100, 3900, 3700, 3500, 3300, 3100):
        c.segment((X(v), AXIS), (X(v), AXIS - 0.06), color="ink", width=0.7)
        say(c, X(v) - (0.08 if v == 3100 else 0) + (0.1 if v == 4500 else 0), AXIS - 0.17, f"{v:,}".replace(",", "{,}"))
    say(c, (X0 + X1) / 2, 0.1, "million years ago", color="mutedtext")
    for k, (words, age, sure, side) in enumerate(CLAIMS):
        y = TOP - 0.42 - 0.285 * k
        a, b = age if isinstance(age, tuple) else (age, age)
        if a != b:
            c.polygon([(X(a), y - 0.055), (X(b), y - 0.055), (X(b), y + 0.055), (X(a), y + 0.055)], fill="white", color="accent", width=1.6)
        else:
            sign(c, X(a), y, sure)
        say(c, X(b) + 0.12 if side == "right" else X(a) - 0.12, y, words, pos=side)
    y = 3.05
    sign(c, 1.22, y, True)
    say(c, 1.33, y, "widely accepted", pos="right")
    sign(c, 3.12, y, False)
    say(c, 3.23, y, "in dispute", pos="right")
