"""A2, Chapter 1, fig:a2-01-summary (summary.md). The map of the body in six small pictures."""

from _a2_01 import dome, donor_form, head, lead, say, sheet, w
from _a2_body import TONE, Body
from bhb.figlib import figure, tint

W, H = w(1), 3.55
X = (0.88, 2.645, 4.41)
UP, LOW = 1.86, 0.05
TALL = 1.36


@figure("a2-01-summary", size=(W, H), aspect="equal", alt="Six small pictures. Words: a body with left and right marked as its own sides. Planes: a body cut by a vertical and a horizontal line. Rooms: lungs and heart above the diaphragm, liver and bowel below it. Systems: the pancreas belongs to digestion and to hormones. Pictures: a slice of the belly in shades of grey. Donors: a signed form.")
def summary(c):
    c.view(0, W, 0, H)
    names = ("words", "planes", "rooms", "systems", "pictures", "donors")
    spots = [(x, y) for y in (UP, LOW) for x in X]
    for (x, y), name in zip(spots, names, strict=True):
        head(c, x, y + TALL + 0.14, name)
        sheet(c, x - 0.84, y, x + 0.84, y + TALL, color="muted", width=0.8)
    x, y = spots[0]
    b = Body(c, at=(x, y + 0.06), s=1.22 / 1719)
    b.draw("surface/skin", fill=TONE["skin"], width=0.8)
    say(c, x - 0.55, y + 0.90, "right")
    say(c, x + 0.55, y + 0.90, "left")
    x, y = spots[1]
    b = Body(c, at=(x, y + 0.08), s=1.18 / 1719)
    b.draw("surface/skin", fill=TONE["skin"], width=0.8)
    c.path([(x, y + 0.04), (x, y + 1.31)], color="accent", width=1.8)
    c.path([(x - 0.42, b.p(0, 1118)[1]), (x + 0.42, b.p(0, 1118)[1])], color="accent", width=1.8)
    x, y = spots[2]
    b = Body(c, at=(x, y + 0.06), s=1.98 / 1000, about=(0, 830))
    b.draw("skeleton/hip-bone", fill=TONE["bone"], width=0.6)
    b.draw("belly/small-intestine", "belly/large-intestine", "belly/stomach", fill=TONE["gut"], width=0.5)
    b.draw("belly/liver", fill=TONE["liver"], width=0.5)
    b.draw("chest/lung", fill=TONE["air"], width=0.5)
    b.draw("chest/heart", fill=TONE["blood"], width=0.5)
    dome(b, 2.0)
    x, y = spots[3]
    b = Body(c, at=(x, y + 0.72), s=7.4 / 1000, about=(12, 1120))
    b.draw("belly/duodenum", fill=TONE["gut"], width=0.6)
    b.draw("belly/pancreas", fill=TONE["gland"], width=0.9)
    say(c, x + 0.22, y + 0.22, "digestion")
    lead(c, (x + 0.10, y + 0.32), b.p(-4, 1112))
    say(c, x - 0.10, y + 1.20, "hormones")
    lead(c, (x + 0.02, y + 1.10), b.p(38, 1136))
    x, y = spots[4]
    sheet(c, x - 0.78, y + 0.06, x + 0.78, y + TALL - 0.06, fill="ink", color=None)
    b = Body(c, view="cut", at=(x, y + TALL / 2), s=1.40 / 292, about=(0, 26))
    b.draw("cut-belly/body", fill=tint("ink", 0.30), color=None)
    b.draw("cut-belly/muscle", fill=tint("ink", 0.55), color=None)
    b.draw("cut-belly/liver", "cut-belly/transverse-colon", "cut-belly/ascending-colon", "cut-belly/descending-colon", "cut-belly/duodenum", "cut-belly/pancreas", "cut-belly/kidney-right", "cut-belly/kidney-left", "cut-belly/aorta", "cut-belly/inferior-vena-cava", fill=tint("ink", 0.62), color="ink", width=0.3)
    b.draw("cut-belly/vertebra", "cut-belly/ribs", fill="white", color=None)
    x, y = spots[5]
    donor_form(c, x, y + TALL / 2, 1.5)
