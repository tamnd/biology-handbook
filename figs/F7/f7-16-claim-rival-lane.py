"""F7, Chapter 16, fig:f7-16-claim-rival-lane. A method to find the missing control: name the claim, name a rival, look for the lane that separates them."""

from _f7_16 import CODE, PALE, WARN, band, head, inch, say  # noqa: F401
from bhb.figlib import BACK, figure

ROWS = [
    ("1. The claim", ["Heat makes protein X rise."], "series1"),
    ("2. A rival", ["More went into the hot lane,", "so every band looks darker."], "series2"),
    ("3. The lane that tells them apart", ["A loading control.", "The rival needs it to rise too;", "the claim needs it level."], "muted"),
]


@figure(
    "f7-16-claim-rival-lane",
    size=(5.3, 3.3),
    alt=(
        "Three steps, one under the other. Step 1, the claim: heat makes protein X rise. Step 2, a rival: more "
        "sample went into the hot lane, so every band is darker. Step 3, the lane that tells them apart: a "
        "loading control, Pgk1, which the rival needs to rise too and the claim needs to stay level. A small "
        "two-lane blot on the right shows Pgk1 level across the two lanes, so the rival is ruled out."
    ))
def claim_rival_lane(c):
    inch(c)
    x0, x1 = 0.1, 2.95
    for i, (hd, lines_, col) in enumerate(ROWS):
        y = 2.65 - i * 1.07
        c.rounded_rect(x0, y - 0.46, x1, y + 0.46, 0.06, fill=PALE if i == 2 else "white", color=col, width=1.0, layer=BACK)
        head(c, x0 + 0.14, y + 0.28, hd, pos="right")
        for k, ln in enumerate(lines_):
            say(c, x0 + 0.18, y + 0.12 - 0.19 * k, ln, pos="right", size="footnotesize")
        if i < 2:
            c.arrow(((x0 + x1) / 2, y - 0.48), ((x0 + x1) / 2, y - 0.59), width=1.2)
    # the decisive blot on the right
    gx, gy = 3.95, 1.35
    say(c, gx + 0.5, gy + 1.3, "the loading control")
    for lab, xx in (("25 °C", gx + 0.2), ("37 °C", gx + 0.8)):
        say(c, xx, gy + 1.0, lab)
    c.rounded_rect(gx, gy - 0.2, gx + 1.0, gy + 0.9, 0.03, fill="#F7F7F4", color="muted", width=0.8, layer=BACK)
    say(c, gx - 0.05, gy + 0.68, "X", pos="left")
    band(c, gx + 0.2, gy + 0.68, 0.35, color="series1")
    band(c, gx + 0.8, gy + 0.68, 1.0, color="series1")
    say(c, gx - 0.05, gy + 0.2, "Pgk1", pos="left")
    band(c, gx + 0.2, gy + 0.2, 0.7, color="muted")
    band(c, gx + 0.8, gy + 0.2, 0.7, color="muted")
    say(c, gx + 0.5, gy - 0.48, "Pgk1 is level,", size="footnotesize")
    say(c, gx + 0.5, gy - 0.65, "so the rival is ruled out.", size="footnotesize")
