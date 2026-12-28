"""L5, Chapter 9, fig:l5-09-chapter-map (index.md). Six sections in four groups, with a small picture for each."""

from _l5_09 import MUD, camera, cat_print, cat_sits, dog_print, head, leaf, nut, press, put, say, small_mine, w
from bhb.figlib import figure, tint

W, H = w(1), 2.62
BH, BW = 1.00, 0.97
GROUPS = {"Feet": (0.02, 1.99), "Things": (2.16, 4.13), "Wait": (4.30, 5.27)}


def one_print(c, x, y):
    c.rounded_rect(x - 0.42, y - 0.30, x + 0.42, y + 0.30, 0.05, fill=MUD, color=None)
    press(c, dog_print(), put(x, y + 0.01, 0.078), light=0.010, width=0.4)


def row(c, x, y):
    c.rounded_rect(x - 0.42, y - 0.30, x + 0.42, y + 0.30, 0.05, fill=MUD, color=None)
    for k in range(4):
        press(c, cat_print(), put(x - 0.33 + 0.22 * k, y + (0.11 if k % 2 else -0.11), 0.056, -90), light=0.0, width=0.3)


def things(c, x, y):
    nut(c, put(x - 0.20, y + 0.02, 0.38))
    nut(c, put(x + 0.21, y - 0.03, 0.36, 25))


def on_leaf(c, x, y):
    q = put(x - 0.40, y - 0.02, 0.86)
    leaf(c, q, width=0.8, veins=6)
    small_mine(c, q)


def waits(c, x, y):
    camera(c, put(x, y, 0.60))


def judge(c, x, y):
    cat_sits(c, put(x, y - 0.29, 0.56), fill=tint("ink", 0.45))
    for m in (-0.40, 0.40):
        c.text((x + m, y), r"\textbf{?}")


@figure("l5-09-chapter-map", size=(W, H), aspect="equal",
        alt="Six numbered boxes in four groups. Feet: 1 four prints, 2 a row of prints. Things: 3 left behind, 4 on a leaf. Wait: 5 a camera. Judge: 6 three questions. "
            "Arrows lead from the first three groups to the last box.")
def chapter_map(c):
    c.view(0, W, 0, H)
    top = H - 0.28
    for group, (x0, x1) in GROUPS.items():
        head(c, (x0 + x1) / 2, H - 0.12, group)
    for x, words, icon in ((0.02, "1  four prints", one_print), (1.02, "2  a row", row), (2.16, "3  left behind", things), (3.16, "4  on a leaf", on_leaf), (4.30, "5  a camera", waits)):
        c.rounded_rect(x, top - BH, x + BW, top, 0.08, fill="white", color="muted", width=0.8)
        icon(c, x + BW / 2, top - 0.40)
        say(c, x + BW / 2, top - BH + 0.15, words)
    x0, x1 = W / 2 - 0.92, W / 2 + 0.92
    c.rounded_rect(x0, 0.02, x1, 0.92, 0.08, fill="white", color="accent", width=1.6)
    judge(c, W / 2, 0.58)
    say(c, W / 2, 0.15, "6  three questions")
    head(c, x0 - 0.12, 0.47, "Judge", pos="left")
    c.arrow((1.00, top - BH - 0.05), (x0 + 0.20, 0.97), width=1.6)
    c.arrow((W / 2 + 0.50, top - BH - 0.05), (W / 2 + 0.30, 0.97), width=1.6)
    c.arrow((4.78, top - BH - 0.05), (x1 - 0.02, 0.97), width=1.6)
