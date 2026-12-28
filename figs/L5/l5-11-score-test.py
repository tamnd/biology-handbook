"""L5, Chapter 11, fig:l5-11-score-test (05-a-score-for-the-pond.md). Two tests of the OPAL pond score, from Rose et al. 2016: the
share of samples with the highest scores after sweeps of 10, 20 and 30 seconds, and the share of cases in which two experienced
surveyors gave the same class (one sample, N = 210; one place, N = 70; a whole pond, N = 7)."""

from _l5_11 import CODE, PALE, say, w  # noqa: F401
from bhb.figlib import figure

A = [("10", 24.2), ("20", 31.2), ("30", 44.6)]
B = [("sample", 74), ("place", 81), ("pond", 100)]
BASE, HIGH = 0.42, 1.52


def bars(p, rows, unit, last):
    p.view(0, 2.6, 0, 2.3)
    p.path([(0.10, BASE), (2.50, BASE)], color="ink", width=1.0)
    for i, (name, v) in enumerate(rows):
        x = 0.52 + 0.78 * i
        p.polygon([(x - 0.24, BASE), (x + 0.24, BASE), (x + 0.24, BASE + HIGH * v / 100), (x - 0.24, BASE + HIGH * v / 100)],
                  fill="accent" if i == 2 else PALE, color="ink", width=0.8)
        say(p, x, BASE + HIGH * v / 100 + 0.12, str(v))
        say(p, x, BASE - 0.13, name)
    say(p, 1.30, BASE - 0.33, unit, color="mutedtext")
    p.caption = last


@figure("l5-11-score-test", size=(w(1), 2.55), panels=2,
        alt="Two bar charts. Chart a, longer sweep, share of samples with the highest scores: 24.2 percent for 10 seconds, 31.2 for 20 seconds and 44.6 for 30 seconds. Chart b,"
            " two people, share of cases with the same class: 74 percent for one sample, 81 for one place and 100 for the whole pond. The last bar in each chart is red.")
def score_test(a, b):
    bars(a, A, "seconds of sweeping", "high scores, in 100")
    bars(b, B, "what was compared", "same class, in 100")
