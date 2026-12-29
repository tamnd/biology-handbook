"""F5, Chapter 12, fig:f5-12-gillespie-strip. One round of the method of Gillespie in four panels."""

import math

from _f5_12 import CODE, sheet, thread, w, words  # noqa: F401
from bhb.figlib import figure, tint

SIZE = (w(1), 2.0)
PLACES = [(-0.26, 0.24, 12), (0.24, 0.22, -18), (0.0, 0.03, 4), (-0.26, -0.2, -20), (0.26, -0.2, 14)]


@figure("f5-12-gillespie-strip", size=SIZE, aspect="equal",
        alt="Four panels. 1, add the rates: five wavy threads, 0.4 up, 0.5 down, 0.9 in all. 2, when: a clock, wait 0.32 minutes. 3, which: a ruler from 0 to 1, divided at 0.44 into up and down, with a mark at 0.62 in the part marked down. 4, do the step: four wavy threads and one that is broken into pieces.")
def gillespie_strip(c):
    wid, hei = sheet(c, *SIZE)
    step = wid / 4
    mid = [step * (k + 0.5) for k in range(4)]
    for k, title in enumerate(("1. add the rates", "2. when", "3. which", "4. do the step")):
        c.rounded_rect(mid[k] - step / 2 + 0.04, 0.03, mid[k] + step / 2 - 0.04, hei - 0.03, 0.06, color="muted", width=0.6)
        words(c, mid[k], hei - 0.17, title)
    y = 1.05
    for dx, dy, a in PLACES:
        thread(c, mid[0] + dx, y + dy, 0.4, a)
    words(c, mid[0], 0.42, "0.4 up, 0.5 down")
    words(c, mid[0], 0.22, "0.9 in all")
    x, r = mid[1], 0.36
    hand = math.radians(90 - 360 * 0.32)
    c.polygon([(x, y)] + [(x + r * math.cos(math.radians(90 - 360 * 0.32 * k / 30)),
                           y + r * math.sin(math.radians(90 - 360 * 0.32 * k / 30))) for k in range(31)],
              fill=tint("accent", 0.75), color=None)
    c.circle((x, y), r, color="ink", width=1.2)
    for k in range(12):
        a = math.radians(30 * k)
        q = 0.8 if k % 3 == 0 else 0.88
        c.segment((x + q * r * math.cos(a), y + q * r * math.sin(a)), (x + r * math.cos(a), y + r * math.sin(a)), width=0.7)
    c.segment((x, y), (x + 0.74 * r * math.cos(hand), y + 0.74 * r * math.sin(hand)), color="accent", width=1.6, arrow="->")
    c.point((x, y), color="ink", r=1.6)
    words(c, x, 0.32, "wait 0.32 minutes")
    long, y0, y1 = 1.04, 0.86, 1.1
    x0 = mid[2] - long / 2
    c.polygon([(x0, y0), (x0 + 0.444 * long, y0), (x0 + 0.444 * long, y1), (x0, y1)], fill="white", width=0.9)
    c.polygon([(x0 + 0.444 * long, y0), (x0 + long, y0), (x0 + long, y1), (x0 + 0.444 * long, y1)],
              fill=tint("ink", 0.85), width=0.9)
    words(c, x0 + 0.222 * long, (y0 + y1) / 2, "up")
    words(c, x0 + 0.722 * long, (y0 + y1) / 2, "down")
    for v, name in ((0, "0"), (0.444, "0.44"), (1, "1")):
        c.tick((x0 + v * long, y0), (0, 1))
        c.label((x0 + v * long, y0), name, pos="below", size="footnotesize", gap=2.6, tick=True)
    c.segment((x0 + 0.62 * long, y1 + 0.24), (x0 + 0.62 * long, y1 + 0.02), color="accent", width=1.4, arrow="->")
    c.label((x0 + 0.62 * long, y1 + 0.33), "0.62", pos="center", gap=0, color="accent")
    words(c, mid[2], 0.32, "so one step down")
    for k, (dx, dy, a) in enumerate(PLACES):
        if k != 2:
            thread(c, mid[3] + dx, y + dy, 0.4, a)
    for part, dy in (((0.0, 0.2), 0.02), ((0.3, 0.45), -0.025), ((0.58, 0.72), 0.03), ((0.82, 1.0), -0.01)):
        thread(c, mid[3], y + 0.03 + dy, 0.46, 4, "muted", part=part)
    words(c, mid[3], 0.32, "four are left")
