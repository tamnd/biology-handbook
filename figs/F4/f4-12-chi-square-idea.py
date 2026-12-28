"""F4, Chapter 12, fig:chi-square-idea. The chi-square sum for the drug trial, cell by cell. Four terms, 1.5, 4.5,
1.5 and 4.5, add to 12, which sits far out in the tail of the chi-square curve for one degree of freedom. The curve
is the true density, cut at the left where it climbs without limit.
"""

from _f4_12 import CODE, chi2_pdf, chi2_tail, w  # noqa: F401
from _f4_page import area, page, plot
from bhb.figlib import figure, tint

SIZE = (w(0.9), 3.2)
ALT = ("A diagram of the chi-square sum for the drug trial. Four small blocks sit in a row, one per table cell. Each"
       " block shows the observed count, the expected count and the gap between them, and the term it contributes"
       " stands below it. The blocks read: forty-five against thirty-seven point five gives one point five, five"
       " against twelve point five gives four point five, thirty against thirty-seven point five gives one point"
       " five, twenty against twelve point five gives four point five. A plus sign sits between the terms and an"
       " equals sign at the end, where the four terms add to twelve. Below, the chi-square curve for one degree of"
       " freedom falls steeply from the left and lies on the axis long before twelve. A mark stands at twelve, far"
       " out in the tail, and the area beyond it, too thin to see, is labelled p below zero point zero zero one.")

CELLS = [(45, 37.5), (5, 12.5), (30, 37.5), (20, 12.5)]
XS = [1.5, 2.3, 3.1, 3.9]
TOP = 0.6                  # the density where the drawing of the curve starts


@figure("f4-12-chi-square-idea", size=SIZE, alt=ALT)
def chi_square_idea(c):
    page(c, *SIZE)
    terms = [(o - e) ** 2 / e for o, e in CELLS]
    assert abs(sum(terms) - 12) < 1e-9 and chi2_tail(12) < 0.001

    for y, name, color in ((2.92, "observed", "ink"), (2.74, "expected", "muted"), (2.56, "gap", "accent"),
                           (2.24, r"$\text{gap}^2 / \text{expected}$", "ink")):
        c.text((0, y), name, pos="right", color=color, gap=0)
    for k, ((o, e), term) in enumerate(zip(CELLS, terms, strict=True)):
        x = XS[k]
        c.rounded_rect(x - 0.27, 2.44, x + 0.27, 3.04, 0.03, width=0.9, fill=tint("ink", 0.95))
        c.text((x, 2.92), f"{o}")
        c.text((x, 2.74), f"{e:g}", color="muted")
        c.text((x, 2.56), f"${o - e:+g}$", color="accent")
        c.text((x, 2.24), f"{term:g}")
        if k < 3:
            c.text((x + 0.4, 2.24), "+")
    c.text((4.4, 2.24), "= 12")

    f = plot(c, (0, 14), (0, TOP), (0.25, 0.42, 4.4, 1.7), xlabel=r"$\chi^2$", ylabel="how often",
             xticks=(0, 2, 4, 6, 8, 10, 12, 14))
    lo, hi = 0.01, 1.0     # the place where the falling curve passes the height TOP
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if chi2_pdf(mid) > TOP else (lo, mid)
    c.region(area(f, chi2_pdf, 12, 14), k=0.4)
    c.curve(f.fn(chi2_pdf, hi, 14, 400), color="ink")
    x, y = f(12, 0)
    c.segment((x, y), (x, y + 0.42), color="accent", width=1.2)
    c.arrow((x, y + 0.36), (x + 0.5, y + 0.36), color="accent")
    c.text((x + 0.2, y + 0.55), "p below 0.001", color="accent")
