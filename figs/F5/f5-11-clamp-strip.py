"""F5, Chapter 11, fig:f5-11-clamp-strip (03-holding-the-voltage-still.md). One step of 56 mV under the voltage clamp in
four moments. The current is computed from the four equations with the voltage held."""

from _f5_11 import CODE, K, NA, axes, channel, conductances, membrane, run, sheet, through, w, words  # noqa: F401
from bhb.figlib import figure

PANELS = 4
SIZE = (w(1), 3.1)
HELD = 56.0


def total(s):
    na, k = conductances(s)
    return na * (HELD - 115) + k * (HELD + 12) + 0.3 * (HELD - 10.613)


def amplifier(c, x, y, way):
    """The amplifier under the membrane, with the wire that ends in the axon; way = 1 puts charge in, -1 takes it out."""
    c.polygon([(x - 0.13, y - 0.1), (x + 0.13, y - 0.1), (x, y + 0.13)], width=0.9, fill="white")
    c.path([(x, y + 0.13), (x, y + 0.36)], width=0.9)
    c.path([(x - 0.11, y + 0.36), (x + 0.11, y + 0.36)], width=2.0)
    if way:
        a, b = y + 0.07, y + 0.36
        c.arrow((x + 0.23, a if way > 0 else b), (x + 0.23, b if way > 0 else a), width=1.2)
        c.text((x + 0.32, y + 0.21), "+", pos="right", gap=0)


@figure("f5-11-clamp-strip", size=SIZE,
        alt="Four panels, each with a piece of membrane and a small graph of the current up to that moment. 1: channels"
            " shut, no current. 2: the voltage is stepped to 56 millivolts, channels still shut. 3: sodium ions go in and"
            " the curve dips below zero. 4: potassium ions go out and the curve rises above zero and stays there.")
def strip(c):
    sheet(c, *SIZE)
    sol = run(HELD, 8, held=True)[::4]
    moments = [("rest", "0 mV", -0.6, "shut", "shut", 0), ("the step", "56 mV", 0.0, "shut", "shut", 1),
               ("early", "56 mV", 0.7, "open", "shut", -1), ("late", "56 mV", 8.0, "blocked", "open", 1)]
    for i, (name, volts, until, na, k, way) in enumerate(moments):
        x = 0.32 + 1.24 * i
        words(c, x + 0.45, 2.85, f"{i + 1}~~{name}")
        y = 2.2
        membrane(c, x - 0.1, x + 0.96, y, holes=(x + 0.17, x + 0.67))
        channel(c, x + 0.17, y, NA, na, slow=True)
        channel(c, x + 0.67, y, K, k)
        if na == "open":
            through(c, x + 0.17, y, -1, NA, 0.34)
        if k == "open":
            through(c, x + 0.67, y, 1, K, 0.34)
        amplifier(c, x + 0.45, 1.4, way)
        words(c, x - 0.1, 1.42, volts, pos="right", size="footnotesize")
        f = axes(c, (-1.2, 8), (-1700, 1700), (x, 0.4, x + 0.9, 1.06), [], [], "", "", over=0.06, xat=0)
        c.text(f(-1.2, 0), "0", pos="left", size="footnotesize", gap=2.6, tick=True)
        pts = [f(-1.2, 0), f(min(until, 0), 0)]
        if until > 0:
            pts += [f(0, total(sol[1][1:]))] + [f(q[0], total(q[1:])) for q in sol[1:] if q[0] <= until + 1e-9]
        c.path(pts, color="ink", width=1.4)
        c.point(pts[-1], r=2.0)
        if i:
            c.path([(x - 0.21, 0.34), (x - 0.21, 2.95)], color="light", width=0.6)
    words(c, 0.4, 0.98, "out", pos="right", size="footnotesize", color="mutedtext")
    words(c, 0.4, 0.45, "in", pos="right", size="footnotesize", color="mutedtext")
    words(c, 2.5, 0.12, "current through the membrane during the first 8 milliseconds")
