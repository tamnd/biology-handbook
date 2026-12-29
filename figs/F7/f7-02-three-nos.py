"""F7, Chapter 2, fig:f7-02-three-nos. The layers of a blot, and how each can fail: three panels."""

from _f7_02 import BLUE, CODE, SHADE, antibody, band, blob, inch, lines, say  # noqa: F401
from bhb.figlib import figure

PANELS = 3
STEP, WIDE = 1.8, 1.6
FIRST, SECOND = "ink", "#7E8796"


def row(c, x0, kinds):
    """The sheet with its proteins, from left to right."""
    c.rounded_rect(x0, -0.09, x0 + WIDE, 0.0, 0.02, fill="#EFE9DC", color="ink", width=0.7)
    at = []
    for k, kind in enumerate(kinds):
        x = x0 + 0.24 + 0.56 * k
        r = {"X": 0.17, "Z": 0.155, "o": 0.125}[kind]
        blob(c, x, r, r, BLUE if kind == "X" else SHADE, seed=3 + k + len(kind), color="series1" if kind == "X" else "ink")
        if kind != "o":
            c.text((x, r), kind)
        at.append((x, 2 * r))
    return at


def strip(c, x0, s, color, words):
    c.rounded_rect(x0 + 0.1, -0.62, x0 + 0.72, -0.3, 0.02, fill="white", color="ink", width=0.8)
    band(c, x0 + 0.41, -0.46, s, 0.42, color, 0.12)
    lines(c, (x0 + 0.76, -0.46), words, pos="right", align="left", gap=1)


@figure(
    "f7-02-three-nos",
    size=(5.29, 2.9),
    alt=(
        "Three panels with proteins on a sheet. Panel a: a first antibody sits on protein X and a second one with a "
        "light sits on the first. Panel b: no first antibody, and a second antibody has stuck to another protein. "
        "Panel c: X is missing, and a first antibody with its second has stuck to protein Z."
    ))
def three(c):
    inch(c)
    # (a) the whole method
    at = row(c, 0.0, "oXo")
    x, y = at[1]
    antibody(c, x, y + 0.02, 0.44, color=FIRST)
    antibody(c, x, y + 0.52, 0.44, color=SECOND, light=True)
    say(c, x + 0.17, y + 0.35, "first", pos="right", gap=0)
    say(c, x + 0.17, y + 0.88, "second", pos="right", gap=0)
    strip(c, 0.0, 0.95, "series1", "band|of X")
    # (b) second antibody only
    x0 = STEP
    at = row(c, x0, "oXo")
    x, y = at[2]
    antibody(c, x - 0.03, y + 0.02, 0.44, color=SECOND, light=True, turn=6)
    strip(c, x0, 0.35, "series2", "false|band")
    # (c) strain without the gene
    x0 = 2 * STEP
    at = row(c, x0, "oZo")
    x, y = at[1]
    antibody(c, x, y + 0.02, 0.44, color=FIRST)
    antibody(c, x, y + 0.52, 0.44, color=SECOND, light=True)
    strip(c, x0, 0.5, "series2", "false|band")
    for k, words in enumerate(("the whole method", "second only", "no gene for X")):
        say(c, k * STEP + WIDE / 2, -0.82, f"({'abc'[k]})~{words}")
