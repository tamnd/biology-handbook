"""A2, Chapter 4, fig:a2-04-load-evidence (section 4). Bone in the arms of players (Kannus and co-workers 1995) and on a space station (LeBlanc and co-workers 2000)."""

from _a2_04 import w
from bhb.figlib import figure
from bhb.figlib import physics as ph

W, H = w(1), 3.55
ARMS = [("top of the upper arm", 15.5, 8.4, 4.6, 4.6), ("shaft of the upper arm", 16.2, 9.8, 3.2, 2.3), ("shaft of the radius", 8.5, 6.6, 3.2, 3.8), ("wrist end of the radius", 12.5, 7.1, 3.9, 4.3)]
MIR = [("arm", -0.04, 0.88), ("leg", -0.34, 0.33), ("spine", -1.06, 0.63), ("neck of the thigh bone", -1.15, 0.84), ("pelvis", -1.35, 0.54), ("upper knob of the thigh bone", -1.56, 0.99)]


def rows(c, x0, x1, n, ticks, wide):
    """A plot with one row for each place; the names stand at the left."""
    c.view(x0 - wide * (x1 - x0), x1 + 0.02 * (x1 - x0), -0.75, n - 0.45)
    for x in ticks:
        c.segment((x, -0.62), (x, n - 0.45), color="light", width=0.5)
        c.label((x, -0.62), f"{x:g}", pos="below", size="footnotesize", tick=True)
    c.segment((x0, -0.62), (x1, -0.62), width=0.5)
    c.segment((0, -0.62), (0, n - 0.45), color="ink", width=0.8)


@figure("a2-04-load-evidence", size=(W, H), aspect="auto", panels=2, cols=1,
        alt="Two plots. Panel a: the difference between playing arm and other arm in percent, for players as filled points and controls as open points, each with "
            "a bar of one standard deviation. Top of the upper arm: 15.5 and 4.6. Its shaft: 16.2 and 3.2. Shaft of the radius: 8.5 and 3.2. Wrist end of the "
            "radius: 12.5 and 3.9. Panel b: change of mineral in percent for each month on a space station: arm minus 0.04, leg minus 0.34, spine minus 1.06, neck "
            "of the thigh bone minus 1.15, pelvis minus 1.35, upper knob of the thigh bone minus 1.56, each with a bar of one standard deviation.")
def load(a, b):
    rows(a, -2, 28, 4, (0, 5, 10, 15, 20, 25), 0.55)
    for k, (name, m, s, m2, s2) in enumerate(ARMS):
        y = 3 - k
        a.text((-2.4, y), r"\strut " + name, pos="left")
        ph.errorbars(a, [m], [y + 0.17], xerr=[s], color="accent", r=2.2)
        ph.errorbars(a, [m2], [y - 0.17], xerr=[s2], color="ink", r=2.0, hollow=True)
    a.caption = "difference between the arms (percent)"
    rows(b, -2.8, 1.2, 6, (-2.5, -2, -1.5, -1, -0.5, 0, 0.5, 1), 0.55)
    for k, (name, m, s) in enumerate(MIR):
        y = 5 - k
        b.text((-2.85, y), r"\strut " + name, pos="left")
        ph.errorbars(b, [m], [y], xerr=[s], color="accent", r=2.2)
    b.caption = "change in each month in space (percent)"
