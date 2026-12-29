"""L1, Chapter 15, fig:l1-15-ten-percent. Eight efficiencies from three waters beside the mean of 140 estimates of Pauly and
Christensen (1995), 10.1 percent with a standard deviation of 5.8. Data: data/L1/energy-budgets."""

from _l1_15 import BUDGETS, CODE, frame, rows, w  # noqa: F401
from bhb.figlib import figure, tint

MEAN, SD = 10.1, 5.8
PLACES = ("Cedar Bog Lake", "Lake Mendota", "Silver Springs")
DOTS = [(r["place"], int(r["step"]), float(r["percent"])) for r in rows(BUDGETS, "efficiency.csv")]
assert len(DOTS) == 8 and {d[0] for d in DOTS} == set(PLACES)


@figure("l1-15-ten-percent", size=(w(0.9), 2.55), aspect="auto",
        alt="A graph with three rows and an axis from 0 to 25 percent. In the row Cedar Bog Lake dots stand at 13.3 "
            "and 22.3. In the row Lake Mendota dots stand at 8.7, 5.5 and 13.0. In the row Silver Springs dots stand "
            "at 16.7, 4.5 and 9.0. Each dot carries the number of its step. A pale upright band runs from 4.3 to 15.9 "
            "with a line at 10.1 in the middle.")
def ten_percent(c):
    c.polygon([(MEAN - SD, 0), (MEAN + SD, 0), (MEAN + SD, 3.6), (MEAN - SD, 3.6)], fill=tint("ink", 0.88), color=None)
    c.segment((MEAN, 0), (MEAN, 3.6), color="muted", width=1.2)
    frame(c, (0, 25), (0, 3.6), "efficiency of a step (percent)", xticks=range(0, 26, 5), over=(0.03, 0.02))
    for k, place in enumerate(PLACES):
        y = 3.0 - k
        c.text((0, y), "\\strut " + place, pos="left", gap=5, size="footnotesize")
        for name, step, v in DOTS:
            if name == place:
                c.point((v, y), color="accent", r=6.2)
                c.text((v, y), "\\textcolor{white}{" + str(step) + "}", pos="center", gap=0, size="footnotesize")
