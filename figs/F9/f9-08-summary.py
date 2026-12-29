"""F9, Chapter 8, fig:f9-08-summary. What was found, by whom, and what leaned on what."""

from _f9_08 import CODE, box, w, words  # noqa: F401
from bhb.figlib import figure

XS = (2.65, 7.95, 13.25)
WD, HT = 4.7, 1.95


@figure("f9-08-summary", size=(w(1), 3.2), aspect="equal",
        alt="Three columns of results from 1869 to 1961, with the headings substance, shape and use, and with the names of the"
            " people. Red arrows lead to the paired bases of 1953 from the base ratios of 1949 and from the turn of 3.4 nm of"
            " 1952.")
def summary(c):
    c.view(0, 15.87, 0, 9.6)
    for x, name in zip(XS, ("Substance", "Shape", "Use")):
        words(c, x, 9.2, [name], color="ink")
    cells = [(0, 7.65, ["1869: nuclein", "Miescher"]),
             (0, 4.75, ["1944: it acts as DNA", "Avery, MacLeod,", "McCarty"]),
             (0, 1.35, ["1949: unequal bases", "Chargaff and", "co-workers"]),
             (1, 7.65, ["1938: stacked bases", "Bell, Astbury"]),
             (1, 4.75, ["1952: turn of 3.4 nm", "Franklin, Gosling"]),
             (1, 1.35, ["1953: paired bases", "Watson, Crick"]),
             (2, 1.35, ["1961: U for", "phenylalanine", "Nirenberg, Matthaei"])]
    for col, y, lines in cells:
        box(c, XS[col], y, WD, HT, lines, step=0.52, color="ink" if (col, y) == (1, 1.35) else "muted",
            width=1.4 if (col, y) == (1, 1.35) else 1.0)
    for col in (0, 1):
        c.arrow((XS[col], 7.65 - HT / 2 - 0.05), (XS[col], 4.75 + HT / 2 + 0.08), color="muted", width=1.3)
    c.arrow((XS[0], 4.75 - HT / 2 - 0.05), (XS[0], 1.35 + HT / 2 + 0.08), color="muted", width=1.3)
    c.arrow((XS[1], 4.75 - HT / 2 - 0.05), (XS[1], 1.35 + HT / 2 + 0.08), color="accent", width=1.8)
    c.arrow((XS[0] + WD / 2 + 0.04, 1.35), (XS[1] - WD / 2 - 0.08, 1.35), color="accent", width=1.8)
    c.path([(XS[1] + WD / 2 + 0.04, 1.35), (XS[2] - WD / 2 - 0.08, 1.35)], color="muted", width=1.3, arrow="->")
