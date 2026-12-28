"""F12, Chapter 11, fig:f12-11-summary (summary.md). The night, the two reasons and a life."""

from _f12_11 import SOFT, baby, clock, closed, face, head, line, night, put, sack, say, sun, w
from bhb.figlib import figure

W, H, LOW = w(1), 2.20, 0.30
A, B = 1.92, 3.30


@figure("f12-11-summary", size=(W, H - LOW), aspect="equal",
        alt="Three panels. The night: a short stepped line with slow-wave sleep early and REM sleep late. Two reasons: a sack that is filled with sand and a clock with a sun above it. "
            "A life: a baby, a teenager, an adult and an old person, with 14.6, 7.7, 7.2 and 7.0 hours under them.")
def summary(c):
    c.view(0, W, LOW, H)
    for x in (A, B):
        c.segment((x, LOW + 0.04), (x, H - 0.06), color="light", width=0.8)
    head(c, A / 2, H - 0.13, "The night")
    head(c, (A + B) / 2, H - 0.13, "Two reasons")
    head(c, (B + W) / 2, H - 0.13, "A life")
    night(c, 0.08, A - 0.12, {"awake": 1.74, "rem": 1.45, "light": 1.16, "slow": 0.87}, width=1.2, rem=3.0)
    say(c, 0.08, 0.64, "slow-wave", pos="right")
    say(c, 0.08, 0.46, "sleep early", pos="right")
    say(c, A - 0.12, 0.64, "REM", pos="left", color="accent")
    say(c, A - 0.12, 0.46, "sleep late", pos="left", color="accent")
    m = (A + B) / 2
    sack(c, m - 0.32, 0.86, 0.76, 0.9)
    clock(c, m + 0.34, 1.12, 0.25, 9, 0)
    sun(c, m + 0.34, 1.62, 0.085, rays=10, width=0.9)
    say(c, m, 0.64, "time awake")
    say(c, m, 0.46, "and the clock")
    xs = [B + 0.27, B + 0.77, B + 1.22, B + 1.68]
    baby(c, put(xs[0] + 0.0, 1.05, 0.30), 0.7)
    for i, (x, s) in enumerate(((xs[1], 0.40), (xs[2], 0.43), (xs[3], 0.43)), 1):
        q = put(x, 1.17, s)
        face(c, q, "shut", 0.75)
        if i == 1:
            hair(c, q, "ink")
        if i == 2:
            hair(c, q, SOFT)
        if i == 3:
            line(c, *q([(-0.42, -0.155), (-0.36, -0.15), (-0.29, -0.19)]), width=2.0, color="muted")
            line(c, *q([(0.06, 0.20), (0.20, 0.28), (0.36, 0.18), (0.41, 0.02), (0.36, -0.12), (0.27, -0.16)]), width=1.3, color="muted")
    for x, v in zip(xs, ("14.6", "7.7", "7.2", "7.0"), strict=True):
        say(c, x, 0.64, v)
    say(c, (B + W) / 2, 0.46, "hours of sleep")


def hair(c, q, fill):
    c.polygon(q(closed((-0.39, 0.24), (-0.28, 0.45), (-0.04, 0.545), (0.22, 0.50), (0.41, 0.32), (0.465, 0.08), (0.40, -0.16), (0.28, -0.24), (0.20, -0.06), (0.10, 0.12),
                       (-0.06, 0.24), (-0.26, 0.25), n=6)), fill=fill, color="ink", width=0.7)
