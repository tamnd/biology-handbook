"""F1, Chapter 10, fig:summary. The chapter in one picture: one rule, power equals energy over time, carried from a
whole resting person at one hundred watts, through the power for each kilogram, down to one costly organ.
"""

from _f1_10 import CODE, bulb, person, w  # noqa: F401
from bhb.figlib import figure, tint


BOXES = [(0.62, "the rule", ("power =", "energy /", "time (watts)")),
         (1.97, "the human", ("2000 kcal a day", "= 100 W")),
         (3.32, "per kilogram", ("100 W / 70 kg", "= 1.4 W/kg", "7000 $\\times$ the Sun")),
         (4.67, "the organs", ("the brain: 1/50", "of the weight,", "1/5 of the power"))]


@figure("f1-10-summary", size=(w(1), 1.95), aspect="equal",
        alt="Four panels in a row joined by arrows, each a worked step from the chapter. The first panel, the"
            " rule, reads power equals energy over time, in watts. The second, the human, shows a person and a"
            " bulb and reads two thousand kilocalories a day equals about one hundred watts. The third, per"
            " kilogram, shows a small weight and reads one hundred watts over seventy kilograms equals about one"
            " point four watts a kilogram, seven thousand times the Sun. The fourth, the organs, shows a body"
            " with the brain shaded dark and reads the brain, two per cent of the weight, takes a fifth of the"
            " power. The picture shows one rule, power as energy over time, carried from a whole person down to"
            " one costly organ.")
def summary(c):
    # the unit of the canvas is one inch
    for x, title, lines in BOXES:
        c.rounded_rect(x - 0.58, 0.05, x + 0.58, 1.9, 0.08, color="ink", width=1.0, fill="white")
        c.text((x, 1.76), "\\strut " + title, pos="center", size="footnotesize")
        for k, line in enumerate(lines):
            c.text((x, 0.58 - 0.18 * k), "\\strut " + line, pos="center", size="footnotesize", color="mutedtext")
        if x < 4:
            c.segment((x + 0.59, 0.98), (x + 0.76, 0.98), color="ink", width=1.0, arrow="->")
    c.text((0.62, 1.2), r"$P = \dfrac{E}{t}$", pos="center")
    person(c, 1.72, 1.2, s=0.24)
    bulb(c, 2.24, 1.27, s=0.19, glow=False)
    # a weight of one kilogram
    c.circle((3.32, 1.47), 0.07, color="ink", width=1.2)
    c.polygon([(3.09, 0.95), (3.55, 0.95), (3.45, 1.4), (3.19, 1.4)], color="ink", width=1.1, fill="light")
    c.text((3.32, 1.16), "1 kg", pos="center", size="footnotesize")
    # a body with its brain
    c.rounded_rect(4.5, 0.82, 4.84, 1.28, 0.1, color="ink", width=1.0, fill="white")
    c.circle((4.67, 1.43), 0.14, color="ink", width=1.0, fill="white")
    c.circle((4.67, 1.45), 0.08, color="ink", width=0.8, fill=tint("ink", 0.45))
