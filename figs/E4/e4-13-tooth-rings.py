"""E4, Chapter 13, fig:e4-13-tooth-rings (06-small-mammals-with-a-diary-in-their-teeth.md). Morganucodon beside a thumb, and the rings in the cement of a tooth root.
Numbers after Newham and others 2020; the section is a scheme."""

from _e4_13 import CODE, SKIN, bar, box, curve, lead, merge, limb, put, rings, say, shrew, tint, w  # noqa: F401
from bhb.figlib import figure

W, H = w(1), 3.5
CM = 0.2


@figure("e4-13-tooth-rings", size=(W, H), aspect="equal",
        alt="Left, Morganucodon beside a thumb at one scale. Right, a tooth root from the end with 14 pairs of rings around pale dentine, one pair for one year. Below, bars: Morganucodon 14, Kuehneotherium 9.")
def teeth(c):
    c.view(0, W, 0, H)
    # the animal: 10 cm from rump to snout is 2 inches
    y = 1.98
    c.segment((0.02, y), (2.78, y), color="muted", width=0.8)
    shrew(c, 1.12, y + 0.01, 9.0 * CM * 0.88)
    say(c, 1.5, 3.05, "\\emph{Morganucodon}")
    # a thumb, 6 cm long
    thumb = merge([limb([(0.0, 0.0), (0.45, 0.0), (0.8, 0.0), (1.12, 0.0)], [0.4, 0.38, 0.4, 0.26]), limb([(0.95, 0), (1.17, 0)], [0.34, 0.2])], 0.012)
    c.polygon(put(thumb, 0.55, 1.35), fill=tint("accent", 0.9), color="ink", width=0.9)
    c.polygon(put(curve([(0.88, 0.09), (1.05, 0.12), (1.19, 0.05), (1.19, -0.05), (1.05, -0.12), (0.88, -0.09)], closed=True), 0.55, 1.35), fill="white", color="ink", width=0.7)
    for u in (0.6, 0.64):
        c.spline([(0.55 + u, 1.45), (0.55 + u + 0.02, 1.35), (0.55 + u, 1.25)], color="ink", width=0.5)
    say(c, 1.88, 1.35, "a thumb", pos="right")
    bar(c, 0.2, 0.82, 2 * CM, "2 cm")
    # the root
    x, yy, r = 4.0, 2.55, 0.8
    rings(c, x, yy, 0.36, r, 14)
    say(c, 3.98, 3.48 - 0.06, "root of a tooth, cut across")
    say(c, 3.98, 1.52, "one pair of rings, one year")
    lead(c, (3.98, 1.63), (3.99, 1.835))
    # the bars
    at = lambda n: 3.35 + n * 0.105  # noqa: E731
    say(c, 2.05, 1.05 - 0.02, "most rings found", pos="right")
    for k, (name, n) in enumerate((("\\emph{Morganucodon}", 14), ("\\emph{Kuehneotherium}", 9))):
        v = 0.68 - 0.34 * k
        say(c, 3.28, v, name, pos="left")
        box(c, at(0), at(n), v - 0.09, v + 0.09, tint("accent", 0.25), "ink", 0.8)
        say(c, at(n) + 0.06, v, str(n), pos="right")
