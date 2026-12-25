"""F1, Chapter 15, fig:slopes. The two candidate slopes: a three-quarter line and a two-thirds line that agree at a

small animal spread apart as the mass rises, until at whale size they differ by about a factor of three. Over the
range of one study the two lines sit almost on top of each other.
"""

from _f1_15 import CODE, logpos, w  # noqa: F401
from bhb.figlib import figure

X0, X1 = 1.5, 9.8
Y0, Y1 = 1.0, 5.0
LOX, HIX = 1e-2, 1e5
LOY, HIY = 1e-1, 1e5


def ax(v):
    return logpos(v, LOX, HIX, X0, X1)


def ay(v):
    return logpos(v, LOY, HIY, Y0, Y1)


@figure("f1-15-slopes", size=(w(0.85), 2.9), aspect="auto",
        alt="A chart with both axes logarithmic, body mass across and resting power up. Two straight lines start"
            " together at the left, at a small mass, and spread apart to the right as mass rises. The upper,"
            " steeper line is marked slope three quarters, Kleiber and the network theory. The lower, less steep"
            " line is marked slope two thirds, the surface rule. At the small-mass end the lines almost touch; at"
            " the large-mass end a gap opens between them, marked a factor of about three at whale size.")
def slopes(c):
    # Axes.
    c.segment((X0, Y0), (X1, Y0), color="muted", width=1.0, arrow="->")
    c.segment((X0, Y0), (X0, Y1 + 0.2), color="muted", width=1.0, arrow="->")
    for p in range(-2, 6):
        x = ax(10.0 ** p)
        c.tick((x, Y0), (0, -1), length=3.0, color="muted")
        c.label((x, Y0 - 0.14), rf"10^{{{p}}}", pos="below", size="footnotesize", color="mutedtext", tick=True)
    c.text(((X0 + X1) / 2, Y0 - 0.6), "body mass / kg", pos="below", size="footnotesize", color="mutedtext")
    c.text((X0 + 1.7, Y1 + 0.1), "resting power / W", pos="center", size="footnotesize", color="mutedtext")

    # The two lines, both anchored at the mouse (0.025 kg, 0.2 W).
    def b34(m):
        return 3.4 * m ** 0.75

    def b23(m):
        return 2.34 * m ** (2.0 / 3.0)

    c.path([(ax(1e-2), ay(b34(1e-2))), (ax(1e5), ay(b34(1e5)))], color="ink", width=1.2)
    c.path([(ax(1e-2), ay(b23(1e-2))), (ax(1e5), ay(b23(1e5)))], color="ink", width=1.0, dash="dashed")

    c.text((ax(3e3), ay(b34(3e3)) + 0.3), "slope 3/4", pos="center", size="footnotesize")
    c.text((ax(3e3), ay(b23(3e3)) - 0.3), "slope 2/3", pos="center", size="footnotesize", color="mutedtext")

    # The gap at whale size.
    c.point((ax(0.025), ay(0.2)), color="ink", r=2.0)
    c.text((ax(0.025), ay(0.2) - 0.28), "mouse", pos="below", size="footnotesize", color="mutedtext")
    c.segment((ax(1e5), ay(b23(1e5))), (ax(1e5), ay(b34(1e5))), color="accent", width=1.1)
    c.text((ax(1e5) - 0.1, ay((b23(1e5) * b34(1e5)) ** 0.5)), "about", pos="left", size="footnotesize",
           color="mutedtext")
    c.text((ax(1e5) - 0.1, ay((b23(1e5) * b34(1e5)) ** 0.5) - 0.35), "3 times", pos="left", size="footnotesize",
           color="mutedtext")
