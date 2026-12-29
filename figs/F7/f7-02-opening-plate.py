"""F7, Chapter 2, fig:f7-02-opening-plate. The gel of the bakery: a band in the lane of water."""

import math

from _f7_02 import CODE, DARK, inch, lines, say, tube  # noqa: F401
from bhb.figlib import figure, tint

LADDER = (600, 500, 400, 300, 200, 100)  # lengths in letters of DNA
PIECE = 150
TOP, HIGH = 1.95, 1.95
LANES = [("ladder", None, 0), ("oat A", "#E9D9B4", 0.95), ("oat B", "#E9D9B4", 0.8), ("oat C", "#E9D9B4", 0.9), ("wheat", "#D9A95B", 1.0), ("water", "#CFE3F5", 0.6)]


def place(length):
    """The height of a band: equal steps for equal factors of the length."""
    return TOP - 0.3 - 1.45 * math.log(700 / length) / math.log(7)


@figure(
    "f7-02-opening-plate",
    size=(5.29, 3.2),
    alt=(
        "A gel with six lanes. The first is a ladder with six rungs. Oat flour A, B and C, wheat flour and "
        "water only each have one bright band at the same height, marked wheat DNA. A question mark stands "
        "beside the slightly weaker band of the water."
    ))
def opening(c):
    inch(c)
    c.rounded_rect(0, TOP - HIGH, 4.14, TOP, 0.05, fill=DARK, color="ink", width=0.9)
    glow = "#DDF3E4"
    y = place(PIECE)
    for k, (name, fill, s) in enumerate(LANES):
        x = 0.4 + 0.67 * k
        c.rounded_rect(x - 0.2, TOP - 0.15, x + 0.2, TOP - 0.08, 0.01, fill="#11161E", color="#7C8798", width=0.6)
        if fill is None:
            for m in LADDER:
                c.rounded_rect(x - 0.17, place(m) - 0.017, x + 0.17, place(m) + 0.017, 0.015, fill="#A9B8B2", color=None)
        else:
            tube(c, x, TOP + 0.36, fill=fill, h=0.46, w=0.2, level=0.55)
            c.arrow((x, TOP + 0.1), (x, TOP - 0.04), color="muted", width=0.8)
            for grow, mix in ((0.05, "#46594F"), (0.02, "#8FAF9C"), (0.0, glow)):
                if s < 0.7:
                    mix = {"#46594F": "#3C4B48", "#8FAF9C": "#6F8A7C", glow: "#B5D2C0"}[mix]
                h = 0.038 * (0.6 + 0.6 * s)
                c.rounded_rect(x - 0.18 - grow, y - h - grow, x + 0.18 + grow, y + h + grow, h, fill=mix, color=None)
        say(c, x, TOP + 0.75, name)
    c.segment((4.17, y), (4.27, y), color="ink", width=0.8)
    lines(c, (4.29, y), "a piece of|wheat DNA", pos="right", align="left", gap=1)
    c.text((0.4 + 0.67 * 5, y + 0.3), r"\Large\textbf{?}", color="#F2B36B")
