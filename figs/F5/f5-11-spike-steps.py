"""F5, Chapter 11, fig:f5-11-spike-steps (05-running-the-four-equations.md). One spike in five steps: the channels above,
and the voltage below, computed from the four equations for a push of 15 mV at 6.3 degrees."""

from _f5_11 import CODE, K, NA, axes, channel, membrane, nums, run, sheet, through, w, words  # noqa: F401
from bhb.figlib import figure

PANELS = 5
SIZE = (w(1), 3.55)
STEPS = [(0.0, "shut", "shut", "a push"), (1.0, "open", "shut", "sodium in"), (1.2, "half", "shut", "the top"),
         (2.2, "blocked", "open", "potassium out"), (4.5, "blocked", "open", "the dip")]


@figure("f5-11-spike-steps", size=SIZE,
        alt="Above, five small pictures of a membrane with a sodium and a potassium channel. 1: both shut. 2: sodium goes"
            " in. 3: the slow gate of sodium is closing. 4: sodium blocked, potassium goes out. 5: potassium still open,"
            " sodium blocked. Below, the computed voltage over 10 milliseconds with the numbers 1 to 5 on the curve.")
def steps(c):
    sheet(c, *SIZE)
    for i, (_, na, k, name) in enumerate(STEPS):
        x, y = 0.06 + 1.035 * i, 2.62
        words(c, x + 0.45, 3.24, str(i + 1))
        membrane(c, x, x + 0.9, y, holes=(x + 0.22, x + 0.68), half=0.13, step=0.06)
        channel(c, x + 0.22, y, NA, na, half=0.13, slow=True)
        channel(c, x + 0.68, y, K, k, half=0.13)
        if na in ("open", "half"):
            through(c, x + 0.22, y, -1, NA, 0.34)
        if k == "open":
            through(c, x + 0.68, y, 1, K, 0.34 if i == 3 else 0.27)
        words(c, x + 0.45, 2.1, name)
    f = axes(c, (0, 10), (-15, 112), (0.55, 0.45, 4.9, 1.62), nums(0, 2, 4, 6, 8, 10), nums(0, 50, 100), "milliseconds",
             "voltage from rest, mV", drop=0.31)
    c.path([f(0, 0), f(10, 0)], color="muted", width=0.5)
    sol = run(15, 10)
    c.path([f(q[0], q[1]) for q in sol[::4]], color="ink", width=1.5)
    away = [(0.14, 0.17), (-0.18, 0.02), (0.17, 0.08), (0.19, 0.07), (0.0, 0.19)]
    for i, (t, *_rest) in enumerate(STEPS):
        t = 0.88 if i == 1 else t
        p = f(t, sol[round(t / 0.005)][1])
        c.point(p, r=2.2)
        words(c, p[0] + away[i][0], p[1] + away[i][1], str(i + 1))
