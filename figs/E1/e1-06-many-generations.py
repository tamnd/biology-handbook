"""E1, Chapter 6, fig:e1-06-many-generations (02-many-generations.md). (a) A recessive lethal allele in flour beetles:
the shares of dawson1970 as tobler2022 gives them, with the rule q/(1 + t q). (b) A helpful allele, dominant or
recessive, calculated from the change of an allele share."""

from _e1_06 import CODE, frame, path, sheet, w, words  # noqa: F401
from bhb.figlib import figure

# the share of the normal allele in generations 0 to 12
POP1 = [.5, .65, .72, .80, .81, .84, .85, .90, .89, .91, .95, .93, .92]
POP2 = [.5, .70, .77, .81, .82, .87, .87, .88, .91, .93, .93, .94, .93]


@figure("e1-06-many-generations", size=(w(1), 6.6 / 2.54), aspect="equal",
        alt="Two graphs. Graph a: share of the lethal allele against generation 0 to 12. A smooth curve falls from 0.5"
            " to about 0.07 and flattens; two sets of points, filled and hollow, lie near it. Graph b: share of a"
            " helpful allele against generation 0 to 1,200, from a start at 0.01 with a fitness gain of one tenth. The"
            " dominant allele rises within the first hundred generations and then creeps towards 1. The recessive"
            " allele stays near 0 for about nine hundred generations and then rises steeply.")
def many_generations(c):
    sheet(c, 13.4, 6.6)
    f = frame(c, (0, 12), (0, 0.5), (0.95, 1.35, 6.0, 5.3), range(0, 13, 2), (0, 0.1, 0.2, 0.3, 0.4, 0.5),
              "generation", "(a) share of the lethal allele")
    f.curve(lambda t: 0.5 / (1 + 0.5 * t), 0, 12)
    for t in range(1, 13):
        f.point(t, 1 - POP1[t], color="ink", r=2.1)
        f.point(t, 1 - POP2[t], color="ink", hollow=True, r=2.1)
    f.point(0, 0.5, color="ink", r=2.1)
    c.point((3.05, 4.9), color="ink", r=2.1)
    words(c, 3.2, 4.9, "population 1", pos="right")
    c.point((3.05, 4.12), color="ink", hollow=True, r=2.1)
    words(c, 3.2, 4.12, "population 2", pos="right")
    c.segment((2.85, 3.33), (3.2, 3.33), color="accent", width=1.3)
    words(c, 3.25, 3.33, "the rule", pos="right")

    dom = path(0.01, 1200, 1.1, 1.1, 1)
    rec = path(0.01, 1200, 1.1, 1, 1)
    assert next(i for i, p in enumerate(dom) if p > 0.5) == 59 and next(i for i, p in enumerate(rec) if p > 0.5) == 1031
    f = frame(c, (0, 1200), (0, 1), (7.75, 1.35, 12.9, 5.3), (0, 300, 600, 900, 1200), (0, 0.2, 0.4, 0.6, 0.8, 1),
              "generation", "(b) share of the helpful allele")
    f.curve((range(1201), dom), color="accent")
    f.curve((range(1201), rec), color="ink", dash="dashed")
    words(c, 9.1, 4.1, "dominant", pos="right", color="accent")
    words(c, 9.55, 2.52, "recessive", pos="right")
