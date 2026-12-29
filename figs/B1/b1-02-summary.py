"""B1, Chapter 2, fig:b1-02-summary (summary.md). Where from, which kind, which one."""


from _b1_02 import CUT, SWAN, colonies, dish, flask, head, say, w
from bhb.figlib import figure
from bhb.figlib.bio import shape as sh

W, H = w(1), 2.45


@figure("b1-02-summary", size=(W, H), aspect="equal",
        alt="Three panels. Where from: a flask with a bent neck and clear broth, and one with a cut neck and cloudy broth. One kind: a round dish with separate "
            "colonies, and an arrow from one colony to a second dish where all colonies are alike. Which one: a chain of four links, numbered 1 to 4, with the "
            "words found, pure, causes, found again.")
def summary(c):
    c.view(0, W, 0, H)
    x1, x2 = 1.70, 3.40
    for x in (x1, x2):
        c.path([(x, 0.08), (x, H - 0.05)], color="light", width=0.8)
    head(c, x1 / 2, H - 0.14, "Where from")
    flask(c, 0.52, 1.36, 0.27, neck=SWAN)
    flask(c, 0.52, 0.40, 0.27, neck=CUT, jag=True, broth="cloudy")
    say(c, 1.24, 1.22, "clear")
    say(c, 1.24, 0.36, "cloudy")
    m = (x1 + x2) / 2
    head(c, m, H - 0.14, "One kind")
    dish(c, m, 1.66, 0.42)
    pts = [(-0.22, 0.18), (0.05, 0.26), (0.24, 0.10), (-0.27, -0.06), (-0.02, 0.03), (0.22, -0.16), (-0.12, -0.24), (0.06, -0.20)]
    for k, p in enumerate(pts):
        colonies(c, m, 1.66, [p], 0.045, fill=("accent", "white", "ink")[(k * 2 + k // 3) % 3 if k != 7 else 0])
    dish(c, m, 0.52, 0.42)
    colonies(c, m, 0.52, [(-0.20, 0.20), (0.03, 0.25), (0.24, 0.09), (-0.27, -0.03), (-0.03, 0.02), (0.20, -0.17), (-0.13, -0.23)], 0.045)
    c.arrow((m + 0.06, 1.40), (m + 0.06, 0.98), color="ink", width=1.4)
    m = (x2 + W) / 2
    head(c, m, H - 0.14, "Which one")
    for k, words in enumerate(("found", "pure", "causes", "found again")):
        y = 1.83 - 0.45 * k
        ring = sh.blob(0.17, 0.27, rough=0, n=80, power=2.6)
        c.shapes([ring + (x2 + 0.36, y), sh.offset(ring, -0.055) + (x2 + 0.36, y)], fill="accent" if k == 2 else "white", color="ink", width=0.9)
        say(c, x2 + 0.36, y, str(k + 1))
        say(c, x2 + 0.66, y, words, pos="right")
