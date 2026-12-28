"""E1, Chapter 7, fig:e1-07-variety-falls. The expected variety 0.32 (1 - 1/N)^t for N = 20 and N = 1000, with the means
of 10,000 simulated populations from sims/E1/drift-beads."""

from _e1_07 import CODE, OUT, plot, sheet, w, words  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

SIZE = (w(0.85), 2.8)


@figure("e1-07-variety-falls", size=SIZE, aspect="equal",
        alt="A graph of the chance that two random copies differ, from 0 to 0.35, against the generation from 0 to 60. A"
            " curve for 20 copies falls from 0.32 to 0.11 at generation 20 and to 0.015 at generation 60, and round"
            " points lie on it. A line for 1,000 copies falls only from 0.32 to 0.30.")
def variety_falls(c):
    wid, _ = sheet(c, *SIZE)
    t = ph.read_table(str(OUT / "variety.csv"))
    f = plot(c, (0, 60), (0, 0.35), (0.42, 0.42, wid - 0.15, 2.35), range(0, 61, 10), (0, 0.1, 0.2, 0.3), "generation",
             "chance that two copies differ")
    c.path(f.fn(lambda x: 0.32 * (1 - 1 / 1000) ** x, 0, 60, 30), color="ink", width=1.2, dash="dashed")
    c.path(f.fn(lambda x: 0.32 * (1 - 1 / 20) ** x, 0, 60, 120), color="accent", width=1.4)
    for x, y in list(zip(t["generation"], t["simulated_mean"]))[::3]:
        c.point(f(x, y), color="accent", r=2.0)
    words(c, *f(59, 0.272), "1,000 copies", pos="left")
    words(c, *f(18, 0.172), "20 copies", pos="right")
