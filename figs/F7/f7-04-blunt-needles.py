"""F7, Chapter 4, fig:f7-04-blunt-needles. Injuries in 100 operations, 1993 and 1994, data of the CDC report."""

from _f7_04 import CODE, box, inch, say  # noqa: F401
from bhb.figlib import figure

RATES = ((100 * 49 / 835, 100 * 7 / 629), (2.1, 2.1))


@figure(
    "f7-04-blunt-needles",
    size=(5.29, 3.2),
    alt=(
        "A chart of injuries in 100 operations, with two groups of two columns. Curved needles: 5.9 in 1993 and 1.1 in "
        "1994. Other sharp tools: 2.1 in 1993 and 2.1 in 1994. A small drawing above the first group shows a sharp tip "
        "that turns into a round tip."
    ))
def blunt_needles(c):
    inch(c)
    k, w = 0.37, 0.62
    c.segment((0, 0), (4.5, 0), color="ink", width=1.0)
    c.arrow((0, 0), (0, 6.7 * k), width=0.8)
    for v in range(0, 7, 2):
        c.tick((0, v * k), (1, 0))
        c.label((0, v * k), f"{v}", pos="left", gap=3, size="footnotesize", tick=True)
    c.text((0.08, 6.6 * k), "injuries in 100 operations", pos="right", gap=0)
    for x0, pair, name in ((0.55, RATES[0], "curved needles"), (2.75, RATES[1], "other sharp tools")):
        for i, r in enumerate(pair):
            x = x0 + 0.78 * i
            box(c, x, 0, x + w, r * k, fill=("muted", "accent")[i])
            c.label((x + w / 2, r * k), f"{r:.1f}", pos="above", gap=2)
            c.label((x + w / 2, -0.12), ("1993", "1994")[i], pos="center")
        say(c, x0 + 0.7, -0.38, name)
    # the tip: sharp, then round
    y = 1.3
    for x, tip in ((1.62, "sharp"), (2.3, "round")):
        end = [(x - 0.2, y + 0.05), (x + 0.0, y + 0.05)]
        nose = [(x + 0.22, y)] if tip == "sharp" else [(x + 0.055, y + 0.038), (x + 0.075, y), (x + 0.055, y - 0.038)]
        c.polyline([*end, *nose, (x, y - 0.05), (x - 0.2, y - 0.05)], closed=True, fill="light", color="ink", width=1.0)
    c.arrow((1.9, y), (2.06, y), color="muted", width=1.1)
