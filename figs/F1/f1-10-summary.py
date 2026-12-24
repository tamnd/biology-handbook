"""F1, Chapter 10, fig:summary. The chapter in one picture: one rule, power equals energy over time, carried from a

whole resting person at one hundred watts, through the power for each kilogram, down to one costly organ.
"""

from _f1_10 import CODE, bulb, person, sun, w  # noqa: F401
from bhb.figlib import figure, tint

CX = [1.9, 5.5, 9.1, 12.7]
HW, HH = 1.55, 2.3
YC = 3.2


def _box(c, cx):
    c.rounded_rect(cx - HW, YC - HH, cx + HW, YC + HH, 0.25, color="ink", width=1.0, fill="white")


@figure("f1-10-summary", size=(w(0.8), 2.4), aspect="auto",
        alt="Four boxes left to right joined by arrows. The first, the rule, reads power equals energy over time, in"
            " watts. The second, the human, shows a person and a bulb and reads two thousand kilocalories a day"
            " equals about one hundred watts. The third, per kilogram, shows a weight and a sun and reads one hundred"
            " watts over seventy kilograms equals about one point four watts a kilogram, seven thousand times the"
            " Sun. The fourth, the organs, shows a body with the brain shaded dark and reads the brain is two per cent"
            " of the weight but a fifth of the power. One rule carried from a whole person to one costly organ.")
def summary(c):
    for cx in CX:
        _box(c, cx)
    for a, b in zip(CX[:-1], CX[1:]):
        c.path([(a + HW + 0.05, YC), (b - HW - 0.05, YC)], color="ink", width=1.0, arrow="->")

    # Box 1: the rule.
    c.text((CX[0], YC + HH - 0.45), "the rule", pos="below", size="footnotesize")
    c.text((CX[0], YC + 0.5), "power =", pos="below", size="footnotesize")
    c.text((CX[0], YC + 0.0), "energy / time", pos="below", size="footnotesize")
    c.text((CX[0], YC - 0.5), "(watts)", pos="below", size="footnotesize", color="mutedtext")

    # Box 2: the human.
    c.text((CX[1], YC + HH - 0.45), "the human", pos="below", size="footnotesize")
    person(c, CX[1] - 0.55, YC + 0.9, s=0.4)
    bulb(c, CX[1] + 0.6, YC + 1.0, s=0.33, glow=False)
    c.text((CX[1], YC - 0.35), "2000 kcal/day", pos="below", size="footnotesize")
    c.text((CX[1], YC - 0.85), "= 100 W", pos="below", size="footnotesize", color="mutedtext")

    # Box 3: per kilogram.
    c.text((CX[2], YC + HH - 0.45), "per kilogram", pos="below", size="footnotesize")
    sun(c, CX[2], YC + 1.0, s=0.3)
    c.text((CX[2], YC - 0.1), "100 W / 70 kg", pos="below", size="footnotesize")
    c.text((CX[2], YC - 0.6), "= 1.4 W/kg", pos="below", size="footnotesize")
    c.text((CX[2], YC - 1.1), "7000x the Sun", pos="below", size="footnotesize", color="mutedtext")

    # Box 4: the organs.
    bx, by = CX[3], YC + 0.7
    c.rounded_rect(bx - 0.45, by - 0.75, bx + 0.45, by + 0.55, 0.25, color="ink", width=0.9, fill="white")
    c.circle((bx, by + 0.8), 0.3, color="ink", width=0.9, fill="white")
    c.circle((bx, by + 0.85), 0.16, color="ink", width=0.8, fill=tint("ink", 0.45))
    c.text((CX[3], YC + HH - 0.45), "the organs", pos="below", size="footnotesize")
    c.text((CX[3], YC - 1.1), "brain: 1/50 weight,", pos="below", size="footnotesize")
    c.text((CX[3], YC - 1.6), "1/5 of power", pos="below", size="footnotesize", color="mutedtext")
