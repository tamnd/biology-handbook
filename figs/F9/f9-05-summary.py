"""F9, Chapter 5, fig:f9-05-summary. The chapter in four pictures."""

from _f9_05 import CODE, SANDS, box, flat, number, smooth, stones, upright, w, words  # noqa: F401
from bhb.figlib import figure

TOP = [(0.0, 7.3), (0.9, 7.55), (1.6, 7.2), (2.4, 7.5), (3.1, 7.15), (3.9, 7.5), (4.6, 7.3), (5.5, 7.45)]
CRITICS = [("Jenkin", "rare gifts are lost"), ("Thomson", "too little time"), ("Mivart", "what use is a half?")]


@figure("f9-05-summary", size=(w(1), 3.3), aspect="equal",
        alt="Four panels. Panel a: flat layers on upright layers with the numbers 1 to 5. Panel b: a line from 1835,"
            " seen, to 1845, printed. Panel c: two dashed bars that end on 3 June and 18 June. Panel d: Jenkin, rare"
            " gifts are lost; Thomson, too little time; Mivart, what use is a half?")
def summary(c):
    c.view(0, 15.87, 0, 9.9)
    for x, y, name in ((3.7, 5.35, "(a) order without years"), (11.9, 5.35, "(b) ten years apart"),
                       (3.7, 0.3, "(c) one letter, two answers"), (11.9, 0.3, "(d) three critics")):
        c.text((x, y), "\\strut " + name, pos="center", size="footnotesize", color="ink")
    # (a) the cliff: 1 settled, 2 turned, 3 worn, 4 new beds, 5 cut by the sea
    a, b = 0.6, 5.2
    base = [(a, smooth(TOP, a)), *TOP[1:-1], (b, smooth(TOP, b))]
    flat(c, a, b, [7.3, 8.3, 8.8, 9.35], SANDS, base=base)
    upright(c, a, b, 5.95, TOP)
    stones(c, [(1.62, 7.33), (3.12, 7.28), (3.35, 7.4)], r=0.12)
    for n, y, at in ((4, 8.85, 5.2), (3, 7.95, 5.2), (2, 7.05, 5.2), (1, 6.15, 5.2)):
        target = {4: 8.6, 3: 7.42, 2: 6.8, 1: 6.15}[n]
        c.segment((at, target), (6.1, y), color="accent", width=0.7)
        number(c, 6.35, y, n, r=0.32)
    c.segment((a - 0.02, 5.95), (a - 0.02, 9.35), color="ink", width=1.8)
    number(c, 0.32, 9.55, 5, r=0.32)
    # (b) seen and printed
    c.segment((9.2, 7.3), (14.6, 7.3), color="muted", width=1.2)
    for x, year, word in ((9.2, "1835", "seen"), (14.6, "1845", "printed")):
        c.point((x, 7.3), color="accent", r=3.6)
        c.text((x, 7.95), "\\strut " + year, pos="center", size="footnotesize", color="ink")
        c.text((x, 6.65), "\\strut " + word, pos="center", size="footnotesize", color="ink")
    # (c) two answers
    for x0, x1, y, day in ((0.6, 4.05, 3.6, "3 June"), (1.75, 4.65, 2.0, "18 June")):
        c.polygon([(x0, y - 0.28), (x1, y - 0.28), (x1, y + 0.28), (x0, y + 0.28)], fill="white", color="accent",
                  width=1.1, dash="dashed")
        c.text((x1 + 0.1, y), "\\strut " + day, pos="right", size="footnotesize", color="ink")
    # (d) the critics
    for k, (who, what) in enumerate(CRITICS):
        y = 4.15 - 1.3 * k
        box(c, 9.3, y, 2.3, 0.92, [who], 0.5)
        c.text((10.65, y), "\\strut " + what, pos="right", size="footnotesize", color="ink")
