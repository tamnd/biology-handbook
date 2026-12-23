"""F3, Chapter 1, fig:chapter-map. The six stops of the chapter; the last drops a little below the line."""

from _f3_01 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

STOPS = [
    ("1", "four\nbonds"),
    ("2", "chains, rings\nand branches"),
    ("3", "the same formula,\nmany forms"),
    ("4", "single, double\nand triple bonds"),
    ("5", "the frames\nof life"),
]
LAST = ("6", "carbon\nacross scales")

BW, BH = 2.15, 1.4
GAP = 0.65


@figure("f3-01-chapter-map", size=(w(0.9), 2.7),
        alt="A row of five numbered boxes joined left to right by arrows: four bonds; chains, rings and branches;"
            " the same formula, many forms; single, double and triple bonds; the frames of life. A sixth box,"
            " carbon across scales, drops a little below the row at the right, joined by an arrow.")
def chapter_map(c):
    xs = []
    for i, (num, title) in enumerate(STOPS):
        x0 = i * (BW + GAP)
        xs.append(x0)
        c.rounded_rect(x0, 0, x0 + BW, BH, 0.22, fill=tint("water", 0.35), color="ink", width=1.0)
        c.text((x0 + 0.4, BH - 0.35), num, pos="center")
        c.text((x0 + BW / 2 + 0.2, BH / 2 - 0.1), title.replace("\n", " "), pos="center", size="footnotesize")
        if i:
            xp = xs[i - 1] + BW
            c.arrow((xp + 0.03, BH / 2), (x0 - 0.03, BH / 2), width=0.9)
    # the sixth stop, a little below the line, off the last box
    x5 = xs[-1] + BW + GAP
    y6 = -0.9
    c.arrow((xs[-1] + BW + 0.03, BH / 2), (x5 - 0.03, BH / 2 - 0.4), width=0.9)
    c.rounded_rect(x5, y6, x5 + BW, y6 + BH, 0.22, fill=tint("plastid", 0.35), color="ink", width=1.0)
    c.text((x5 + 0.4, y6 + BH - 0.35), LAST[0], pos="center")
    c.text((x5 + BW / 2 + 0.2, y6 + BH / 2 - 0.1), LAST[1].replace("\n", " "), pos="center", size="footnotesize")
