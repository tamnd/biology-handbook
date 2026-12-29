"""F7, Chapter 14, fig:f7-14-summary. The way from a protein to a name, and the doubt at each step."""

import importlib.util
import pathlib

from _f7_14 import CODE, card, head, inch, lines, say  # noqa: F401
from bhb.figlib import figure

W, H = 5.29, 3.1
_spec = importlib.util.spec_from_file_location("map14", pathlib.Path(__file__).with_name("f7-14-chapter-map.py"))
_map = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_map)

STOPS = (
    ("cut", _map.cut, "missed|places"),
    ("fly", _map.fly, "some do|not fly"),
    ("weigh", _map.charges, "a wrong|charge"),
    ("break", _map.ladder, "missing|steps"),
    ("search", _map.book, "a wrong|name"),
)


@figure(
    "f7-14-summary",
    size=(W, H),
    alt=(
        "Five boxes in a row, joined by arrows: cut, fly, weigh, break, search. Under each stands what can go wrong: missed places, some do not fly, a wrong charge, missing steps, a wrong name. "
        "A bar below runs from the last box: count the names on the reversed half, and the same number of wrong names is expected on the real half."
    ))
def summary(c):
    inch(c, W, H)
    for k, (name, icon, doubt) in enumerate(STOPS):
        x = 0.5 + 1.07 * k
        card(c, x - 0.47, 1.95, x + 0.47, H - 0.02)
        head(c, x, H - 0.17, name)
        icon(c, x, 2.4)
        if k < 4:
            c.arrow((x + 0.48, 2.45), (x + 0.6, 2.45), color="muted", width=1.2)
        lines(c, (x, 1.55), doubt)
    c.segment((0.03, 1.2), (5.25, 1.2), color="muted", width=0.8)
    _map.mirror(c, 0.55, 0.58)
    lines(c, (1.2, 0.58), "hits on the reversed half =|wrong names to expect on the real half", pos="right", align="left", gap=0)
