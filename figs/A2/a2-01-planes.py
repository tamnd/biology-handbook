"""A2, Chapter 1, fig:a2-01-planes (Section 3). Three planes, each seen on its edge, and what lies in each one."""

from _a2_01 import head, say, w
from _a2_body import TONE, Body
from bhb.figlib import figure

W, H = w(1), 3.55
X = (0.88, 2.64, 4.40)
TOP, LOW = 1.92, 0.30


def small(c, x, view):
    b = Body(c, view=view, at=(x, TOP), s=1.30 / 1719, about=(0 if view == "front" else -20, 0))
    b.draw("surface/skin", fill=TONE["skin"], width=0.8)
    return b


@figure("a2-01-planes", size=(W, H), aspect="equal", alt="Three columns. The sagittal plane is a vertical line on a body from the front, and below it stands the body from the side with brain, spine, heart and bladder. The frontal plane is a vertical line on a body from the side, and below it stands the body from the front with lungs, liver and kidneys. The transverse plane is a horizontal line, and below it lies a slice of the belly.")
def planes(c):
    c.view(0, W, 0, H)
    for x, name in zip(X, ("sagittal", "frontal", "transverse"), strict=True):
        head(c, x, H - 0.12, name)
        c.path([(x, TOP - 0.10), (x, TOP - 0.34)], width=1.6, arrow="->")
    small(c, X[0], "front")
    c.path([(X[0], TOP - 0.05), (X[0], TOP + 1.37)], color="accent", width=2.0)
    small(c, X[1], "side")
    c.path([(X[1] + 0.03, TOP - 0.05), (X[1] + 0.03, TOP + 1.37)], color="accent", width=2.0)
    b = small(c, X[2], "front")
    c.path([b.p(-430, 1118), b.p(430, 1118)], color="accent", width=2.0)
    s = 1.24 / 1719
    b = Body(c, view="side", at=(X[0], LOW), s=s, about=(-20, 0))
    b.draw("surface/skin", fill=TONE["skin"], width=0.9)
    b.draw("skeleton/spine", "skeleton/sacrum", "skeleton/sternum", fill=TONE["bone"], width=0.4)
    b.draw("nerves/brain", fill=TONE["nerve"], width=0.4)
    b.draw("chest/heart", fill=TONE["blood"], width=0.4)
    b.draw("belly/liver", fill=TONE["liver"], width=0.4)
    b.draw("urinary/bladder", fill=TONE["filter"], width=0.4)
    say(c, X[0], 0.13, "seen from the side")
    b = Body(c, at=(X[1], LOW), s=s)
    b.draw("surface/skin", fill=TONE["skin"], width=0.9)
    b.draw("nerves/brain", fill=TONE["nerve"], width=0.4)
    b.draw("skeleton/spine", "skeleton/hip-bone", "skeleton/femur", "skeleton/humerus", "skeleton/tibia", fill=TONE["bone"], width=0.4)
    b.draw("chest/lung", fill=TONE["air"], width=0.4)
    b.draw("belly/liver", fill=TONE["liver"], width=0.4)
    b.draw("urinary/kidney", fill=TONE["filter"], width=0.4)
    say(c, X[1], 0.13, "seen from the front")
    b = Body(c, view="cut", at=(X[2], 0.92), s=1.42 / 292, about=(0, 26))
    b.draw("cut-belly/body", fill=TONE["skin"], width=1.0)
    b.draw("cut-belly/muscle", fill=TONE["meat"], color=None)
    b.draw("cut-belly/ribs", "cut-belly/vertebra", fill=TONE["bone"], width=0.4)
    b.draw("cut-belly/liver", fill=TONE["liver"], width=0.4)
    b.draw("cut-belly/transverse-colon", "cut-belly/ascending-colon", "cut-belly/descending-colon", "cut-belly/duodenum", "cut-belly/pancreas", fill=TONE["gut"], width=0.4)
    b.draw("cut-belly/kidney-right", "cut-belly/kidney-left", fill=TONE["filter"], width=0.4)
    b.draw("cut-belly/aorta", fill=TONE["blood"], width=0.4)
    b.draw("cut-belly/inferior-vena-cava", fill=TONE["return"], width=0.4)
    say(c, X[2], 0.13, "seen from the feet")
