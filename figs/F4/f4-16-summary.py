"""F4, Chapter 16, fig:summary. The chapter in one picture: fix the plan before you look, do not walk the garden, do

not tell the story as a prediction, do not report a bare p value, and do report the effect with its interval and
share the data and method.
"""

from _f4_16 import (CODE, cross, fork_icon, interval_icon, padlock,  # noqa: F401
                    labelled_box, share_icon, target_icon, tick, w)
from bhb.figlib import figure

ALT = ("A single picture of the chapter, read left to right along a timeline split by a vertical line marked you"
       " look at the data. Left of the line sits a sealed plan listing the question, the test and the sample size,"
       " labelled fix this first. Right of the line are three warnings with crosses: a branching tree labelled do"
       " not walk the garden until one path passes, a target drawn around an existing hole labelled do not tell"
       " the story as a prediction, and a lone p value labelled do not report this on its own. Below the timeline,"
       " an effect with a confidence interval against a line of no effect is ticked and labelled report the effect"
       " with its interval, and a folder with an arrow going in and an arrow going out is ticked and labelled"
       " share the data and method. A banner across the top reads say what you planned before you looked.")

SZ = "scriptsize"


@figure("f4-16-summary", size=(w(0.9), 3.6), aspect="auto", alt=ALT)
def summary(c):
    c.text((5.0, 7.0), "say what you planned before you looked", pos="center", size="footnotesize")

    # The timeline and the line where you look at the data.
    c.path([(0.4, 1.95), (9.9, 1.95)], color="muted", width=1.0, arrow="->")
    c.segment((4.0, 1.95), (4.0, 5.95), color="mutedtext", width=1.0, dash="dotted")
    c.text((4.0, 5.98), "you look at the data", pos="above", size=SZ, color="mutedtext")

    # Left of the line: fix the plan first.
    labelled_box(c, 1.9, 4.1, 1.45, 0.78, ["the question", "the test", "the sample size"])
    padlock(c, 1.9, 5.15, 1.5)
    c.text((1.9, 3.1), "fix this first", pos="below", size=SZ, color="accent")

    # Right of the line: three warnings.
    cross(c, 4.6, 5.25, 1.0)
    fork_icon(c, 5.35, 5.25, 0.9)
    c.text((6.15, 5.46), "do not walk the garden", pos="right", size=SZ)
    c.text((6.15, 5.04), "until one path passes", pos="right", size=SZ)
    cross(c, 4.6, 4.0, 1.0)
    target_icon(c, 5.35, 4.0, 0.8)
    c.text((6.15, 4.21), "do not tell the story", pos="right", size=SZ)
    c.text((6.15, 3.79), "as a prediction", pos="right", size=SZ)
    cross(c, 4.6, 2.75, 1.0)
    c.text((5.4, 2.75), "p = 0.03", pos="center", size=SZ)
    c.text((6.15, 2.96), "do not report this", pos="right", size=SZ)
    c.text((6.15, 2.54), "on its own", pos="right", size=SZ)

    # Below the timeline: what an honest report adds.
    tick(c, 0.8, 1.3, 1.0)
    c.segment((1.35, 1.0), (1.35, 1.6), color="mutedtext", width=0.8, dash="dotted")
    interval_icon(c, 1.95, 1.3, 1.0)
    c.text((2.7, 1.3), "report the effect with its interval", pos="right", size=SZ)
    tick(c, 0.8, 0.45, 1.0)
    share_icon(c, 1.85, 0.45, 1.0)
    c.text((2.7, 0.45), "share the data and method", pos="right", size=SZ)
