"""F7, Chapter 6, fig:f7-06-summary. Four reasons to stay on a column, and what ends the stay."""

import importlib.util
import pathlib

import numpy as np
from _f7_06 import BLUE, CODE, RED, card, inch, say  # noqa: F401
from bhb.figlib import figure

W, H = 5.29, 3.4
_spec = importlib.util.spec_from_file_location("map06", pathlib.Path(__file__).with_name("f7-06-chapter-map.py"))
_map = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_map)

STOPS = (
    ("charge", _map.plus, "unlike signs", "salt"),
    ("size", _map.pore, "pores", "more liquid"),
    ("a hook", _map.hook, "one pocket", "a rival"),
    ("a tail", _map.tail, "nickel", "a rival"),
)


@figure(
    "f7-06-summary",
    size=(W, H),
    alt=(
        "Above, a table with four columns. Charge: held by unlike signs, freed by salt. Size: held by pores, freed by more liquid. A hook: held by one pocket, freed by a rival. "
        "A tail: held by nickel, freed by a rival. Below, two bell curves, one solid and one dashed, with an arrow for the distance between the tops and a bar for the width."
    ))
def summary(c):
    inch(c, W, H)
    left, step = 1.37, 1.12
    say(c, 0.0, 1.82, "held by", pos="right")
    say(c, 0.0, 1.5, "freed by", pos="right")
    for k, (name, icon, by, off) in enumerate(STOPS):
        x = left + k * step
        card(c, x - 0.52, 1.32, x + 0.52, H - 0.02)
        icon(c, x, 2.58)
        c.text((x, H - 0.17), r"\strut\textbf{" + name + "}")
        say(c, x, 1.82, by)
        say(c, x, 1.5, off)
    y, s, h = 0.3, 0.2, 0.62
    xs = np.linspace(1.3, 4.6, 300)
    a, b = 2.4, 3.4
    c.segment((1.4, y), (4.4, y), width=0.8)
    for m, col, dash in ((a, BLUE, "solid"), (b, RED, "dashed")):
        z = xs[np.abs(xs - m) < 3.4 * s]
        c.path([(p, y + h * np.exp(-0.5 * ((p - m) / s) ** 2)) for p in z], color=col, width=1.5, dash=dash)
    c.path([(a, y + h + 0.1), (b, y + h + 0.1)], width=1.0, arrow="<->")
    say(c, 3.55, y + h + 0.1, "distance", pos="right")
    c.path([(a - 2 * s, y - 0.09), (a + 2 * s, y - 0.09)], width=1.0, arrow="<->")
    say(c, a - 2 * s - 0.08, y - 0.12, "width", pos="left")
