"""F3, Chapter 11, fig:penicillin-pbp. The serine opens the strained beta-lactam ring."""

from _f3_11 import CODE, lone_pair, push, w  # noqa: F401
from bhb.figlib import figure

ALT = ("A reaction drawn left to right. On the left, penicillin drawn with its four-membered beta-lactam ring"
       " highlighted, a strained square with a carbonyl carbon and a nitrogen; curved stress marks show the ring"
       " is strained. An enzyme serine reaches in with an O H group whose oxygen lone pair has a curved arrow to"
       " the carbonyl carbon of the ring. After a reaction arrow, on the right: the ring has opened, the nitrogen"
       " now carrying a hydrogen, and the acyl carbon is joined to the serine oxygen as an ester; the active site"
       " is marked blocked. A note reads the serine opens the strained amide ring and ends up acylated, so the"
       " wall-building enzyme is stopped.")


@figure("f3-11-penicillin-pbp", size=(w(1), 3.0), aspect="auto", alt=ALT)
def penicillin_pbp(c):
    # the beta-lactam ring on the left (a square)
    x0, x1 = 1.0, 1.7
    y0, y1 = 1.9, 2.6
    c.polygon([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], color="accent", width=1.1)
    # the carbonyl carbon at top-right, with its O above
    c.segment((x1, y1), (x1 + 0.22, y1 + 0.3), color="ink", width=0.9)
    c.label((x1 + 0.3, y1 + 0.42), r"\mathrm{O}", pos="center", size="scriptsize", color="ink")
    c.segment((x1 - 0.03, y1), (x1 + 0.19, y1 + 0.3), color="ink", width=0.9)
    c.label((x0 - 0.18, y0 - 0.02), r"\mathrm{N}", pos="center", size="scriptsize", color="ink")
    c.text((1.35, y1 + 0.55), "beta-lactam ring", pos="center", size="scriptsize", color="accent")
    # stress marks on the strained ring
    c.arc((1.35, 2.25), 0.1, 200, 340, color="muted", width=0.7)
    c.arc((1.35, 2.25), 0.16, 200, 340, color="muted", width=0.7)
    c.text((1.35, 2.05), "strained", pos="center", size="scriptsize", color="mutedtext")
    # serine attacking the carbonyl carbon
    c.label((x1 + 0.1, y1 - 1.05), r"\mathrm{Ser{-}OH}", pos="center", size="scriptsize", color="accent")
    lone_pair(c, (x1 + 0.45, y1 - 0.88), 90, dist=0.1, color="accent")
    push(c, (x1 + 0.45, y1 - 0.74), (x1 + 0.4, y1 - 0.1), (x1 + 0.05, y1 + 0.02), color="accent")

    # reaction arrow
    c.arrow((3.0, 2.25), (3.9, 2.25), color="ink", width=0.9)

    # product on the right: the opened ring on the serine
    x = 4.8
    c.label((x + 0.35, 2.5), r"\mathrm{Ser{-}O{-}CO}", pos="center", size="scriptsize", color="accent")
    c.segment((x + 0.35, 2.33), (x + 0.7, 1.95), color="muted", width=0.8, dash="dashed")
    c.label((x + 0.9, 1.82), r"\mathrm{NH}", pos="center", size="scriptsize", color="ink")
    c.text((x + 0.35, 1.5), "ring opened, serine acylated", pos="center", size="scriptsize", color="accent")
    c.text((x + 0.35, 1.18), "active site blocked", pos="center", size="scriptsize", color="mutedtext")

    c.text((3.9, 0.5), "the serine opens the strained amide ring and ends up acylated, so the wall-building enzyme"
           " is stopped", pos="center", size="footnotesize", color="ink")
