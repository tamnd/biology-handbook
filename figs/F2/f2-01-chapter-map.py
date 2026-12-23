"""F2, Chapter 1, fig:chapter-map. The five stops of the chapter, with a branch to the data lab."""

from _f2_01 import CODE, w  # noqa: F401
from bhb.figlib import figure, tint

STOPS = [
    ("1", "what a body\nis made of"),
    ("2", "inside\nthe atom"),
    ("3", "isotopes\nand mass"),
    ("4", "why\nthese four"),
    ("5", "across\nscales"),
]

BW, BH = 2.3, 1.5
GAP = 0.8


@figure("f2-01-chapter-map", size=(w(0.9), 2.5),
        alt="A row of five numbered boxes joined left to right by arrows, each with a short title: what a body is"
            " made of, inside the atom, isotopes and mass, why these four, across scales. A branch arrow drops from"
            " box four to a sixth box below, labelled data lab, the elements in food.")
def chapter_map(c):
    xs = []
    for i, (num, title) in enumerate(STOPS):
        x0 = i * (BW + GAP)
        xs.append(x0)
        c.rounded_rect(x0, 0, x0 + BW, BH, 0.25, fill=tint("water", 0.35), color="ink", width=1.0)
        c.text((x0 + 0.45, BH - 0.4), num, pos="center")
        c.text((x0 + BW / 2 + 0.2, BH / 2 - 0.15), title.replace("\n", " "), pos="center", size="footnotesize")
        if i:
            xp = xs[i - 1] + BW
            c.arrow((xp + 0.05, BH / 2), (x0 - 0.05, BH / 2), width=0.9)
    # the branch to the data lab, under box four
    x4 = xs[3]
    ly = -1.6
    lab_top = ly + BH * 0.8
    c.arrow((x4 + BW / 2, -0.05), (x4 + BW / 2, lab_top + 0.05), width=0.9)
    c.rounded_rect(x4 - 0.2, ly, x4 + BW + 0.2, lab_top, 0.25,
                   fill=tint("plastid", 0.35), color="ink", width=1.0, dash="dashed")
    c.text((x4 + BW / 2, ly + BH * 0.4), "data lab: elements in food", pos="center", size="footnotesize")
