"""A1, Chapter 10, fig:a1-10-four-bodies (section 5). One or two animals of each living group with the two counts that sort them: pairs of feelers and pairs of legs."""

from _a1_10 import GREY, beetle, centipede, head, millipede, say, spider, w, woodlouse
from bhb.figlib import figure

W, H = w(1), 3.5
BW, BH = (W - 0.16) / 2, 1.68


@figure("a1-10-four-bodies", size=(W, H), aspect="equal",
        alt="Four boxes. Chelicerates: a spider from above with two body parts; feelers none, legs 4 pairs. Myriapods: a centipede from above and a millipede from the side; feelers 1 pair, legs many "
            "pairs. Crustaceans: a woodlouse from above; feelers 2 pairs, legs 7 pairs here. Insects: a beetle from above; feelers 1 pair, legs 3 pairs.")
def four(c):
    c.view(0, W, 0, H)

    def put_box(i, j, name, feelers, legs):
        x0, y0 = 0.03 + i * (BW + 0.10), 0.03 + (1 - j) * (BH + 0.08)
        c.rounded_rect(x0, y0, x0 + BW, y0 + BH, 0.08, color="muted", width=0.8, fill="white")
        head(c, x0 + BW / 2, y0 + BH - 0.16, name)
        say(c, x0 + 0.12, y0 + 0.36, "feelers: " + feelers, pos="right", gap=0)
        say(c, x0 + 0.12, y0 + 0.15, "legs: " + legs, pos="right", gap=0)
        return x0 + BW / 2, y0 + 0.98

    x, y = put_box(0, 0, "Chelicerates", "none", "4 pairs")
    spider(c, x, y - 0.02, 0.86)
    x, y = put_box(1, 0, "Myriapods", "1 pair", "many pairs")
    centipede(c, x - 0.05, y + 0.17, 1.55, wide=0.042)
    millipede(c, x, y - 0.22, 1.75)
    x, y = put_box(0, 1, "Crustaceans", "2 pairs", "7 pairs here")
    woodlouse(c, x - 0.05, y, 1.30, front=GREY, back=GREY, limb=GREY)
    x, y = put_box(1, 1, "Insects", "1 pair", "3 pairs")
    beetle(c, x, y, 1.15)
