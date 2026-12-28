"""F4, Chapter 16, fig:chapter-map. The path of the chapter: write the plan first, name the two faults of a flexible

analysis, report the effect with its interval, and share the work so others can check it.
"""

from _f4_16 import (CODE, fork_icon, interval_icon, plan_doc, share_icon,  # noqa: F401
                    target_icon, w)
from bhb.figlib import figure, tint

ALT = ("A path with five stops, left to right, each with a number and a small icon. One, the plan before you"
       " look, a sealed document with a padlock. Two, the garden of forking paths, a branching tree. Three, the"
       " story told as a prediction, a target with an arrow drawn around a hole that was already there. Four, the"
       " effect and its interval, a point with a horizontal bar through it. Five, sharing so others can check, a"
       " folder with one arrow going in and one arrow going out. The first stop sets the habit, the middle two"
       " name the faults, and the last two say what to report and how to let others repeat it.")

STOPS = [
    (1.0, plan_doc, 0.6, "1", ["The plan before", "you look"]),
    (3.0, fork_icon, 0.9, "2", ["The garden of", "forking paths"]),
    (5.0, target_icon, 0.6, "3", ["The story told", "as a prediction"]),
    (7.0, interval_icon, 0.7, "4", ["The effect and", "its interval"]),
    (9.0, share_icon, 0.7, "5", ["Sharing so", "others can check"]),
]


@figure("f4-16-chapter-map", size=(w(0.9), 2.2), aspect="auto", alt=ALT)
def chapter_map(c):
    c.path([(0.4, 0), (9.6, 0)], color="muted", width=1.2, arrow="->")
    for x, icon, s, num, title in STOPS:
        c.point((x, 0), color="ink", r=2.2)
        c.circle((x, 0.98), 0.36, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, 0.98, s)
        c.text((x, 0.42), num, pos="above", size="footnotesize", color="mutedtext")
        for k, line in enumerate(title):
            c.text((x, -0.44 - 0.42 * k), line, pos="below", size="footnotesize")
