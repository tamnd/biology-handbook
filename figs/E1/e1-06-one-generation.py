"""E1, Chapter 6, fig:e1-06-one-generation (01-one-generation-by-hand.md). A thousand newborn mice, the part of each
genotype that lives, the survivors and their copies. Made-up numbers."""

from _e1_06 import CODE, FAINT, box, sheet, w, words  # noqa: F401
from bhb.figlib import figure, tint

SHARE = {"AA": 0.16, "Aa": 0.48, "aa": 0.36}
LIVES = {"AA": 0.75, "Aa": 0.50, "aa": 0.25}
FILL = {"AA": tint("accent", 0.45), "Aa": tint("accent", 0.72), "aa": FAINT}
Y0, TALL = 1.35, 5.0          # 1,000 mice are 5 cm high


def stack(c, x0, x1, parts, whole, unit):
    y = Y0
    for g, n in reversed(parts):
        y1 = y + unit * n / whole
        box(c, x0, y, x1, y1, fill=FILL[g])
        c.label(((x0 + x1) / 2, (y + y1) / 2), rf"{n}\;{g}", pos="center")
        y = y1
    return y


@figure("e1-06-one-generation", size=(w(1), 7.4 / 2.54), aspect="equal",
        alt="Four panels from left to right. Panel a, the newborn mice: a bar of 1,000 mice split in 160 AA, 480 Aa and"
            " 360 aa. Panel b, survival: 75, 50 and 25 of each hundred stay. Panel c, the survivors: a shorter bar of"
            " 450 mice split in 120 AA, 240 Aa and 90 aa. Panel d, the copies: a full bar of 900 copies in which 480"
            " are A and 420 are a, with a mark that the share of A went from 0.40 to 0.53.")
def one_generation(c):
    born = {g: round(1000 * s) for g, s in SHARE.items()}
    alive = {g: round(born[g] * LIVES[g]) for g in born}
    big, small = 2 * alive["AA"] + alive["Aa"], 2 * alive["aa"] + alive["Aa"]
    assert (list(alive.values()), big, small) == ([120, 240, 90], 480, 420) and round(big / (big + small), 3) == 0.533
    sheet(c, 13.4, 7.4)
    top = stack(c, 0.3, 2.5, list(born.items()), 1000, TALL)
    words(c, 1.4, top + 0.35, "1,000 mice")
    words(c, 1.4, 0.75, "(a) newborn")
    for g, y in (("AA", 4.95), ("Aa", 3.15), ("aa", 1.35)):
        for k in range(100):
            i, j = k % 10, 9 - k // 10
            on = k < 100 * LIVES[g]
            c.circle((4.5 + 0.15 * i, y + 0.07 + 0.15 * j), 0.06, n=12, color="ink" if on else "light", width=0.4,
                     fill=FILL["AA"] if on else "white")
        c.label((4.3, y + 0.75), g, pos="left")
        words(c, 6.0, y + 0.75, f"{LIVES[g]:.2f}", pos="right")
    words(c, 5.2, 0.75, "(b) survival")
    c.arrow((2.7, 3.85), (3.5, 3.85), width=1.2)
    c.arrow((7.05, 3.85), (7.7, 3.85), width=1.2)
    top = stack(c, 7.95, 9.65, list(alive.items()), 1000, TALL * 1.0)
    words(c, 8.8, top + 0.35, "450 mice")
    words(c, 8.8, 0.75, "(c) survivors")
    c.arrow((9.8, 2.4), (10.35, 2.4), width=1.2)
    x0, x1 = 10.6, 11.9
    cut = Y0 + TALL * small / (big + small)
    box(c, x0, Y0, x1, cut, fill=FILL["aa"])
    box(c, x0, cut, x1, Y0 + TALL, fill=FILL["AA"])
    c.label(((x0 + x1) / 2, (cut + Y0 + TALL) / 2), rf"{big}\;A", pos="center")
    c.label(((x0 + x1) / 2, (cut + Y0) / 2), rf"{small}\;a", pos="center")
    words(c, (x0 + x1) / 2, Y0 + TALL + 0.35, "900 copies")
    words(c, 11.7, 0.75, "(d) their copies")
    old = Y0 + TALL * 0.6
    c.segment((x0 - 0.12, old), (x1 + 0.35, old), dash="dashed", width=1.0)
    words(c, x1 + 0.35, old, "0.40", pos="right")
    c.segment((x1, cut), (x1 + 0.35, cut), width=1.0)
    words(c, x1 + 0.35, cut, "0.53", pos="right")
