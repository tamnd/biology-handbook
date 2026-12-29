"""M2, Chapter 2, fig:m2-02-distance (section 3). The free energy of ATP splitting against Q/K at 37 °C."""

from _m2_02 import RT37, STANDARD, Plot, inch, math, say, w
from bhb.figlib import figure

W, H = w(1), 3.25
P = Plot((0.50, 0.56, 5.1, 2.78), (0, 11), (-70, 0))  # x: how many times Q/K has been divided by ten
STEP = RT37 * math.log(10)
MARKS = [("rest", 0.0, "0", 5, "ink"), ("standard mixture", STANDARD, "−30.5", -25, "ink"),
         ("human red cell", -52.7, "−52.7", -55, "accent"), ("calf muscle at rest", -60.9, "−60.9", -65, "accent")]


@figure("m2-02-distance", size=(W, H), aspect="equal",
        alt="A chart. Along the bottom the ratio Q over K in powers of ten, from 1 at the left to ten to the minus 11 at the right. A straight line falls from 0 at the "
            "left to about minus 65 kilojoules per mole at the right. Four marks lie on it: rest at 0, the standard mixture near minus 30, the red cell near minus 53, "
            "and the resting calf muscle near minus 61. A small bracket shows one factor of ten, 6 kilojoules.")
def distance(c):
    c.view(0, W, 0, H)
    inch(c)
    for y in range(-70, 1, 10):
        c.path([P(0, y), P(11, y)], color="light", width=0.6)
        c.label(P(0, y), f"{y}", pos="left", gap=4)
    for x in range(0, 12):
        a = P(x, -70)
        c.path([a, (a[0], a[1] - 0.045)], color="ink", width=0.8)
    for x, words in ((0, "1"), (3, "10^{-3}"), (6, "10^{-6}"), (9, "10^{-9}")):
        c.label(P(x, -70), words, pos="below", gap=5)
    c.path([P(0, 0), P(0, -70), P(11, -70)], color="ink", width=1.0)
    say(c, (P(0, 0)[0] + P(11, 0)[0]) / 2, 0.14, r"the ratio $Q/K$, ten times smaller at each tick")
    say(c, 0.06, 3.14, "free energy change, kJ/mol", pos="right", gap=0)
    c.path([P(0, 0), P(11, -11 * STEP)], color="accent", width=2.0)
    for words, y, number, high, color in MARKS:
        x, yy = P(-y / STEP, y)
        c.circle((x, yy), 0.055, fill=color, color="white", width=0.9)
        sign = 1 if high > y else -1
        say(c, x + sign * 0.10, P(0, high)[1], rf"{words}, ${number.replace('−', '-')}$", pos="right" if sign > 0 else "left", color=color, gap=0)
    # one factor of ten
    u, v = P(4, -4 * STEP), P(5, -5 * STEP)
    c.path([u, (u[0], v[1]), v], color="ink", width=0.9)
    say(c, u[0] + 0.08, P(0, -35)[1], "one factor of ten, 6 kJ/mol", pos="left", gap=0)
