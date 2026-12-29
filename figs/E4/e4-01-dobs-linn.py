"""E4, Chapter 1, fig:e4-01-dobs-linn (06-ash-between-fossils.md). The heights are from the Geological Society's page on
Dob's Linn (the boundary 1.6 m above the base of the Birkhill Shale) and from Tucker and others (1990), whose dates are
printed: the ash beds lie 4.5 m below and 6 m above the boundary."""

from _e4_01 import ASH, CODE, SHALE, lead, rect, say, two_rows, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(0.9), 3.55
K = 0.225                        # inches for one metre of rock
LOW, TOP = -6.0, 8.0
XC, WIDE = 0.72, 0.95


def up(m):
    return 0.12 + K * (m - LOW)


@figure("e4-01-dobs-linn", size=(W, H), aspect="equal",
        alt="A column of rock, grey below and black above, with pale ash beds 4.5 metres below the boundary, marked 445.7, and 6 metres above it, marked 438.7, and a graptolite at the boundary.")
def column(c):
    c.view(0, W, 0, H)
    x0, x1 = XC, XC + WIDE
    c.polygon(rect(x0, up(LOW), x1, up(-1.6)), fill=tint("muted", 0.62), color=None, width=0)
    c.polygon(rect(x0, up(-1.6), x1, up(TOP)), fill=SHALE, color=None, width=0)
    r = sh.rng("e4-01-dobs", 4)
    for k in range(16):                         # thin beds
        y = LOW + 0.3 + 4.2 * k / 16
        a = r.rand() * 0.3
        c.segment((x0 + a, up(y)), (x0 + a + 0.45 + 0.2 * r.rand(), up(y)), color="muted", width=0.4)
    for k in range(24):
        y = -1.4 + 9.2 * k / 24
        a = r.rand() * 0.3
        c.segment((x0 + a, up(y)), (x0 + a + 0.45 + 0.2 * r.rand(), up(y)), color="muted", width=0.4)
    for m in (-4.5, 6.0):
        c.polygon(rect(x0, up(m) - 0.045, x1, up(m) + 0.045), fill=ASH, color="ink", width=0.5)
    c.polygon(rect(x0, up(LOW), x1, up(TOP)), fill=None, color="ink", width=1.0)
    # the scale
    c.segment((x0 - 0.12, up(LOW)), (x0 - 0.12, up(TOP)), color="ink", width=0.6)
    for m in range(-6, 9, 2):
        c.tick((x0 - 0.12, up(m)), (-1, 0), 3.0)
        if m not in (-6, 8):
            say(c, x0 - 0.18, up(m), f"$-{-m}$" if m < 0 else str(m), pos="left")
    say(c, x0 - 0.18, up(TOP) - 0.02, "8 m", pos="left")
    # the names at the right
    x = x1 + 0.12
    for m, t in ((6.0, ("438.7 ± 2.1", "million years")), (-4.5, ("445.7 ± 2.4", "million years"))):
        lead(c, (x1 + 0.03, up(m)), (x + 0.1, up(m)))
        say(c, x + 0.16, up(m), f"ash, {t[0]} million years", pos="right")
    say(c, x, up(3.7), "Birkhill Shale", pos="right", color="mutedtext")
    say(c, x, up(-2.75), "Hartfell Shale", pos="right", color="mutedtext")
    c.segment((x0 - 0.06, up(0)), (x + 0.62, up(0)), color="accent", width=1.8)
    say(c, x + 0.68, up(0), "base of the Silurian", pos="right")
    two_rows(c, x + 0.24, up(1.18), 0.4, wide=0.17, cups=8)
    say(c, x + 0.52, up(1.3), "\\textit{Akidograptus ascensus}", pos="right")
