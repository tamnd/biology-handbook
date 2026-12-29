"""F11, Chapter 9, fig:f11-09-animal-or-farm. Three ways to spare a calf the loss of its horn buds."""

from _f11_09 import CODE, cow, hx, inch, mid, w, words  # noqa: F401
from bhb.figlib import figure

HEADS = ("(a)~change the animal", "(b)~breed it out", "(c)~change the farm")
ENDS = ("no pain, same stall", "no pain, but slower", "more room, more cost")
WIDE, STEP = 1.68, 1.805


def barn(c, x0, x1, y, wall=0.95, roof=0.3):
    """The front of an open barn: a floor, two posts and a roof."""
    c.path([(x0, y), (x1, y), (x1, y + wall), (x0, y + wall)], closed=True, color=hx("F6F1E7"), width=0.5, fill=hx("F6F1E7"))
    for x in (x0, x1):
        c.segment((x, y), (x, y + wall), color="ink", width=1.6)
    c.path([(x0 - 0.04, y + wall), (x1 + 0.04, y + wall), ((x0 + x1) / 2, y + wall + roof)], closed=True, color="ink",
           width=1.0, fill=hx("E3D8C6"))


@figure("f11-09-animal-or-farm", size=(w(1), 2.1), aspect="equal",
        alt="Three panels side by side, each with a cow in a barn. Panel a, change the animal: a cow without horns in a narrow "
            "stall, with the words, no pain, same stall. Panel b, breed it out: a cow without horns beside a calf without "
            "horns, with the words, no pain, but slower. Panel c, change the farm: a cow with horns in a wide space, with the "
            "words, more room, more cost.")
def animal_or_farm(c):
    inch(c)
    for k in range(3):
        x = STEP * k
        words(c, x, 1.95, HEADS[k])
        mid(c, x + WIDE / 2, 0.08, ENDS[k])
        c.segment((x, 0.3), (x + WIDE, 0.3), color="ink", width=1.0)
    barn(c, 0.33, 1.33, 0.3)                                   # a: one narrow stall
    cow(c, 0.79, 0.32, 0.82)
    for h in (0.52, 0.72):
        c.segment((0.33, h), (1.33, h), color="muted", width=1.2)
    x = STEP
    barn(c, x + 0.05, x + WIDE - 0.05, 0.3)                    # b: a cow and her calf
    cow(c, x + 0.53, 0.32, 0.86)
    cow(c, x + 1.27, 0.32, 0.52)
    x = 2 * STEP
    barn(c, x + 0.04, x + WIDE - 0.04, 0.3)                    # c: wide, with straw
    for dx in (0.18, 0.4, 1.3, 1.45, 0.75, 1.0):
        c.segment((x + dx, 0.34), (x + dx + 0.09, 0.37), color=hx("C9B48C"), width=1.0)
    cow(c, x + 0.78, 0.32, 0.86, horns=True)
