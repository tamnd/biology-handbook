"""E1, Chapter 7, fig:e1-07-twenty-paths. Twenty paths of the share of a neutral variant in a small and in a large
population, read from the output of sims/E1/drift-beads."""

from _e1_07 import CODE, OUT, plot, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph


@figure("e1-07-twenty-paths", size=(w(1), 2.75), panels=2, cols=2, aspect="equal",
        alt="Two graphs side by side, each with the share of red from 0 to 1 against the generation from 0 to 100. Panel"
            " a, 20 copies: twenty jagged lines start at 0.2 and jump widely. Eighteen end at 0, most of them within"
            " twenty generations, and two climb to 1. Panel b, 1,000 copies: twenty lines start at 0.2 and spread"
            " slowly like a fan. At generation 100 all of them are still between 0 and 1, from 0.02 to 0.61.")
def twenty_paths(a, b):
    t = ph.read_table(str(OUT / "paths.csv"))
    for c, name in ((a, "small"), (b, "large")):
        c.view(0, 2.5, 0, 2.3)
        f = plot(c, (0, 100), (0, 1), (0.36, 0.42, 2.36, 1.98), (0, 25, 50, 75, 100), (0, 0.2, 0.4, 0.6, 0.8, 1),
                 "generation", "share of red")
        for k in range(1, 21):
            y = t[f"{name}_{k}"]
            last = next((i for i, v in enumerate(y) if v in (0, 1)), len(y) - 1)
            won = y[-1] == 1
            c.path([f(x, v) for x, v in zip(t["generation"][:last + 1], y)], color="accent" if won else "ink",
                   width=1.4 if won else 0.5)
        if name == "small":
            for x in (31, 54):
                c.point(f(x, 1), color="accent", r=2.4)
    a.caption = "20 copies"
    b.caption = "1,000 copies"
