"""A2, Chapter 16, fig:a2-16-fuel-stores (section 2). What is in store, and what a run of two hours and a marathon ask of the sugar."""

from _a2_16 import GREY, SHADE, head, say, w
from bhb.figlib import figure, tint

W, H = w(1), 2.75
STORE = [("glucose in the blood", 70, "70"), ("glycogen in the liver", 1700, "1,700"), ("glycogen in the muscles", 6800, "6,800"), ("one kilogram of fat", 37000, "37,000")]
NEED = [("two hours of our runner", 4800, "4,800"), ("a marathon", 8200, "8,200")]


@figure("a2-16-fuel-stores", size=(W, H), aspect="equal",
        alt="Bars that lie on their side and show energy in kilojoules. Stores: glucose in the blood 70, a line that can hardly be seen; glycogen in the liver 1,700; "
            "glycogen in the muscles 6,800; one kilogram of fat 37,000, a bar that runs to the right edge. Below them two bars for the sugar that runs need: two hours "
            "of our runner 4,800, and a marathon 8,200. The marathon bar is nearly as long as the two glycogen bars together, 8,500.")
def stores(c):
    c.view(0, W, 0, H)
    x0, full = 1.78, 2.88
    y = H - 0.14
    head(c, 0.02, y, "in store", pos="right"); say(c, W - 0.02, y, "energy, kJ", pos="left")
    y -= 0.31
    for i, (name, v, words) in enumerate(STORE + NEED):
        if i == 4:
            y -= 0.02
            head(c, 0.02, y, "sugar that runs need", pos="right")
            y -= 0.31
        d = v / 37000 * full
        say(c, x0 - 0.08, y, name, pos="left")
        c.polygon([(x0, y - 0.11), (x0 + d, y - 0.11), (x0 + d, y + 0.11), (x0, y + 0.11)], fill=(tint("energy", 0.55) if i < 3 else SHADE if i == 3 else GREY), color="ink", width=0.7)
        say(c, x0 + d + 0.06, y, words, pos="right")
        y -= 0.34
    c.segment((x0, y + 0.18), (x0, H - 0.30), width=0.8)
