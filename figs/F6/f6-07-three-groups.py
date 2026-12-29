"""F6, Chapter 7, fig:f6-07-three-groups. The body mass of 342 penguins, one sign for each bird.

The signs stand in columns of 50 g, so a sign is at most 25 g away from its value.
"""

from collections import Counter

from _f6_07 import mark, rows, say, w
from bhb.figlib import figure

W, H = w(1), 3.58
STEP, BASE = 0.0595, {"Adelie": 2.62, "Chinstrap": 1.62, "Gentoo": 0.50}
SERIES = {"Adelie": "series1", "Chinstrap": "series2", "Gentoo": "series3"}
FACTS = {"Adelie": (151, 2850, 4775, 3701), "Chinstrap": (68, 2700, 4800, 3733), "Gentoo": (123, 3950, 6300, 5076)}


def at(mass):
    """The place on the page of a mass in g."""
    return 0.16 + (mass - 2500) * 4.92 / 4000


@figure("f6-07-three-groups", size=(W, H), aspect="equal",
        alt="Body mass from 2,500 to 6,500 g, with one sign for each bird. The mean of the 151 Adélie penguins is "
            "3,701 g, of the 68 chinstrap penguins 3,733 g and of the 123 gentoo penguins 5,076 g. The upper two "
            "rows lie over the same range, and the gentoo row lies to the right.")
def three_groups(c):
    c.view(0, W, 0, H)
    low = 0.42
    c.segment((at(2500) - 0.08, low), (at(6500) + 0.08, low), color="ink", width=0.8)
    for v in range(2500, 6501, 500):
        c.segment((at(v), low), (at(v), low - 0.05), color="ink", width=0.8)
        if v % 1000 == 0:
            say(c, at(v), low - 0.17, f"{v:,}")
    say(c, at(6500), low - 0.17, "g")
    table = [r for r in rows() if r["Body Mass (g)"] != "NA"]
    for kind, base in BASE.items():
        mass = [int(r["Body Mass (g)"]) for r in table if r["Species"].startswith(kind)]
        n, least, most, mean = FACTS[kind]
        assert (len(mass), min(mass), max(mass), round(sum(mass) / len(mass))) == FACTS[kind]
        stack = Counter()
        for m in sorted(mass):
            place = min(m // 50 * 50 + 12.5, most)
            mark(c, at(max(place, least)), base + 0.035 + STEP * stack[place], kind, r=0.0275)
            stack[place] += 1
        up = base + 0.10 + STEP * max(stack.values())
        c.segment((at(mean), base), (at(mean), up), color="ink", width=1.3)
        c.segment((at(least) - 0.06, base), (at(most) + 0.06, base), color="light", width=0.7)
        say(c, at(mean) + (0.03 if kind != "Gentoo" else 0.0), up + 0.09, "mean " + f"{mean:,}")
        x = 5050 if kind != "Gentoo" else 2520
        mark(c, at(x) + 0.05, base + 0.42, kind, r=0.055)
        say(c, at(x) + 0.15, base + 0.42, {"Adelie": r"Adélie", "Chinstrap": "chinstrap", "Gentoo": "gentoo"}[kind], pos="right", color=SERIES[kind])
        say(c, at(x) + 0.15, base + 0.22, f"{n} birds", pos="right")
