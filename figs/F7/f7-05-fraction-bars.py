"""F7, Chapter 5, fig:f7-05-fraction-bars. Three enzymes in the five fractions of rat liver, after de Duve (1975)."""

from _f7_05 import CODE, inch, say  # noqa: F401
from bhb.figlib import figure, tint

NAMES = "NMLPS"
SHARE = (13, 23, 4, 21, 39)
BARS = (("cytochrome oxidase", (1.0, 3.1, 2.3, 0.3, 0.0), "energy"), ("acid phosphatase", (0.45, 1.0, 9.9, 1.1, 0.3), "signal"),
        ("glucose 6-phosphatase", (0.8, 0.2, 1.4, 3.8, 0.1), "membrane"))
assert sum(SHARE) == 100
for _name, _high, _ in BARS:
    assert 99 < sum(a * b for a, b in zip(SHARE, _high, strict=True)) < 105, _name

LEFT, WIDE, UNIT = 0.52, 4.7, 0.128


@figure(
    "f7-05-fraction-bars",
    size=(5.33, 3.6),
    alt=(
        "Three bar charts over one axis, the share of the protein. The fractions N, M, L, P and S take 13, 23, 4, 21 and "
        "39 percent. Cytochrome oxidase: heights 1.0, 3.1, 2.3, 0.3 and 0. Acid phosphatase: 0.45, 1.0, 9.9, 1.1 and 0.3. "
        "Glucose 6-phosphatase: 0.8, 0.2, 1.4, 3.8 and 0.1."
    ))
def bars(c):
    inch(c)
    for base, (name, high, color) in zip((2.78, 1.27, 0.47), BARS, strict=True):
        x = LEFT
        for share, h in zip(SHARE, high, strict=True):
            w = WIDE * share / 100
            if h:
                c.polygon([(x, base), (x + w, base), (x + w, base + h * UNIT), (x, base + h * UNIT)], fill=tint(color, 0.55), color=color, width=0.9)
            words = f"{h:g}" if h in (0, 0.45) else f"{h:.1f}"
            say(c, x + w / 2 + ({"energy": 0.02, "membrane": -0.045}.get(color, 0) if share == 4 else 0), base + h * UNIT + 0.09, words)
            x += w
        c.segment((LEFT, base), (LEFT + WIDE, base), color="ink", width=0.9)
        say(c, LEFT + WIDE, base + 0.45, name, pos="left", gap=0, color=color)
    x = LEFT
    for name, share in zip(NAMES, SHARE, strict=True):
        w = WIDE * share / 100
        c.text((x + w / 2, 0.36), r"\strut\textbf{" + name + "}")
        x += w
    for v in (0, 20, 40, 60, 80, 100):
        c.segment((LEFT + WIDE * v / 100, 0.25), (LEFT + WIDE * v / 100, 0.2), color="ink", width=0.7)
    c.segment((LEFT, 0.25), (LEFT + WIDE, 0.25), color="ink", width=0.7)
    for v in (0, 20, 40, 60, 80, 100):
        c.label((LEFT + WIDE * v / 100, 0.11), str(v), pos="center")
    say(c, LEFT + WIDE / 2, -0.09, "share of all protein (percent)")
    c.text((0.18, 1.85), r"\rotatebox{90}{\strut enrichment}", box=(0.45, 2.2))
