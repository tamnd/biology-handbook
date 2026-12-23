"""F3, Chapter 3, fig:summary. The chapter in one picture: the six functional groups, each in its own colour, with its
formula, its name and the one thing it does for the body. Cover the right two columns and name, for each group, what it
does.
"""

from _f3_03 import GROUPS, w  # noqa: F401
from bhb.figlib import figure

ROWS = [
    ("hydroxyl group", r"-\mathrm{OH}", "Hydroxyl", "grips water"),
    ("carboxyl group", r"-\mathrm{COOH}", "Carboxyl", "gives up a proton, an acid"),
    ("amino group", r"-\mathrm{NH_2}", "Amino", "takes a proton, a base"),
    ("thiol group", r"-\mathrm{SH}", "Thiol", "joins into a bridge"),
    ("phosphate group", r"-\mathrm{OPO_3}", "Phosphate", "carries energy and charge"),
    ("carbonyl group", r"\mathrm{C{=}O}", "Carbonyl", "the busy corner"),
]


@figure("f3-03-summary", size=(w(0.9), 3.2), aspect="auto",
        alt="A table of the six functional groups, one to a row, each in its own colour. Hydroxyl, minus O H, blue,"
            " grips water. Carboxyl, minus C O O H, dark red, gives up a proton and is an acid. Amino, minus N H 2,"
            " magenta, takes a proton and is a base. Thiol, minus S H, olive, joins into a bridge. Phosphate, minus O"
            " P O 3, orange, carries energy and charge. Carbonyl, C double bond O, purple, the busy corner of later"
            " chapters. Each row has the formula, the name and the one job it does.")
def summary(c):
    n = len(ROWS)
    for k, (group, formula, name, job) in enumerate(ROWS):
        y = (n - 1 - k) * 1.0
        col = GROUPS[group]
        c.point((0.3, y), color=col, r=3.0)
        c.label((1.1, y), formula, color=col)
        c.text((3.0, y), name, color=col)
        c.text((6.6, y), job, color="mutedtext")
