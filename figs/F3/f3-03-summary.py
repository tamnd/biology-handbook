"""F3, Chapter 3, fig:f3-03-summary. The six functional groups, their formulas and their jobs."""

from _f3_03 import CO, COOH, NH, OH, PO, SH
from _f3_kit import CODE, chem, inch  # noqa: F401
from bhb.figlib import figure


@figure("f3-03-summary",
    size=(5.02, 2.2),
    alt="A six-row table. Each row shows a functional group: its coloured name, its formula, and the job it"
    " does in the body. The rows are hydroxyl, carboxyl, amino, thiol, phosphate and carbonyl.")
def summary(c):
    inch(c)
    rows = [
        ("hydroxyl", "-OH", "grips water", OH),
        ("carboxyl", "-COOH", "gives up a proton, an acid", COOH),
        ("amino", "-NH2", "takes a proton, a base", NH),
        ("thiol", "-SH", "joins into a bridge", SH),
        ("phosphate", "-OPO3^2-", "carries energy and charge", PO),
        ("carbonyl", "C=O", "the busy corner of later chapters", CO),
    ]
    for i, (name, formula, job, color) in enumerate(rows):
        y = -0.3 * i
        c.text((0.05, y), name, pos="right", color=color)
        chem(c, (1.5, y), formula, color=color)
        c.text((2.2, y), job, pos="right")
        if i:
            c.segment((0, y + 0.15), (4.6, y + 0.15), color="light", width=0.7)
    for y in (0.15, -1.65):
        c.segment((0, y), (4.6, y), width=1.0)
