"""F4, Chapter 1, fig:tangled-cause. Why the windowsill test of warmth fails. The place sets both the warmth and the

light, so the two change together, and the growth you measure could flow down either path. The causes are tangled.
"""

from _f4_fair import box, frame, say, w
from bhb.figlib import figure

ALT = ("A diagram of tangled causes. On the left a box reads warmth, on the right a box reads light, and at the"
       " bottom a box reads growth. A dashed arrow from warmth to growth is marked the link you want to measure. At"
       " the top a fourth box reads the place, windowsill or cupboard. Two solid arrows run down from the place, one"
       " to warmth and one to light, and a solid arrow runs from light to growth. Because the place sets both the"
       " warmth and the light, the warmth and the light change together, and the growth could flow down either path."
       " A note in the middle reads warmth and light are tangled, so the test cannot tell them apart.")

SIZE = (w(0.8), 2.9)


@figure("f4-01-tangled-cause", size=SIZE, aspect="equal", alt=ALT)
def tangled_cause(c):
    wide, _ = frame(c, *SIZE)
    mid = wide / 2
    warm, light = mid - 14.0, mid + 14.0

    box(c, mid - 8.6, 22.6, mid + 8.6, 27.6)
    say(c, mid, 25.9, "the place", "(windowsill or cupboard)")
    for x, words in ((warm, "warmth"), (light, "light")):
        box(c, x - 5.0, 12.6, x + 5.0, 16.0)
        say(c, x, 14.3, words)
    box(c, mid - 5.0, 0.4, mid + 5.0, 3.8)
    say(c, mid, 2.1, "growth")

    # the place sets both, and the light has its own way to the growth
    c.segment((mid - 5.0, 22.3), (warm + 1.4, 16.3), width=1.2, arrow="->")
    c.segment((mid + 5.0, 22.3), (light - 1.4, 16.3), width=1.2, arrow="->")
    c.segment((light - 1.4, 12.3), (mid + 3.2, 4.1), width=1.2, arrow="->")
    c.segment((warm + 1.4, 12.3), (mid - 3.2, 4.1), color="muted", width=1.2, dash="dashed", arrow="->")
    say(c, warm - 1.8, 7.4, "the link you", "want to measure", color="muted")
    say(c, mid, 15.1, "warmth and light", "are tangled", color="accent")
