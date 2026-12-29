"""E4, Chapter 5, fig:e4-05-ring-frames. Cholesterol and the sterane (cholestane) that is left of it after burial: the OH group and
the double bond are gone, the rings and the tail stay (summons2006). Frames of carbon only, drawn from their standard formula."""

from _e4_05 import steroid, w
from bhb.figlib import figure

W, H = w(1), 1.95


@figure("e4-05-ring-frames", size=(W, H), aspect="equal",
        alt="Left, cholesterol: three rings of six corners and one of five side by side, a tail at the right end, OH at the left end and "
            "one double line in colour. An arrow to the right. The sterane: the same rings and tail with no OH and no double line.")
def ring_frames(c):
    c.view(0, W, 0, H)
    s = 0.212
    steroid(c, 0.62, 0.72, s, True)
    steroid(c, 3.38, 0.72, s, False)
    c.arrow((2.42, 0.92), (3.04, 0.92), color="ink", width=1.3)
    c.text((1.20, 0.20), "cholesterol, in a living membrane", pos="center")
    c.text((4.12, 0.20), "a sterane, in old rock", pos="center")
    c.text((2.71, 1.07), "heat", pos="center")
    c.text((2.71, 0.76), "time", pos="center")
