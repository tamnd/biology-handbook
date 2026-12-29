"""M1, Chapter 11, fig:m1-11-flat-complex (section 3). The complex, the substrate and the product, calculated from the rates of the three steps
with made-up numbers and without the law of Michaelis and Menten. Micromoles per litre and seconds."""

from _m1_11 import Plot, say, w
from bhb.figlib import figure

W, H = w(1), 2.95
E0, S0, K1, KB, K2 = 1.0, 100.0, 1.0, 15.0, 5.0


def course(end, dt=1e-4, keep=100):
    """Rows (time, substrate, complex, product) by the method of Runge and Kutta."""
    def d(s, x):
        made = K1 * (E0 - x) * s
        return KB * x - made, made - (KB + K2) * x
    s, x, rows = S0, 0.0, [(0.0, S0, 0.0, 0.0)]
    for k in range(1, round(end / dt) + 1):
        a = d(s, x)
        b = d(s + dt / 2 * a[0], x + dt / 2 * a[1])
        g = d(s + dt / 2 * b[0], x + dt / 2 * b[1])
        h = d(s + dt * g[0], x + dt * g[1])
        s += dt / 6 * (a[0] + 2 * b[0] + 2 * g[0] + h[0])
        x += dt / 6 * (a[1] + 2 * b[1] + 2 * g[1] + h[1])
        if k % keep == 0:
            rows.append((k * dt, s, x, S0 - s - x))
    return rows


@figure("m1-11-flat-complex", size=(W, H), aspect="equal",
        alt="Two plots calculated with made-up numbers, in micromoles per litre against seconds. Left, from 0 to 0.1 seconds: the complex rises from zero, bends, and "
            "runs level at 0.83 after about 0.04 seconds. Right, from 0 to 20 seconds: the substrate falls from 100 to 26 and the product rises from 0 to 73. They cross "
            "at about 13 seconds. The complex, drawn a hundred times enlarged, stays near 80 and sinks to 57 at the end.")
def flat(c):
    c.view(0, W, 0, H)
    f = Plot(c, (0.46, 0.52, 2.24, 2.34), (0, 0.104), (0, 1.0))
    f.frame([(0, "0"), (0.05, "0.05"), (0.1, "0.1")], [(0, "0"), (0.5, "0.5"), (1, "1")])
    c.path([f(t, x) for t, _, x, _ in course(0.1, keep=10)], color="protein", width=2.0)
    say(c, 1.60, 1.80, "complex", color="protein")
    g = Plot(c, (3.06, 0.52, 4.86, 2.34), (0, 20.5), (0, 100))
    g.frame([(k, str(k)) for k in (0, 5, 10, 15, 20)], [(0, "0"), (50, "50"), (100, "100")])
    rows = course(20, keep=2000)
    assert round(rows[-1][1]) == 26 and round(rows[-1][3]) == 73
    c.path([g(t, s) for t, s, _, _ in rows], color="series1", width=1.8)
    c.path([g(t, p) for t, _, _, p in rows], color="series1", width=1.8, dash="dashed")
    c.path([g(t, 100 * x) for t, _, x, _ in rows[1:]], color="protein", width=2.0)
    say(c, g(6.2, 0)[0], g(0, 91)[1], r"complex $\times$ 100", pos="right", color="protein", gap=0)
    say(c, g(8.4, 0)[0], g(0, 16)[1], "product", pos="right", gap=0, color="series1")
    say(c, g(0.6, 0)[0], g(0, 56)[1], "substrate", pos="right", gap=0, color="series1")
    for x in (1.35, 3.96):
        say(c, x, 0.13, "time in seconds")
    for x in (0.08, 2.68):
        say(c, x, 2.76, "µmol/L", pos="right", gap=0)
