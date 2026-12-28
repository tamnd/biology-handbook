"""F12, Chapter 9, fig:f12-09-foxes (section 4). The friendliest class among one hundred pups in four generations (Trut and others, 2009)."""

from _f12_09 import GREY, RED, closed, dog, line, put, say, w
from bhb.figlib import figure

W, H = w(1), 2.62
COUNTS = [(6, 4, 213), (10, 66, 379), (20, 503, 1438), (30, 804, 1641)]
STEP = 0.098


def hand(c, q):
    """An open hand from the right, with a sleeve."""
    c.polygon(q(closed((0.62, 0.06), (0.52, 0.17), (0.36, 0.25), (0.26, 0.24), (0.30, 0.17), (0.42, 0.08), (0.50, 0.0), n=6)), fill="white", color="ink", width=0.9)
    c.polygon(q(closed((0.02, 0.03), (0.28, 0.08), (0.46, 0.10), (0.62, 0.12), (0.84, 0.15), (0.84, -0.04), (0.60, -0.07), (0.42, -0.07), (0.26, -0.03), (0.04, -0.02), n=6)), fill="white",
              color="ink", width=0.9)
    line(c, *q([(0.10, 0.005), (0.26, 0.03), (0.40, 0.03)]), width=0.5)
    c.polygon(q([(0.78, 0.20), (1.20, 0.28), (1.20, -0.08), (0.78, -0.08)]), fill=GREY, color="ink", width=0.9)


@figure("f12-09-foxes", size=(W, H), aspect="equal",
        alt="Above, a drawing of a fox that sniffs at an open hand. Below, four squares of one hundred small dots each, for the generations 6, 10, 20 and 30. The filled "
            "dots are the friendliest pups: 2 in generation 6, 17 in generation 10, 35 in generation 20 and 49 in generation 30.")
def foxes(c):
    c.view(0, W, 0, H)
    ground = 1.76
    c.segment((1.20, ground), (4.20, ground), width=1.0)
    dog(c, put(2.20, ground, 0.52), "fox", fill=RED, k=0.8)
    hand(c, put(2.98, ground + 0.44, 0.80))
    for i, (gen, few, many) in enumerate(COUNTS):
        n = round(100 * few / many)
        x0, y0 = 0.22 + 1.30 * i, 0.46
        for j in range(100):
            x, y = x0 + STEP * (j % 10), y0 + STEP * (9 - j // 10)
            on = j < n
            c.circle((x, y), 0.037 if on else 0.027, fill=RED if on else "white", color="ink", width=0.6 if on else 0.4)
        mid = x0 + 4.5 * STEP
        say(c, mid, 0.29, f"generation {gen}")
        say(c, mid, 0.10, f"{n} of 100")
