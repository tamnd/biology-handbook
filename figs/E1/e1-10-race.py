"""E1, Chapter 10, fig:e1-10-race (02-the-price-of-sons.md). The share of a clone of females by prop:e1-10-cost-of-
sex, and the test of the count in tanks (gibson2017). Our own drawing."""

from _e1_10 import CODE, GREY, PALE, frame, w  # noqa: F401
from bhb.figlib import figure

START = 1 / 500_000                           # the ratio of the first clone female to the sexual females
PARENTS = 0.29                                # the share of clone snails in the tanks (gibson2017)
RISE, LOW, HIGH = 1.60, 1.48, 1.73            # the measured rise of the share, with its interval
EXPECTED = 2 * PARENTS / (1 - PARENTS) / (1 + 2 * PARENTS / (1 - PARENTS))   # the share for a cost of 2


def share(t):
    """The share of the clone after t generations."""
    r = START * 2 ** t
    return r / (1 + r)


@figure("e1-10-race", size=(w(1), 2.75), panels=2, cols=2, aspect="auto", share=False,
        alt="Two graphs side by side. Panel a, the count: the share of clone females from 0 to 1 against the "
            "generation from 0 to 30; the curve lies on the bottom until about generation 14, crosses one half "
            "near generation 19 and is near 1 by generation 25. Panel b, the test: three bars for the share of "
            "clone snails; the first bar, parents, 29 percent; the second bar, expected with a cost of 2, 45 "
            "percent; the third bar, counted in the young, 46 percent, in the accent colour, with a line for the "
            "interval from 43 to 50 percent.")
def race(a, b):
    frame(a, (0, 30), (0, 1), "generation", "share of clone females", xticks=(0, 10, 20, 30), yticks=(0, 0.5, 1))
    a.path([(k / 4, share(k / 4)) for k in range(121)], color="accent", width=1.5)
    a.segment((0, 0.5), (18.93, 0.5), color="muted", width=0.8, dash="dashed")
    a.segment((18.93, 0), (18.93, 0.5), color="muted", width=0.8, dash="dashed")
    a.label((18.93, 0.5), "19", pos="right", gap=5, math=False)
    a.caption = "the count"
    frame(b, (0, 3), (0, 60), "", "clone snails in each 100", xticks=(), yticks=(0, 20, 40, 60))
    young = PARENTS * RISE
    for k, (value, fill, name) in enumerate(((PARENTS, GREY, "parents"), (EXPECTED, PALE, "expected"),
                                             (young, "accent", "counted"))):
        x, v = k + 0.5, 100 * value
        b.polygon([(x - 0.3, 0), (x + 0.3, 0), (x + 0.3, v), (x - 0.3, v)], fill=fill, color="ink", width=0.7)
        b.text((x, 0), name, pos="below", gap=5)
        b.text((x, v if k < 2 else 100 * PARENTS * HIGH), str(round(v)), pos="above", gap=3, math=False)
    b.segment((2.5, 100 * PARENTS * LOW), (2.5, 100 * PARENTS * HIGH), color="ink", width=1.4)
    for v in (LOW, HIGH):
        b.segment((2.4, 100 * PARENTS * v), (2.6, 100 * PARENTS * v), color="ink", width=1.4)
    b.caption = "the test"
