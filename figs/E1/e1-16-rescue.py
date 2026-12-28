"""E1, Chapter 16, fig:e1-16-rescue (07-new-variants-for-a-small-population.md). Two rescues in numbers. Data: refs
onorato2024 (shares of panthers with three signs of inbreeding) and westemeier1998 (fertile eggs that hatched)."""

from _e1_16 import CODE, bar, lines, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 2
W, H = 2.6, 2.65
GREY = tint("ink", 0.7)


def frame(c, x0, x1, y0=0.75, y1=2.25):
    k = (y1 - y0) / 100
    for v in range(0, 101, 25):
        c.segment((x0, y0 + k * v), (x1, y0 + k * v), color="light", width=0.5)
        c.text((x0, y0 + k * v), str(v), pos="left", size="footnotesize", tick=True)
    c.segment((x0, y0), (x0, y1), color="ink", width=0.7)
    return lambda x, v, fill, wide: (bar(c, x, y0, y0 + k * v, wide, fill), c.text((x, y0 + k * v), str(v), pos="above", halo=True))


@figure("e1-16-rescue", size=(w(1), 3.05), panels=PANELS, cols=2,
        alt="Two bar charts in percent. Panthers before and after the rescue: kinked tail 85 and 22, whorl in the fur 85"
            " and 19, testis not come down 55 and 7. Eggs of prairie chickens that hatched: 76 before and 94 after.")
def rescue(a, b):
    a.view(0, W, 0, H)
    put = frame(a, 0.42, 2.56)
    for k, (words, before, after) in enumerate(((["kinked", "tail"], 85, 22), (["whorl", "in the fur"], 85, 19),
                                                (["testis not", "come down"], 55, 7))):
        x = 0.42 + 0.713 * (k + 0.5)
        put(x - 0.15, before, GREY, 0.27)
        put(x + 0.15, after, "accent", 0.27)
        lines(a, x, 0.6, words)
    a.segment((0.42, 0.75), (2.56, 0.75), color="ink", width=0.7)
    a.text((0.1, 2.5), "\\strut animals (percent)", pos="right")
    a.polygon([(0.5, 0.06), (0.62, 0.06), (0.62, 0.18), (0.5, 0.18)], fill=GREY, color="ink", width=0.7)
    a.text((0.66, 0.12), "\\strut before", pos="right")
    a.polygon([(1.45, 0.06), (1.57, 0.06), (1.57, 0.18), (1.45, 0.18)], fill="accent", color="ink", width=0.7)
    a.text((1.61, 0.12), "\\strut after", pos="right")
    a.caption = "panthers in Florida"
    b.view(0, W, 0, H)
    put = frame(b, 0.42, 2.3)
    put(0.9, 76, GREY, 0.5)
    put(1.83, 94, "accent", 0.5)
    lines(b, 0.9, 0.6, ["before the", "new birds"])
    lines(b, 1.83, 0.6, ["after the", "new birds"])
    b.segment((0.42, 0.75), (2.3, 0.75), color="ink", width=0.7)
    b.text((0.1, 2.5), "\\strut eggs that hatched (percent)", pos="right")
    b.caption = "prairie chickens in Illinois"
