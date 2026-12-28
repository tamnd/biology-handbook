"""F12, Chapter 10, fig:f12-10-shark (05-a-sense-we-lack.md). The five steps of Kalmijn (1971)."""

from _f12_10 import SAND, SEA, box, field, flatfish, line, oval, put, say, shark, tint, w
from bhb.figlib import figure

W, H = w(1), 3.30
PANELS = 5
PW, PH = 1.70, 1.34
GAP = (W - 3 * PW) / 2
JELLY = tint("#2493B8", 0.62)


def rods(c, x, y):
    for m in (-0.13, 0.13):
        c.path([(x + m, y - 0.10), (x + m, y + 0.08)], color="ink", width=3.4)
        line(c, (x + m, y - 0.10), (x + m * 2.0, y - 0.19), (x + 0.55, y - 0.215 - 0.03 * (m > 0)), width=0.9)


@figure("f12-10-shark", size=(W, H), aspect="equal",
        alt="Five panels, each with a small shark in water above sand. Panel a: a flat fish lies under the sand, coloured curves rise from it, and the shark dives at it. Panel b: the fish lies in a box of "
            "jelly, coloured curves rise from it, and the shark dives at it. Panel c: pieces of fish lie in the box, there are no curves, and the shark swims on. Panel d: the live fish lies in the box "
            "with a film over it, the curves stay under the film, and the shark swims on. Panel e: two metal rods with wires stand in the sand, curves rise from them, and the shark dives at them.")
def shark_steps(c):
    c.view(0, W, 0, H)
    names = ("(a)~under sand", "(b)~in jelly", "(c)~dead pieces", "(d)~under film", "(e)~no fish")
    for k in range(PANELS):
        x0 = (k % 3) * (PW + GAP)
        y0 = H - PH - 0.02 if k < 3 else H - 2 * PH - 0.02 - 0.32
        floor = y0 + 0.54
        cx, cy = x0 + 1.06, y0 + 0.28
        c.polygon(box(x0, y0, x0 + PW, y0 + PH), fill=SEA, color=None)
        c.polygon(box(x0, y0, x0 + PW, floor), fill=SAND, color=None)
        c.path([(x0, floor), (x0 + PW, floor)], color=tint("#8A6A48", 0.2), width=1.0)
        if k in (1, 2, 3):
            c.polygon(box(cx - 0.44, cy - 0.16, cx + 0.44, cy + 0.16), fill=JELLY, color="ink", width=0.9)
        if k in (0, 1, 3):
            flatfish(c, put(cx, cy - 0.02, 0.95, flip=True))
        if k == 2:
            for u, v, a in ((-0.24, 0.02, 20), (-0.03, -0.04, -15), (0.22, 0.03, 40)):
                c.polygon(put(cx + u, cy + v, 1, a)([(-0.075, -0.045), (0.075, -0.05), (0.07, 0.045), (-0.07, 0.05)]), fill=tint("#8A6A48", 0.35), color="ink", width=0.7)
        if k == 4:
            rods(c, cx, cy)
        if k in (0, 1, 4):
            field(c, cx, cy + 0.08, (0.22, 0.34), 0.80)
        if k == 3:
            field(c, cx, cy + 0.02, (0.17,), 0.62)
            c.path([(cx - 0.52, cy + 0.205), (cx + 0.52, cy + 0.205)], color="ink", width=2.6)
        if k in (0, 1, 4):
            shark(c, put(x0 + 0.66, floor + 0.41, 0.90, -36))
        else:
            shark(c, put(x0 + 0.80, floor + 0.50, 0.98, 3))
            c.arrow((x0 + 1.36, floor + 0.53), (x0 + 1.60, floor + 0.54), width=1.3)
        c.polygon(box(x0, y0, x0 + PW, y0 + PH), fill=None, color="ink", width=0.9)
        say(c, x0 + PW / 2, y0 - 0.13, names[k])
    # the sixth place: what the marks mean
    x0, y = 2 * (PW + GAP) + 0.10, H - 2 * PH - 0.34 + PH - 0.28
    field(c, x0 + 0.22, y - 0.10, (0.12, 0.21), 0.80)
    say(c, x0 + 0.52, y, "electric field", pos="right")
    c.path([(x0 + 0.02, y - 0.40), (x0 + 0.42, y - 0.40)], color="ink", width=2.6)
    say(c, x0 + 0.52, y - 0.40, "plastic film", pos="right")
    c.polygon(box(x0 + 0.04, y - 0.89, x0 + 0.40, y - 0.71), fill=JELLY, color="ink", width=0.9)
    say(c, x0 + 0.52, y - 0.80, "box of jelly", pos="right")
