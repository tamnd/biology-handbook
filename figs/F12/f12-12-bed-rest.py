"""F12, Chapter 12, fig:f12-12-bed-rest (section 5). Top oxygen uptake of five men in 1966, 1996 and 2006, from Mitchell, Levine and McGuire 2019."""

from _f12_12 import FAINT, say, w
from bhb.figlib import figure

W, H = w(1), 3.30
X0, X1, Y0, Y1 = 0.42, W - 0.02, 0.36, H - 0.36
LO, HI = 2.0, 4.2
DOTS = [(0.62, 3.3, "before"), (1.62, 2.4, "after 3 weeks in bed"), (2.62, 3.9, "after 8 weeks"), (3.28, 2.9, "before"), (4.02, 3.3, "after 6 months"), (4.86, 2.4, "")]
AGES = [(X0, 2.96, "age 20"), (2.96, 4.44, "age 50"), (4.44, X1, "age 60")]


def y_of(v):
    return Y0 + (Y1 - Y0) * (v - LO) / (HI - LO)


@figure("f12-12-bed-rest", size=(W, H), aspect="equal",
        alt="The most oxygen that five men could use, in litres a minute. At 20: 3.3 before bed rest, 2.4 after three weeks in bed, 3.9 after eight weeks of training. At 50: 2.9 before and "
            "3.3 after six months of training. At 60: 2.4. A dashed line marks 3.3.")
def bed(c):
    c.view(0, W, 0, H)
    for i, (a, b, words) in enumerate(AGES):
        c.polygon([(a, Y0), (b, Y0), (b, Y1), (a, Y1)], fill=FAINT if i % 2 == 0 else "white", color=None)
        say(c, (a + b) / 2, Y0 - 0.18, words)
    c.segment((X0, Y0), (X1, Y0), color="ink", width=0.9)
    c.segment((X0, Y0), (X0, Y1), color="ink", width=0.9)
    for v in (2, 3, 4):
        c.segment((X0, y_of(v)), (X0 - 0.05, y_of(v)), color="ink", width=0.9)
        say(c, X0 - 0.09, y_of(v), str(v), pos="left")
    say(c, 0.02, H - 0.13, "litres of oxygen a minute, at full effort", pos="right")
    c.segment((X0, y_of(3.3)), (X1, y_of(3.3)), color="muted", width=0.9, dash="dashed")
    p = [(x, y_of(v)) for x, v, _ in DOTS]
    for a, b, red in ((0, 1, True), (1, 2, False), (3, 4, False)):
        dx, dy = p[b][0] - p[a][0], p[b][1] - p[a][1]
        f = 0.10 / (dx * dx + dy * dy) ** 0.5
        c.arrow((p[a][0] + f * dx, p[a][1] + f * dy), (p[b][0] - f * dx, p[b][1] - f * dy), color="accent" if red else "ink", width=1.8)
    for (x, y), (_, v, _) in zip(p, DOTS, strict=True):
        c.circle((x, y), 0.062, fill="white", color="ink", width=1.4)
    for i, dx, dy in ((0, 0.0, 0.18), (1, 0.0, -0.18), (2, 0.0, 0.18), (3, 0.0, -0.18), (4, 0.0, 0.18), (5, 0.0, 0.18)):
        say(c, p[i][0] + dx, p[i][1] + dy, f"{DOTS[i][1]:.1f}")
    say(c, 0.52, y_of(2.62), "3 weeks", pos="right", color="accent")
    say(c, 0.52, y_of(2.62) - 0.17, "in bed", pos="right", color="accent")
    say(c, 2.88, y_of(2.62), "8 weeks", pos="left")
    say(c, 2.88, y_of(2.62) - 0.17, "of training", pos="left")
    say(c, 3.74, y_of(2.62), "6 months", pos="center")
    say(c, 3.74, y_of(2.62) - 0.17, "of training", pos="center")


