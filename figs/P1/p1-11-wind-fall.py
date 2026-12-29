"""P1, Chapter 11, fig:p1-11-wind-fall (section 6). Two fruits let go 10 m above the ground in a wind of 2 m/s, drawn to one scale from the measured fall speeds
(Nave and others 2021, 1.10 m/s; Cummins and others 2018, 0.391 m/s)."""

from _p1_11 import GREY, SOIL, parachute, samara, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.95
WIND, HIGH = 2.0, 10.0
FALL = {"maple": 1.10, "dandelion": 0.391}


@figure("p1-11-wind-fall", size=(W, H), aspect="equal",
        alt="Above, two fruits drawn large: a maple fruit with a flat wing, falls 1.1 metres in a second, and a dandelion fruit under a disc of bristles, falls 0.39 metres in a second. "
            "Below, a tree 10 metres high at the left and two straight paths from its top down to the ground on a scale in metres. The steep path of the maple fruit "
            "ends near 18 metres. The flat path of the dandelion fruit ends near 51 metres.")
def wind_fall(c):
    c.view(0, W, 0, H)
    samara(c, 0.72, 2.42, 0.95, -14)
    say(c, 1.12, 1.98, "maple, 1.1 m/s")
    parachute(c, 3.62, 2.45, 0.78, 4)
    say(c, 3.62, 1.86, "dandelion, 0.39 m/s")
    x0, y0 = 0.46, 0.52
    k = (W - 0.14 - x0) / 55
    X = lambda m: x0 + m * k
    Y = lambda m: y0 + m * k
    c.polygon([(0.02, y0 - 0.06), (W, y0 - 0.06), (W, y0), (0.02, y0)], fill=SOIL, color=None)
    c.path([(0.02, y0), (W, y0)], color="ink", width=1.0)
    c.path([(x0 - 0.10, y0), (x0 - 0.10, Y(5))], color=GREY, width=4.0)
    rs = sh.rng("p1-11", "tree")
    c.polygon(sh.blob(0.30, 0.34, 0.10, rs=rs, n=60) + [x0 - 0.12, Y(6.4)], fill=tint("plastid", 0.5), color="ink", width=0.8)
    for m in range(0, 51, 10):
        c.path([(X(m), y0 - 0.06), (X(m), y0 - 0.12)], color="ink", width=0.8)
        say(c, X(m), 0.29, f"{m}")
    say(c, X(27.5), 0.09, "metres from the tree")
    for n, v in FALL.items():
        far = WIND * HIGH / v
        c.arrow((X(0) + 0.05, Y(HIGH)), (X(far), y0 + 0.02), color="ink", width=1.3, dash="solid" if n == "maple" else "dashed")
    for f in (0.36, 0.70):
        samara(c, X(18.2 * f) + 0.04, Y(10 * (1 - f)), 0.22, 20 - 70 * f)
        parachute(c, X(51.2 * f), Y(10 * (1 - f)) + 0.04, 0.24)
    c.arrow((X(38), Y(9.4)), (X(50), Y(9.4)), color="ink", width=1.6)
    say(c, X(44), Y(9.4) + 0.14, "wind, 2 m/s")
