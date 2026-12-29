"""F9, Chapter 1, fig:f9-01-summary. The chapter in four pictures: two shares, two factors, a life and a print, the use."""

import math

from _f9_01 import CODE, GREY, frame, rect, w, words  # noqa: F401
from bhb.figlib import figure, tint

assert abs(1.032 ** 15 - 1.60) < 0.005 and abs(8200 / 2264 / 1.032 ** 15 - 2.26) < 0.005


@figure("f9-01-summary", size=(w(1), 3.5), panels=4, cols=2, aspect="auto",
        alt="Four panels. a, two bars, 0.60 with the sign and 0.33 without it. b, one bar from 1 to 3.62 split into a factor"
            " 1.60 for more whales and a factor 2.26 for better counting. c, a dashed bar for a life and a dot for a print,"
            " 332 years apart. d, a table of quick or late against common or rare, with only quick and common marked as seen.")
def summary(a, b, c, d):
    frame(a, 0, 7.8, 0, 0.8, y="share of evenings with rain next day", xticks=[], yticks=[0, 0.4, 0.8],
          yticklabels=["0", "0.4", "0.8"], grid=False, lift=0.14)
    for x, v, t, name, f in ((2.2, 15 / 25, "0.60", "dragonflies", "accent"), (5.6, 25 / 75, "0.33", "none", GREY)):
        rect(a, x - 0.8, 0, x + 0.8, v, fill=f)
        a.text((x, v + 0.08), t, pos="center", size="footnotesize")
        a.text((x, -0.12), "\\strut " + name, pos="center", size="footnotesize")
    a.caption = "a sign"

    b.view(0, 7.8, 0, 4.6)
    k = 7.0 / math.log(3.62)
    x0, x1, x2 = 0.4, 0.4 + k * math.log(1.60), 7.4
    rect(b, x0, 2.0, x1, 3.0, fill=GREY)
    rect(b, x1, 2.0, x2, 3.0, fill="accent")
    b.text(((x0 + x1) / 2, 2.5), "× 1.60", pos="center", size="footnotesize")
    b.text(((x1 + x2) / 2, 2.5), "× 2.26", pos="center", size="footnotesize", color="white")
    words(b, (x0 + x1) / 2, 1.2, ["more", "whales"], 0.62)
    words(b, (x1 + x2) / 2, 1.2, ["better", "counting"], 0.62)
    b.arrow((x0, 3.45), (x2, 3.45), color="ink", width=1.0, both=True)
    b.text(((x0 + x2) / 2, 3.95), "× 3.62", pos="center", size="footnotesize")
    b.caption = "a number"

    c.view(0, 7.8, 0, 4.6)

    def at(t):
        return 0.3 + (t - 1300) * 0.0155
    c.segment((at(1300), 1.6), (at(1780), 1.6), color="ink", width=1.0)
    c.polygon([(at(1330), 1.75), (at(1385), 1.75), (at(1385), 2.35), (at(1330), 2.35)], fill="white", width=1.0, dash="dashed")
    c.point((at(1717), 1.6), color="accent", r=3.0)
    c.arrow((at(1385), 2.9), (at(1717), 2.9), color="accent", width=1.1, both=True)
    c.text(((at(1385) + at(1717)) / 2, 3.45), "\\strut 332 years", pos="center", size="footnotesize", color="accent")
    c.text((at(1357), 0.95), "\\strut a life", pos="center", size="footnotesize")
    c.text((at(1717), 0.95), "\\strut a print", pos="center", size="footnotesize")
    c.caption = "a book"

    d.view(0, 7.8, 0, 4.6)
    for i, (t, x) in enumerate((("common", 3.6), ("rare", 6.2))):
        d.text((x, 4.1), "\\strut " + t, pos="center", size="footnotesize")
        for j, y in enumerate((2.75, 1.15)):
            good = i == 0 and j == 0
            rect(d, x - 1.2, y - 0.65, x + 1.2, y + 0.65, fill=tint("accent", 0.75) if good else "white", color="ink")
            d.text((x, y), "\\strut " + ("seen" if good else "hidden"), pos="center", size="footnotesize",
                   color="ink" if good else "mutedtext")
    for t, y in (("quick", 2.75), ("late", 1.15)):
        d.text((1.2, y), "\\strut " + t, pos="center", size="footnotesize")
    d.caption = "a long use"
