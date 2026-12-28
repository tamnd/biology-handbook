"""E1, Chapter 9, fig:e1-09-fisher-process (05-trait-and-preference-together.md). The four steps in which a trait and the
preference for it become common together. Made-up numbers."""

from _e1_09 import CODE, animal, sheet, w, words  # noqa: F401
from bhb.figlib import figure

PANELS = 4
XS = [1.05, 2.65, 4.25, 5.75]
LONG, SHORT = 0.55, 0.12


def rows(a, males, females, yb=0.95, yt=2.75):
    for x, (long, ring) in zip(XS, males, strict=True):
        animal(a, x, yt, True, LONG if long else SHORT, ring, long)
    for x, ring in zip(XS, females, strict=True):
        animal(a, x, yb, False, SHORT, ring, False)


@figure("e1-09-fisher-process", size=(w(1), 3.45), panels=PANELS, cols=2,
        alt="Four panels with small birds, males dark with a long or a short tail, females pale, some with a ring that marks the"
            " preference. Both vary; choosy females and one other mate with long-tailed males; the young of a ringed female and a"
            " long-tailed male carry a bar for the tail and a ring for the preference; next there are three long-tailed males and"
            " three ringed females.")
def fisher(a, b, c, d):
    for p, cap in ((a, "both vary"), (b, "who mates with whom"), (c, "the young get both"), (d, "a later generation")):
        sheet(p, 6.5, 3.6)
        p.caption = cap
    start = [(True, False), (True, False), (False, False), (False, False)]
    rows(a, start, [True, True, False, False])
    words(a, 3.4, 3.4, "males")
    words(a, 3.4, 0.2, "females, a ring for the preference")
    for i, j in ((0, 0), (1, 1), (2, 1), (3, 3)):
        b.segment((XS[i] + 0.05, 1.42), (XS[j] + 0.05, 2.42), color="ink", width=1.1)
    rows(b, start, [True, True, False, False])
    animal(c, 2.0, 2.95, True, LONG, False, True)
    animal(c, 4.6, 2.95, False, SHORT, True, False)
    words(c, 3.35, 2.95, r"$\times$")
    c.arrow((3.3, 2.5), (2.3, 1.55), width=1.0)
    c.arrow((3.4, 2.5), (4.4, 1.55), width=1.0)
    animal(c, 2.0, 1.05, True, LONG, True, True)
    animal(c, 4.6, 1.05, False, SHORT, True, True)
    words(c, 2.0, 0.35, "son")
    words(c, 4.6, 0.35, "daughter")
    rows(d, [(True, True), (True, True), (True, False), (False, False)], [True, True, True, False])
