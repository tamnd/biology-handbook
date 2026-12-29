"""A2, Chapter 1, fig:a2-01-layers (Section 4). The rooms of the trunk in four layers from the front to the back."""

from _a2_01 import clipped, dome, head, lead, say, w
from _a2_body import TONE, Body
from bhb.figlib import figure

W, H = w(1), 3.6
S = 1.50 / 620


def cell(c, x, y, title):
    """One of four places. The accent line is the diaphragm."""
    b = Body(c, at=(x, y), s=S, about=(0, 830))
    head(c, x, y + 1.62, title)
    return b


def names(c, b, side, *rows):
    """Names beside the trunk: (word, height of the word in mm, u, v of the part)."""
    x = b.at[0] + (0.60 if side > 0 else -0.60)
    for words, high, u, v in rows:
        y = b.p(0, high)[1]
        lead(c, (x, y), b.p(u, v))
        say(c, x + 0.03 * side, y, words, pos="right" if side > 0 else "left")


@figure("a2-01-layers", size=(W, H), aspect="equal", alt="Four drawings of the trunk from the front, one layer behind the other. The wall: ribs, breastbone and hip bones. The first organs: lungs and heart above the diaphragm, liver, stomach and bowel below it. Behind them: duodenum, pancreas, spleen, aorta. At the back: adrenal glands, kidneys, ureters and spine.")
def layers(c):
    c.view(0, W, 0, H)
    left, right, up, low = 1.28, 4.05, 1.88, 0.06
    b = cell(c, left, up, "the wall")
    clipped(c, b, "skeleton/spine", 830, 1445, fill=TONE["bone"], color="muted", width=0.4)
    b.draw("skeleton/sacrum", fill=TONE["bone"], color="muted", width=0.4)
    b.draw("skeleton/hip-bone", "skeleton/ribs", "skeleton/costal-cartilages", "skeleton/sternum", fill=TONE["bone"], width=0.5)
    dome(b)
    names(c, b, -1, ("ribs", 1380, -95, 1355), ("diaphragm", 1190, -114, 1213))
    names(c, b, 1, ("breastbone", 1380, 12, 1320), ("hip bone", 960, 115, 975))
    b = cell(c, right, up, "the first organs")
    b.draw("skeleton/hip-bone", fill=TONE["bone"], color="muted", width=0.5)
    b.draw("belly/small-intestine-loops", fill=TONE["gut"], width=0.35)
    b.draw("belly/large-intestine", fill=TONE["gut"], width=0.6)
    b.draw("belly/stomach", fill=TONE["gut"], width=0.6)
    b.draw("belly/liver", fill=TONE["liver"], width=0.6)
    b.draw("chest/lung", fill=TONE["air"], width=0.6)
    b.draw("chest/heart", fill=TONE["blood"], width=0.6)
    dome(b)
    names(c, b, -1, ("lung", 1360, -75, 1350), ("liver", 1190, -80, 1180), ("large bowel", 1010, -98, 1010))
    names(c, b, 1, ("heart", 1330, 45, 1300), ("stomach", 1180, 72, 1165), ("small bowel", 980, 60, 985))
    b = cell(c, left, low, "behind them")
    b.draw("skeleton/hip-bone", fill=TONE["bone"], color="muted", width=0.5)
    clipped(c, b, "skeleton/spine", 830, 1445, fill="white", color="muted", width=0.4)
    b.draw("veins/inferior-vena-cava", fill=TONE["return"], width=0.5)
    b.draw("arteries/aorta", fill=TONE["blood"], width=0.5)
    b.draw("belly/spleen", fill=TONE["filter"], width=0.6)
    b.draw("belly/pancreas", fill=TONE["gland"], width=0.6)
    b.draw("belly/duodenum", fill=TONE["gut"], width=0.6)
    dome(b)
    names(c, b, -1, ("great vein", 1230, -14, 1210), ("duodenum", 1080, -52, 1090))
    names(c, b, 1, ("aorta", 1385, 22, 1330), ("spleen", 1190, 95, 1165), ("pancreas", 1080, 30, 1122))
    b = cell(c, right, low, "at the back")
    b.draw("skeleton/hip-bone", fill=TONE["bone"], color="muted", width=0.5)
    clipped(c, b, "skeleton/spine", 830, 1445, fill=TONE["bone"], width=0.5)
    b.draw("skeleton/sacrum", fill=TONE["bone"], width=0.5)
    b.draw("urinary/ureter", "urinary/bladder", fill=TONE["filter"], width=0.5)
    b.draw("urinary/kidney", fill=TONE["filter"], width=0.6)
    b.draw("urinary/adrenal-gland", fill=TONE["gland"], width=0.6)
    dome(b)
    names(c, b, -1, ("spine", 1290, -10, 1290), ("right kidney", 1100, -70, 1095), ("bladder", 890, -20, 888))
    names(c, b, 1, ("adrenal", 1230, 55, 1165), ("left kidney", 1110, 72, 1110), ("ureter", 980, 34, 985))
