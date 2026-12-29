"""F5, Chapter 7, fig:f5-07-weak-strong. The states of rest against the signal for the weak loop (k = 95 per hour) and
the strong loop (k = 125 per hour). The numbers are made up.
"""

from _f5_07 import CODE, STRONG, WEAK, Plot, folded, rests, signal, w  # noqa: F401
from bhb.figlib import figure, tint


@figure("f5-07-weak-strong", size=(w(1), 2.75), aspect="equal",
        alt="Two graphs of copies in the cell against the signal, from minus 15 to 12 copies per hour. The part below"
            " zero is shaded and marked not possible. Panel a, weak loop: the folded curve turns at 7.2, with an arrow"
            " up, and at 2.4, with an arrow down. Panel b, strong loop: it turns at 5.2, with an arrow up, and at"
            " minus 14, in the shaded part.")
def weak_strong(c):
    W = w(1)
    c.view(0, W, 0, 2.75)
    for n, (k, name, top) in enumerate(((WEAK, "(a) weak loop, $q = 1.9$", 162), (STRONG, "(b) strong loop, $q = 2.5$", 226))):
        pl = Plot(c, 0.42 + 2.67 * n, 0.5, 2.08, 1.72, -15, 12, 0, 230)
        c.polygon([pl.p(-15, 0), pl.p(0, 0), pl.p(0, 230), pl.p(-15, 230)], color=None, fill=tint("ink", 0.92))
        pl.axes((-15, -10, -5, 0, 5, 10), (0, 100, 200) if n == 0 else (), "signal, copies per hour", "",
                xfmt=lambda v: f"${v}$")
        c.text((pl.px - 0.02, 2.6), "\\strut " + name, pos="right", gap=0)
        if n == 0:
            c.text((pl.px - 0.02, 2.4), "\\strut copies in the cell", pos="right", gap=0, color="mutedtext")
        c.text((pl.x(-7.5), pl.y(214)), "\\strut not possible", pos="center", color="mutedtext")
        up, down = folded(pl, k, top)
        s1, s2 = signal(up, k), signal(down, k)
        c.segment(pl.p(s1, up + 4), (pl.x(s1), pl.y(rests(s1 + 1e-3, k)[-1]) - 0.03), color="ink", width=1.1, arrow="->")
        if s2 > 0:
            c.segment(pl.p(s2, down - 4), (pl.x(s2), pl.y(rests(s2 - 1e-3, k)[0]) + 0.03), color="ink", width=1.1,
                      arrow="->")
