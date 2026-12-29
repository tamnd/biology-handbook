"""F7, Chapter 13, fig:f7-13-opening-plate. One sample, two bottles, two pictures (made-up numbers)."""

from _f7_13 import CODE, PALE, SECOND, antibody, band, head, inch, place, say  # noqa: F401
from bhb.figlib import figure

TOP = HIGH = 1.7


def bottle(c, x, y, name, color):
    c.rounded_rect(x - 0.17, y - 0.24, x + 0.17, y + 0.14, 0.05, fill="white", color="ink", width=1.0)
    c.rounded_rect(x - 0.1, y + 0.14, x + 0.1, y + 0.25, 0.02, fill=color, color="ink", width=1.0)
    c.text((x, y - 0.05), r"\textbf{" + name + "}")


@figure(
    "f7-13-opening-plate",
    size=(5.29, 3.0),
    alt=(
        "Two blots of the same yeast sample, each with a cool and a warm lane. Bottle A gives one band at 102 "
        "kilodaltons, weak in the cool and strong in the warm lane. Bottle B gives the same band and a second one at "
        "60 kilodaltons that is equal in both lanes. A question mark stands beside the second band."
    ))
def opening(c):
    inch(c)
    for k, name in enumerate("AB"):
        x0 = 0.5 + 2.3 * k
        bottle(c, x0 + 0.3, TOP + 0.75, name, ("series1", "series2")[k])
        say(c, x0 + 0.55, TOP + 0.75, "against X", pos="right", gap=0)
        c.rounded_rect(x0, 0, x0 + 1.7, TOP, 0.03, fill=PALE, color="ink", width=0.9)
        for j, (warm, s) in enumerate((("25 °C", 0.33), ("37 °C", 1.0))):
            x = x0 + 0.47 + 0.76 * j
            say(c, x, TOP + 0.17, warm)
            band(c, x, place(102, TOP, HIGH), s, 0.56, "series1", 0.17)
            if k:
                band(c, x, place(60, TOP, HIGH), 0.75, 0.56, "ink", 0.17)
    for m in (150, 100, 75, 50, 37):
        c.segment((0.4, place(m, TOP, HIGH)), (0.5, place(m, TOP, HIGH)), color="ink", width=0.9)
        c.text((0.37, place(m, TOP, HIGH)), f"${m}$", pos="left", gap=1)
    say(c, 0.2, TOP + 0.17, "kDa")
    c.text((4.68, place(60, TOP, HIGH)), r"\Large\textbf{?}", color="series2")
