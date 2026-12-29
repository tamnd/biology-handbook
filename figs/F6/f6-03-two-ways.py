"""F6, Chapter 3, fig:f6-03-two-ways (01-one-seed-one-question.md). A bean of 420 mg and the limit of 350 mg."""

from _f6_03 import bean, bent, bowl, box, code, pot, question, say, w
from bhb.figlib import figure

W, H = w(1), 2.60


@figure("f6-03-two-ways", size=(W, H), aspect="equal",
        alt="From left to right. A bean with the box massMilligrams above it, which holds 420. An arrow leads to a question in a six-sided frame, more than 350? Two ways part from it. The upper way, marked true, leads to a pot with a bean "
            "in the soil and the words sow it. The lower way, marked false, leads to a kitchen bowl with beans and the words keep it. Both ways meet again at a dot on the right, marked go on.")
def two_ways(c):
    c.view(0, W, 0, H)
    mid = 1.30
    box(c, 0.62, 1.86, 0.62, 0.30, "420", "massMilligrams")
    bean(c, 0.62, mid - 0.02, 0.56, 12, k=1.1)
    c.arrow((1.00, mid), (1.26, mid), width=1.3)
    question(c, 1.92, mid, 1.26, 0.44, "more than 350?")
    bent(c, (2.10, mid + 0.27), (2.42, 1.80), (2.98, 1.96), width=1.6, color="accent")
    code(c, 2.34, 2.06, "true", color="accent")
    bent(c, (2.10, mid - 0.27), (2.42, 0.80), (2.98, 0.64))
    code(c, 2.34, 0.54, "false")
    soil = pot(c, 3.36, 1.66, 0.58, 0.54)
    bean(c, 3.36, soil - 0.18, 0.27, 20, k=0.8)
    say(c, 3.36, 2.38, "sow it")
    for dx, dy, a in ((-0.20, 0.03, 20), (0.04, 0.05, -15), (0.23, 0.03, 40), (-0.07, 0.13, -30), (0.14, 0.14, 10)):
        bean(c, 3.36 + dx, 0.66 + dy, 0.20, a, k=0.7)
    bowl(c, 3.36, 0.66, 0.74, 0.24)
    say(c, 3.36, 0.20, "keep it")
    bent(c, (3.76, 1.96), (4.30, 1.76), (4.60, mid + 0.09))
    bent(c, (3.84, 0.62), (4.30, 0.82), (4.60, mid - 0.09))
    c.circle((4.64, mid), 0.055, fill="ink", color="ink")
    c.arrow((4.72, mid), (5.16, mid), width=1.3)
    say(c, 4.94, 1.50, "go on")
