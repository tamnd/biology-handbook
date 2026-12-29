"""F9, Chapter 6, fig:f9-06-redi-jars. Three jars of Redi, after his words of 1668. Not to scale."""

from _f9_06 import CODE, fly, jar, meat, w, words, worm  # noqa: F401
from bhb.figlib import figure


@figure("f9-06-redi-jars", size=(w(1), 2.6), aspect="equal",
        alt="Three jars, each with a piece of meat. Jar a is open: flies inside and outside, worms on the meat. Jar b is"
            " closed with paper: a fly outside, no worms. Jar c has a fine net: air passes, flies stay outside, worms lie on"
            " the net and not in the meat. Below each stands what gets in: air and flies, neither, air only.")
def redi_jars(c):
    c.view(0, 15.87, 0, 7.8)
    top = 1.9 + 3.1
    for k, (name, state, gets) in enumerate((("open", "worms", "air and flies"), ("paper", "no worms", "neither"),
                                             ("fine net", "no worms in the meat", "only air"))):
        x = 2.9 + 5.0 * k
        jar(c, x, 1.9, 2.6, 3.1)
        meat(c, x, 2.4, 1.15)
        words(c, x, 7.3, [name], color="ink")
        words(c, x, 1.35, [state], color="accent" if k == 0 else "ink")
        words(c, x, 0.65, [gets])
    x = 2.9
    for dx, dy in ((-0.55, 2.75), (0.1, 2.85), (0.65, 2.68), (-0.15, 2.45)):
        worm(c, x + dx, dy)
    fly(c, x - 0.2, 4.0, 1.0)
    fly(c, x - 0.15, 5.6, 1.0, -1)
    fly(c, x - 1.0, 6.2, 1.0)
    c.path([(x + 0.72, 6.1), (x + 0.72, 4.3)], color="muted", width=1.1, arrow="->")
    x = 7.9
    c.polygon([(x - 1.2, top - 0.3), (x + 1.2, top - 0.3), (x + 1.07, top + 0.12), (x - 1.07, top + 0.12)], fill="light", width=1.0)
    fly(c, x + 0.2, top + 0.32, 1.0)
    fly(c, x - 1.0, 6.2, 1.0)
    x = 12.9
    for i in range(12):
        c.segment((x - 1.1 + 0.2 * i, top - 0.12), (x - 1.1 + 0.2 * i, top + 0.12), color="ink", width=0.5)
    for yy in (top - 0.12, top, top + 0.12):
        c.segment((x - 1.12, yy), (x + 1.12, yy), color="ink", width=0.5)
    worm(c, x - 0.1, top + 0.26)
    worm(c, x + 0.38, top + 0.25)
    fly(c, x - 0.7, top + 0.32, 1.0)
    fly(c, x - 1.0, 6.2, 1.0)
    c.path([(x + 0.72, 6.1), (x + 0.72, 4.3)], color="muted", width=1.1, arrow="->")
    c.text((x + 0.8, 6.45), "air", pos="center", size="footnotesize", color="mutedtext")
    c.text((2.9 + 0.8, 6.45), "air", pos="center", size="footnotesize", color="mutedtext")
    words(c, 0.55, 7.3, ["(a)"], color="ink")
    words(c, 5.55, 7.3, ["(b)"], color="ink")
    words(c, 10.55, 7.3, ["(c)"], color="ink")
