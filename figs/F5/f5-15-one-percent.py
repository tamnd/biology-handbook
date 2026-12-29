"""F5, Chapter 15, fig:f5-15-one-percent (04-sensitive-to-one-percent.md). The timer and the sizer over 70 generations
with their parameter one percent up, as fitted, and one percent down."""

from _f5_15 import BIRTH, CODE, RULER, SHARE, axes, half, w, words  # noqa: F401
from bhb.figlib import figure

HIGH = 2.6


@figure("f5-15-one-percent", size=(w(1), HIGH), panels=2, cols=2,
        alt="Left, timer: from 2.1 micrometres one line climbs to 4.2 in 70 generations, one stays level and one falls"
            " to 1.0. Right, sizer: three level lines so close together that they are nearly one line at 2.1.")
def percent(cs):
    up, down = "$+1$ \\%", "$-1$ \\%"
    for c, name in zip(cs, ("timer", "sizer")):
        half(c, HIGH)
        f = axes(c, (0, 70), (0, 5), (0.3, 0.45, 1.88, 1.86), [(t, str(t)) for t in (0, 20, 40, 60)],
                 [(q, str(q)) for q in range(6)], "generation", "length at birth (µm)")
        for k, dash in ((1.01, "solid"), (1.0, "dashed"), (0.99, "solid")):
            if name == "timer":
                pts = [(n, BIRTH * k ** n) for n in range(71)]
            else:
                pts = [(0, BIRTH)] + [(n, SHARE * RULER * k) for n in range(1, 71)]
            c.path([f(*p) for p in pts], color="accent" if k != 1 else "ink", width=1.2 if k != 1 else 0.9, dash=dash)
        if name == "timer":
            for k, text, y in ((1.01, up, 0), (1.0, "fitted", 0), (0.99, down, 0)):
                words(c, 1.93, f(70, BIRTH * k ** 70)[1] + y, text, pos="right", color="ink" if k == 1 else "accent")
        else:
            words(c, 1.93, f(70, BIRTH)[1], "all three", pos="right")
        c.caption = name
