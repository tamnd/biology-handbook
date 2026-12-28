"""F4, Chapter 16, fig:opening-plate. The same question and the same data give an honest report or a misleading one.

The difference is when you decided. The upper path fixes a sealed plan before the data; the lower path chooses the
story after, from the many branches the data allow, and dresses the lucky branch as a prediction.
"""

from _f4_16 import CODE, cross, labelled_box, padlock, tick, w  # noqa: F401
from bhb.figlib import figure

ALT = ("Two paths lead from the same question to a published claim. The upper path, headed decided before you looked,"
       " starts with a sealed plan that lists one question, one test and how many to measure, locked with a padlock."
       " An arrow runs to the data, then to one result, then to a report whose arrow points straight back to the plan."
       " The lower path, headed decided after you looked, starts with the same data, then fans into many branches of"
       " analysis choices, one of which is circled and marked significant, then flows to a report that presents that"
       " one branch as if it had been predicted. A banner across the top asks did you decide before you looked, or"
       " after. The upper path is marked honest and the lower path is marked with a cross.")

MUTED = "mutedtext"


@figure("f4-16-opening-plate", size=(w(1.0), 3.6), aspect="auto", alt=ALT)
def opening_plate(c):
    c.text((5.4, 7.2), "did you decide before you looked, or after?", pos="center", size="footnotesize")

    # Upper path: decided before you looked.
    yu = 4.7
    c.text((0.2, 6.5), "decided before you looked", pos="right", size="scriptsize", color="accent")
    labelled_box(c, 1.35, yu, 1.15, 0.72, ["one question", "one test", "how many"])
    padlock(c, 0.42, yu - 1.06, 1.3)
    c.text((0.6, yu - 1.06), "the sealed plan", pos="right", size="scriptsize", color=MUTED)
    c.path([(2.55, yu), (3.2, yu)], color="muted", width=0.9, arrow="->")
    labelled_box(c, 4.0, yu, 0.72, 0.42, ["the data"])
    c.path([(4.77, yu), (5.42, yu)], color="muted", width=0.9, arrow="->")
    labelled_box(c, 6.4, yu, 0.92, 0.42, ["one result"])
    c.path([(7.37, yu), (8.02, yu)], color="muted", width=0.9, arrow="->")
    labelled_box(c, 9.0, yu, 0.92, 0.42, ["the report"])
    c.path([(9.0, yu + 0.47), (9.0, yu + 1.3), (1.35, yu + 1.3), (1.35, yu + 0.77)],
           color="muted", width=0.9, arrow="->")
    c.text((5.2, yu + 1.25), "the report points back to the plan", pos="below", size="scriptsize", color=MUTED)
    tick(c, 10.3, yu, 1.3)
    c.text((10.55, yu - 0.5), "honest", pos="below left", size="scriptsize", color="accent")

    # Lower path: decided after you looked.
    yl = 1.2
    c.text((0.2, 2.75), "decided after you looked", pos="right", size="scriptsize", color="accent")
    labelled_box(c, 1.05, yl, 0.85, 0.5, ["the same", "data"])
    ends = [0.1, 0.65, 1.2, 1.75, 2.3]
    sig = 0.65
    for yy in ends:
        c.segment((1.95, yl), (4.5, yy), color="muted", width=0.8)
        if yy == sig:
            c.circle((4.6, yy), 0.16, color="accent", width=1.0)
            c.point((4.6, yy), r=2.2, color="accent")
        else:
            c.circle((4.6, yy), 0.08, width=0.9)
    c.text((5.0, 2.3), "many branches of analysis", pos="right", size="scriptsize", color=MUTED)
    c.text((4.85, sig), "significant", pos="right", size="scriptsize", color="accent")
    c.path([(6.45, sig), (7.42, yl)], color="muted", width=0.9, arrow="->")
    labelled_box(c, 8.7, yl, 1.22, 0.5, ["the report, told", "as a prediction"])
    cross(c, 10.3, yl, 1.3)
