"""A2, Chapter 9, fig:a2-09-thrombin-curve (section 5). Thrombin made in fresh blood: the published means of Brummel and others 2002, joined by straight lines."""

from _a2_09 import w
from bhb.figlib import figure

W, H = w(1), 2.95
T1, A, RATE, TOP = 4.6, 26.0, 83.9, 851.0
T2 = T1 + (TOP - A) / RATE


@figure("a2-09-thrombin-curve", size=(W, H), aspect="auto",
        alt="A graph. The horizontal axis is the time after the start from 0 to 20 minutes, and the vertical axis the thrombin made so far from 0 to 900 nanomolar. The line "
            "stays near zero for 4.6 minutes, where it stands at 26. Then it rises steeply in a straight line to 851 at about 14 minutes and stays level. A dashed vertical "
            "line at 4.7 minutes marks the moment when the blood is solid.")
def curve(c):
    c.view(-2.2, 21.6, -170, 1080)
    c.axes(0, 20, 0, 900, xlabel="", ylabel="", xticks=(0, 5, 10, 15, 20), yticks=(0, 200, 400, 600, 800), over=0.6)
    c.path([(4.7, 0), (4.7, 800)], color="ink", width=1.0, dash="dashed")
    c.path([(0, 0), (T1, A), (T2, TOP), (20, TOP)], color="accent", width=2.0)
    c.text((10, -128), r"\strut minutes after the start")
    c.text((-2.1, 1030), r"\strut thrombin made so far (nM)", pos="right")
    c.text((4.5, 760), r"\strut the blood", pos="left")
    c.text((4.5, 685), r"\strut is solid", pos="left")
    c.text((2.35, 95), r"\strut slow start", pos="center")
    c.text((10.6, 400), r"\strut the flood", pos="right")
    c.text((17.2, 770), r"\strut the end", pos="center")
