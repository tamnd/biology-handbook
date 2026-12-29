"""F11, Chapter 1, fig:trial-result. Babies with HIV of 100 in two trials, with the ranges of the papers
[@connor1994; @shaffer1999]."""

from _f11_01 import CODE, box, mid, w, words  # noqa: F401
from bhb.figlib import figure, tint

BASE, UNIT = 0.8, 2.0 / 35                 # the height of zero, and inches for one baby of 100
PANELS = [
    (0.45, ("(a)~the long treatment,", "United States and France, 1994"), ((25.5, 18.4, 32.5), (8.3, 3.9, 12.8))),
    (3.15, ("(b)~the short treatment,", "Bangkok, 1999"), ((18.9, 13.2, 24.2), (9.4, 5.2, 13.5))),
]
WIDE = 2.0


@figure("f11-01-trial-result", size=(w(1), 3.2), aspect="equal",
        alt="Two panels with bars of babies with HIV of 100, on the same scale from 0 to 35. Panel a, the "
            "long treatment, United States and France, 1994: placebo 25.5 with a range from 18.4 to 32.5, "
            "medicine 8.3 with a range from 3.9 to 12.8. Panel b, the short treatment, Bangkok, 1999: "
            "placebo 18.9 with a range from 13.2 to 24.2, medicine 9.4 with a range from 5.2 to 13.5.")
def trial_result(c):
    words(c, 0.05, 3.05, "babies with HIV of 100")
    for x0, caption, groups in PANELS:
        for v in (10, 20, 30):
            c.segment((x0, BASE + v * UNIT), (x0 + WIDE, BASE + v * UNIT), color=tint("muted", 0.6), width=0.5)
        for v in (0, 10, 20, 30):
            c.text((x0 - 0.05, BASE + v * UNIT), str(v), pos="left", size="footnotesize")
        for k, (value, low, high) in enumerate(groups):
            x = x0 + 0.5 + 0.98 * k
            box(c, x - 0.24, BASE, x + 0.24, BASE + value * UNIT, fill=tint("muted" if k == 0 else "series1", 0.5))
            c.segment((x, BASE + low * UNIT), (x, BASE + high * UNIT), color="ink", width=1.2)
            for v in (low, high):
                c.segment((x - 0.06, BASE + v * UNIT), (x + 0.06, BASE + v * UNIT), color="ink", width=1.2)
            words(c, x + 0.25, BASE + value * UNIT - 0.09, f"{value}")
            mid(c, x, BASE - 0.14, ("placebo", "medicine")[k])
        c.segment((x0, BASE), (x0 + WIDE, BASE), color="ink", width=1.0)
        c.segment((x0, BASE), (x0, BASE + 35 * UNIT), color="ink", width=1.0)
        for i, line in enumerate(caption):
            mid(c, x0 + WIDE / 2, 0.33 - 0.18 * i, line)
