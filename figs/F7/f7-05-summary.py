"""F7, Chapter 5, fig:f7-05-summary. The chapter on one page: turn, sort, float, judge."""

from _f7_05 import CODE, GLASS, MUD, WATER, Tube, card, head, inch, lines, say, spun  # noqa: F401
from bhb.figlib import figure, tint

W, H = 2.56, 1.66


def turn(c, x, y):
    c.arc((x - 0.55, y + 0.04), 0.52, 35, 325, color="muted", width=0.9, arrow="->")
    c.point((x - 0.55, y + 0.04), r=2.4)
    c.rounded_rect(x - 0.38, y - 0.05, x - 0.03, y + 0.13, 0.07, fill=WATER, color=GLASS, width=1.1)
    c.rounded_rect(x - 0.13, y - 0.05, x - 0.03, y + 0.13, 0.05, fill=MUD, color=None)
    lines(c, (x + 0.62, y + 0.04), "radius and|turns squared")


def sort(c, x, y):
    for k, (p, liquid, words) in enumerate(((0.36, "#E6CFAE", "weak"), (0.26, "#F0E1C8", "strong"), (0.15, "#FBF7EC", "stronger"))):
        spun(c, x - 0.8 + 0.8 * k, y - 0.38, 0.28, 0.84, p, liquid=liquid, cone=0.4)
        say(c, x - 0.8 + 0.8 * k, y - 0.56, words)
    for k in range(2):
        c.arrow((x - 0.58 + 0.8 * k, y + 0.1), (x - 0.24 + 0.8 * k, y + 0.1), color="muted", width=1.2)


def floating(c, x, y):
    for dx, ks, bands, words in ((-0.62, (0.94, 0.86), ((0.34, "series2"), (0.5, "series1"), (0.74, "series1")), "stop in time"), (0.62, (0.95, 0.6), ((0.27, "series2"), (0.5, "series1")), "time to rest")):
        t = Tube(x + dx, y - 0.38, 0.28, 0.86, round_=True)
        for k in range(10):
            t.fill(c, 0.78 - 0.078 * (k + 1), 0.782 - 0.078 * k, tint("series2", ks[0] + (ks[1] - ks[0]) * k / 9))
        for v, color in bands:
            t.fill(c, v * 0.84, v * 0.84 + 0.045, color)
        t.draw(c)
        say(c, x + dx, y - 0.56, words)


def judge(c, x, y):
    left, base = x - 0.95, y - 0.4
    c.segment((left - 0.05, base), (left + 1.95, base), width=1.0)
    for w, h in ((0.25, 0.05), (0.44, 0.1), (0.09, 0.86), (0.4, 0.11), (0.72, 0.03)):
        c.polygon([(left, base), (left + w, base), (left + w, base + h), (left, base + h)], fill=tint("signal", 0.55), color="signal", width=0.9)
        left += w
    lines(c, (x + 0.42, y + 0.18), "height: enrichment|area: yield")
    say(c, x, y - 0.56, "and the other markers?")


@figure(
    "f7-05-summary",
    size=(5.33, 3.5),
    alt=(
        "Four panels. Turn: a tube on a circle round an axis. Sort: three tubes whose pellets get smaller. Float: a tube of "
        "the race and a tube of the place of rest, both with bands. Judge: a tall narrow bar beside low ones."
    ))
def summary(c):
    inch(c)
    for k, (title, draw) in enumerate((("Turn", turn), ("Sort", sort), ("Float", floating), ("Judge", judge))):
        x = W / 2 + (W + 0.12) * (k % 2)
        y = -(H + 0.12) * (k // 2)
        card(c, x - W / 2, y - H / 2, x + W / 2, y + H / 2)
        head(c, x - W / 2 + 0.12, y + H / 2 - 0.15, title, pos="right", gap=0)
        draw(c, x, y)
