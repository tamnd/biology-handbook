"""E4, Chapter 7, fig:e4-07-hallucigenia (05-animals-put-together-wrongly.md). Three pictures of one animal, in outline
after the history on the page of the Royal Ontario Museum and the abstract of Smith and Caron 2015."""

from _e4_07 import CODE, hallucigenia, head, lead, paint, say, scale_bar, w  # noqa: F401
from bhb.figlib import figure, tint

W, H = w(1), 2.36
S = 1.44


@figure("e4-07-hallucigenia", size=(W, H), aspect="equal",
        alt="Three drawings of one small animal. In 1977 it stands on seven pairs of stiff spines with soft tubes on its back and a blob as a head. In 1991 it walks on soft legs with the spines up. In 2015 the ends are changed: a long neck with a small head and eyes is at the other end, and the blob is gone.")
def three_pictures(c):
    c.view(0, W, 0, H)
    ground = 0.86
    for k, (year, x) in enumerate(((1977, 0.27), (1991, 1.99), (2015, 3.70))):
        head(c, x + 0.62, H - 0.13, str(year))
        c.segment((x - 0.20, ground), (x + 1.46, ground), color="muted", width=1.0)
        paint(c, hallucigenia(year), x, ground + 0.02, S * (0.94 if year != 2015 else 1.0), width=0.7)
        say(c, x + 0.62, 0.62, ("on its spines", "on its legs", "head at the right")[k])
    say(c, 0.20, 1.90, "head?")
    lead(c, (0.20, 1.80), (0.20, 1.42))
    say(c, 1.92, 1.90, "head?")
    lead(c, (1.92, 1.80), (1.92, 1.42))
    say(c, 4.98, 1.90, "eyes")
    lead(c, (5.02, 1.80), (5.14, 1.52))
    scale_bar(c, 1.99, 0.14, S, "3 cm at most")
