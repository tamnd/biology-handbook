"""F5, Chapter 11, fig:f5-11-circuit (02-the-membrane-as-a-circuit.md). The membrane with three kinds of channels, and the
circuit that stands for it."""

from _f5_11 import CODE, K, NA, channel, membrane, sheet, through, w, words  # noqa: F401
from bhb.figlib import figure
from bhb.figlib import physics as ph

SIZE = (w(1), 2.75)


@figure("f5-11-circuit", size=SIZE,
        alt="Left, a membrane of lipids with three channels: sodium goes in, potassium goes out, and a small third one is"
            " marked leak. Right, a circuit: a wire for the outside at the top and one for the inside at the bottom,"
            " joined by four branches: a capacitor C, and three resistors with a battery each. The batteries of sodium"
            " and potassium point in opposite directions.")
def circuit(c):
    sheet(c, *SIZE)
    y = 1.3
    xs = (0.45, 1.15, 1.8)
    membrane(c, 0.05, 2.15, y, holes=[*xs[:2], (xs[2], 0.09)], thick=0.3)
    channel(c, xs[0], y, NA, thick=0.3)
    channel(c, xs[1], y, K, thick=0.3)
    channel(c, xs[2], y, "ink", thick=0.3, half=0.09, k=0.55)
    through(c, xs[0], y, -1, NA, 0.42)
    through(c, xs[1], y, 1, K, 0.42)
    words(c, xs[0], y + 0.6, "sodium", color=NA)
    words(c, xs[1], y - 0.62, "potassium", color=K)
    words(c, xs[2], y - 0.4, "leak")
    words(c, 1.1, 2.18, "outside", color="mutedtext")
    words(c, 1.1, 0.42, "inside", color="mutedtext")
    top, low, mid = 2.18, 0.42, 1.24
    bx = (2.85, 3.45, 4.12, 4.78)
    ph.wire(c, [(bx[0], top), (bx[3], top)])
    ph.wire(c, [(bx[0], low), (bx[3], low)])
    ph.capacitor(c, (bx[0], top), (bx[0], low), "C", size=0.09, plate=0.14, side=-1)
    for x, name, col, up in ((bx[1], "Na", NA, False), (bx[2], "K", K, True), (bx[3], "L", "ink", True)):
        ph.resistor(c, (x, top), (x, mid), rf"g_\mathrm{{{name}}}", size=0.5, side=1, color=col)
        ends = ((x, low), (x, mid)) if up else ((x, mid), (x, low))
        ph.battery(c, *ends, None, size=0.09, plate=0.13, signs=False, color=col)
        c.label((x + 0.15, (mid + low) / 2), rf"E_\mathrm{{{name}}}", pos="right", color=col, gap=1.5)
        s = 1 if up else -1
        c.label((x - 0.1, (mid + low) / 2 + s * 0.13), "+", pos="center", color=col, size="footnotesize", gap=0, tick=True)
        if name != "L":
            c.arrow((x - 0.17, 1.52), (x + 0.17, 1.9), color=col, width=0.8)
        for q in (top, low):
            ph.junction(c, (x, q))
    words(c, (bx[0] + bx[3]) / 2, 2.4, "outside", color="mutedtext")
    words(c, (bx[0] + bx[3]) / 2, 0.2, "inside", color="mutedtext")
