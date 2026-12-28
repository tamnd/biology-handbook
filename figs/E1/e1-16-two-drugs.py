"""E1, Chapter 16, fig:e1-16-two-drugs (02-two-drugs-at-once.md). Two trials of drugs in combination. Data: refs mrc1950
(33 of 49 and 5 of 48 patients with resistant bacteria) and gulick1997 (0 of 30, 12 of 28, 28 of 31 patients)."""

from _e1_16 import CODE, bars, w  # noqa: F401
from bhb.figlib import figure, tint

PANELS = 2
W, H = 2.55, 2.55
BOX = (0.44, 0.62, 2.5, 2.15)
GREY = tint("ink", 0.7)


def pct(n, m):
    return 100 * n / m, str(round(100 * n / m))


@figure("e1-16-two-drugs", size=(w(1), 2.95), panels=PANELS, cols=2,
        alt="Two bar charts from 0 to 100 percent. Tuberculosis, patients with resistant bacteria: one drug 67, two drugs"
            " 10. HIV, patients with almost no virus in the blood: two older drugs 0, one new drug 43, all three 90.")
def two_drugs(a, b):
    a.view(0, W, 0, H)
    bars(a, BOX, 100, 25, [(["one drug"], *pct(33, 49), GREY), (["two drugs"], *pct(5, 48), "accent")],
         "resistant bacteria (percent)", width=0.5, name_x=0.12)
    a.caption = "tuberculosis"
    b.view(0, W, 0, H)
    bars(b, BOX, 100, 25, [(["two older", "drugs"], *pct(0, 30), GREY), (["one new", "drug"], *pct(12, 28), GREY),
                           (["all", "three"], *pct(28, 31), "accent")],
         "almost no virus left (percent)", width=0.42, name_x=0.12)
    b.caption = "HIV"
