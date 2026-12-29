"""F9, Chapter 11, fig:f9-11-session (Section 6). The ten sittings of 1948 with a dot for each speaker of the debate."""

from _f9_11 import rect, w, words
from bhb.figlib import figure, tint

TALKS = [0, 8, 7, 6, 6, 6, 5, 8, 10, 0]
FOR = {3: 1, 6: 1, 8: 4, 9: 2}
assert sum(TALKS) == 56 and sum(FOR.values()) == 8


@figure("f9-11-session", size=(w(1), 3.05), aspect="equal",
        alt="Ten rows, one for each sitting, with a dot for each speaker of the debate: 0, 8, 7, 6, 6, 6, 5, 8, 10, 0. "
            "Eight rust dots stand for speakers who defended genetics or free discussion: one in sitting 3, one in 6, four "
            "in 8, two in 9. The first and the last row carry a square for Lysenko.")
def session(c):
    c.view(0, 15.87, 0, 9.15)
    for k, n in enumerate(TALKS):
        s, y = k + 1, 8.55 - 0.82 * k
        words(c, 2.35, y, [str(s)], pos="left", color="ink")
        c.path([(2.55, y - 0.41), (10.3, y - 0.41)], color="light", width=0.5)
        if n == 0:
            rect(c, 2.95, y - 0.24, 3.43, y + 0.24, fill="ink", width=0.6)
            words(c, 3.75, y, ["Lysenko's address" if k == 0 else "Lysenko's closing words"], pos="right", color="ink")
        for j in range(n):
            red = j >= n - FOR.get(s, 0)
            c.circle((3.2 + 0.72 * j, y), 0.24, fill="accent" if red else tint("muted", 0.55), color="accent" if red else "ink", width=0.7)
    words(c, 1.0, 8.55, ["sitting"])
    words(c, 10.75, 8.55, ["evening of 31 July 1948"], pos="right")
    words(c, 10.75, 8.55 - 0.82 * 9, ["7 August 1948"], pos="right")
    for y, f, e, t in ((5.6, tint("muted", 0.55), "ink", ["48 other speakers"]), (3.9, "accent", "accent", ["8 speakers for genetics", "or free discussion"])):
        c.circle((11.0, y), 0.24, fill=f, color=e, width=0.7)
        words(c, 11.35, y, t, pos="right", color="ink")
