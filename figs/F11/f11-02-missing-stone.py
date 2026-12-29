"""F11, Chapter 2, fig:missing-stone. The surgeon's reason of 1962 as a bridge: one stone was said, two were not
[@alexander1962]."""

from _f11_02 import CODE, STONE, VALUE, box, mid, w, words  # noqa: F401
from _f11_table import hx
from bhb.figlib import figure


def stone(c, x0, y0, x1, y1, kind, r=0.07):
    """said: a grey stone. fact: a dashed grey stone. value: a dashed stone with a double outline."""
    dash = "solid" if kind == "said" else "dashed"
    c.rounded_rect(x0, y0, x1, y1, r, color="ink", width=1.2, dash=dash, fill=VALUE if kind == "value" else STONE)
    if kind == "value":
        d = 0.05
        c.rounded_rect(x0 + d, y0 + d, x1 - d, y1 - d, max(r - 0.03, 0.02), color="ink", width=0.8, dash="dashed")


STONES = [("said", ("Number Three", "is active in", "church work")),
          ("fact", ("such people", "have a stronger", "character")),
          ("value", ("the stronger", "character should", "come first"))]
LEGEND = [("said", "said at the table"), ("fact", "not said: a claim of fact"), ("value", "not said: a value")]
AT = [(0.1, 0.44), (2.35, 0.44), (0.1, 0.12)]


@figure("f11-02-missing-stone", size=(w(1), 3.0), aspect="equal",
        alt="A bridge of three upright stones that carry one flat slab. The slab reads: Number Three should get a place. "
            "The first stone is solid and grey: Number Three is active in church work. The second is dashed and grey: "
            "such people have a stronger character. The third is dashed with a double outline: the stronger character "
            "should come first. Below, a legend: said at the table; not said, a claim of fact; not said, a value.")
def missing_stone(c):
    for x0, x1 in ((0.0, 0.3), (4.99, 5.29)):
        box(c, x0, 0.95, x1, 2.45, fill=hx("E3D8C6"), color="muted", width=0.8)
    box(c, 0.3, 0.95, 4.99, 1.1, fill=hx("DCE8F0"), color="muted", width=0.8)
    for k, (kind, lines) in enumerate(STONES):
        x0 = 0.42 + 1.52 * k
        stone(c, x0, 1.03, x0 + 1.4, 2.45, kind)
        mid(c, x0 + 0.7, 1.75, lines)
    box(c, 0.1, 2.45, 5.19, 2.9, fill=hx("CDD1D8"), width=1.4)
    mid(c, 2.645, 2.675, "Number Three should get a place")
    for (kind, name), (x, y) in zip(LEGEND, AT):
        stone(c, x, y, x + 0.36, y + 0.24, kind, 0.05)
        words(c, x + 0.42, y + 0.12, name)
