"""A2, Chapter 12, fig:a2-12-oxygen-curve. The oxygen dissociation curve of human blood, and the shift in a warm and acid muscle."""

from _a2_12 import Plot, blood, hill, inch, lead, say, w
from bhb.figlib import figure

ALT = ("Panel a: saturation of haemoglobin against the partial pressure of oxygen from 0 to 100 millimetres of mercury. The curve is shaped like a stretched S: flat at the start, steep between 15 and 45, and nearly flat above 70. "
       "Dots mark the lungs at 95 with 97 percent, the mixed blood at rest at 40 with 75 percent, and a hard-working muscle at 20 with 32 percent. "
       "Panel b: the same curve and a second one shifted to the right, for a warm and acid muscle. At 20 the second curve lies clearly lower.")
W, H = w(1), 2.95


@figure("a2-12-oxygen-curve", size=(W, H), alt=ALT)
def oxygen_curve(c):
    inch(c, W, H)
    p = Plot(c, (0.42, 0.72, 2.72, 2.42), (0, 100), (0, 100))
    p.axes((0, 20, 40, 60, 80, 100), (0, 25, 50, 75, 100), "oxygen, mmHg", "places taken, of 100")
    for x, y in ((95, 100 * blood(95)), (40, 100 * blood(40)), (20, 100 * blood(20))):
        p.guide((0, y), (x, y), (x, 0))
    p.curve(lambda q: 100 * blood(q), 0, 100)
    for x in (95, 40, 20):
        p.dot(x, 100 * blood(x), r=3.0)
    say(c, *p(83, 87), "lung")
    say(c, *p(44, 68), "blood at rest", pos="right", gap=0)
    say(c, *p(12, 64), "working")
    say(c, *p(12, 55), "muscle")
    lead(c, p(14, 49), p(18.6, 36))
    say(c, 1.57, 0.10, "(a)~blood on its way")
    p = Plot(c, (3.40, 0.72, 5.10, 2.42), (0, 100), (0, 100))
    p.axes((0, 20, 40, 60, 80, 100), (0, 25, 50, 75, 100), "oxygen, mmHg", "")
    p.guide((20, 0), (20, 100 * hill(20)))
    p.curve(lambda q: 100 * hill(q), 0, 100, color="ink", width=1.4)
    p.curve(lambda q: 100 * hill(q, 35), 0, 100, dash="dashed")
    p.dot(20, 100 * hill(20), r=2.8)
    p.dot(20, 100 * hill(20, 35), r=2.8, color="accent")
    say(c, *p(47, 34), "warm and acid", pos="right", gap=0)
    lead(c, p(46, 35), p(33.5, 46))
    say(c, *p(15, 89), "usual")
    lead(c, p(20, 81), p(33, 100 * hill(33)))
    say(c, 4.25, 0.10, "(b)~the shift")
