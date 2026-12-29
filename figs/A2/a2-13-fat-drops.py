"""A2, Chapter 13, fig:a2-13-fat-drops (section 6). One millilitre of fat in large and in small drops, and the rim of a small drop. Not to scale."""

import numpy as np

from _a2_13 import lead, oval, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.5
YELLOW = tint("membrane", 0.74)


@figure("a2-13-fat-drops", size=(W, H), aspect="equal",
        alt="At the left one large drop of fat with the words 100 micrometres and 0.06 square metres. In the middle an arrow with the word bile and kneading, "
            "and at the right many small drops with the words 1 micrometre and 6 square metres. Below, one small drop is enlarged: bile acids sit round its rim, and "
            "between them a lipase cuts at the surface.")
def drops(c):
    c.view(0, W, 0, H)
    big = (0.86, 2.82)
    c.circle(big, 0.60, fill=YELLOW, color="ink", width=1.1)
    c.segment((big[0] - 0.60, big[1]), (big[0] + 0.60, big[1]), color="ink", width=0.7, arrow="<->")
    c.text((big[0], big[1] + 0.15), r"\strut 100 µm")
    say(c, big[0], 2.02, r"0.06 $\mathrm{m^2}$")
    c.arrow((1.70, 2.82), (2.95, 2.82), width=2.0, color="accent")
    say(c, 2.32, 3.02, "bile")
    say(c, 2.32, 2.60, "kneading")
    # many small drops in the same room
    rng = np.random.default_rng(13)
    got = []
    m = (3.92, 2.82)
    while len(got) < 82:
        p = m + rng.uniform(-0.74, 0.74, 2) * (1.0, 0.80)
        if ((p[0] - m[0]) / 0.74) ** 2 + ((p[1] - m[1]) / 0.60) ** 2 < 1 and all(np.hypot(*(p - q)) > 0.108 for q in got):
            got.append(p)
    for p in got:
        c.circle(tuple(p), 0.043, fill=YELLOW, color="ink", width=0.6)
    say(c, m[0] + 0.32, 2.02, r"6 $\mathrm{m^2}$")
    say(c, 4.72, 3.22, r"1 µm", pos="right")
    lead(c, (4.74, 3.14), (max(got, key=lambda q: q[0] + q[1])[0] + 0.05, max(got, key=lambda q: q[0] + q[1])[1] + 0.02))
    # one of them, enlarged: the cut-off top of a ball
    z = np.array([2.62, -0.62])
    r = 1.95
    low = min(got, key=lambda q: abs(q[0] - 3.55) + abs(q[1] - 2.30))
    for s, x, y in ((-1, 2.98, 1.46), (1, 4.36, 0.60)):
        c.path([(low[0] + s * 0.05, low[1] - 0.02), (x, y)], color="muted", width=0.6, dash="dashed")
    t = np.radians(np.linspace(20, 160, 90))
    rim = np.stack([z[0] + r * np.cos(t), z[1] + r * np.sin(t)], axis=1)
    c.polygon(rim, fill=YELLOW, color="ink", width=1.1)
    gap = 97
    for a in np.arange(26, 157, 7.6):
        if abs(a - gap) < 11:
            continue
        u = np.array([np.cos(np.radians(a)), np.sin(np.radians(a))])
        n = np.array([-u[1], u[0]])
        p = z + u * (r + 0.02)
        # a bile acid: a flat plate with one side to the fat and one side to the water
        q = [p - n * 0.095, p + n * 0.095, p + n * 0.095 + u * 0.085, p - n * 0.095 + u * 0.085]
        c.polygon(q, fill=tint("water", 0.35), color="ink", width=0.8)
        tail = p + n * 0.095 + u * 0.05
        c.path([tail, tail + n * 0.03 + u * 0.09], color="ink", width=1.0)
    # the lipase, a grain with a cleft that sits on the fat
    u = np.array([np.cos(np.radians(gap)), np.sin(np.radians(gap))])
    p = z + u * (r + 0.13)
    c.polygon(oval(p[0], p[1], 0.26, 0.19), fill="accent", color="ink", width=1.0)
    c.polygon([(p[0] - 0.07, p[1] - 0.20), (p[0] + 0.07, p[1] - 0.20), (p[0] + 0.02, p[1] - 0.02), (p[0] - 0.02, p[1] - 0.02)], fill=YELLOW, color="ink", width=0.7)
    say(c, 2.62, 0.55, "fat")
    say(c, 0.10, 1.40, "bile acid", pos="right")
    lead(c, (0.76, 1.36), (1.26, 0.98))
    say(c, 1.96, 1.80, "lipase", pos="left")
    lead(c, (1.98, 1.78), (2.20, 1.56))
