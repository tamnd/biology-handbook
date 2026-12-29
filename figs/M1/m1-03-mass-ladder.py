"""M1, Chapter 3, fig:m1-03-mass-ladder. The calculated fragments of the piece HGLDNYR of hen lysozyme."""

from _m1_03 import CODE, chain, inch, say  # noqa: F401
from bhb.figlib import figure, tint

LINES = [175.12, 338.18, 452.22, 567.25, 680.34, 737.36, 874.42]
STEPS = ["Y", "N", "D", "L or I", "G", "H"]


@figure(
    "m1-03-mass-ladder",
    size=(5.29, 3.0),
    alt=(
        "A chart with m over z from 100 to 900 on the horizontal axis. Seven vertical lines of the same height "
        "stand at 175.12, 338.18, 452.22, 567.25, 680.34, 737.36 and 874.42. Between neighbouring lines are "
        "arrows with the letters Y, N, D, L or I, G and H. The first line carries the letter R. Above the "
        "chart stands the piece as seven beads H, G, L, D, N, Y, R."
    ))
def mass_ladder(c):
    inch(c)
    wide, high = 4.9, 1.35

    def x(m):
        return wide * (m - 100) / 800

    c.arrow((0, 0), (wide + 0.2, 0), width=0.7)
    for m in range(100, 901, 100):
        c.tick((x(m), 0), (0, 1))
        c.label((x(m), 0), f"{m}", pos="below", gap=3, size="footnotesize", tick=True)
    for m in LINES:
        c.segment((x(m), 0), (x(m), high), color="accent", width=2.0)
    for a, b, one in zip(LINES, LINES[1:], STEPS, strict=False):
        c.arrow((x(a) + 0.03, 0.62), (x(b) - 0.03, 0.62), width=0.8)
        c.text(((x(a) + x(b)) / 2, 0.66), one, pos="above")
    c.text((x(LINES[0]) - 0.05, 0.62), "R", pos="left")
    c.label((x(500), -0.2), "m/z", pos="below")
    chain(c, x(500) - 0.78, 1.85, "HGLDNYR", 0.26, 0.105, fill=["white"] * 6 + [tint("accent", 0.6)])
    say(c, x(500) - 0.98, 1.85, "amino end", pos="left", gap=0, color="muted")
    say(c, x(500) + 0.98, 1.85, "carboxyl end", pos="right", gap=0, color="muted")
