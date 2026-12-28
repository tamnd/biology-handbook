"""E1, Chapter 3, fig:e1-03-nested-groups. Panel (a): eight animals sorted by features, groups inside groups.
Panel (b): five things that people make, sorted by parts: the groups cross."""

from _e1_03 import w
from bhb.figlib import figure, tint

W, H = w(1), 3.1
PW = W / 2


@figure("e1-03-nested-groups", size=(W, H), panels=2, cols=2, aspect="equal",
        alt="Two panels. Panel a: a large box with the label backbone holds a trout and a smaller box with the label four limbs. "
            "That box holds a frog and two boxes that do not touch: one with the label hair and milk, with a mouse, a bat, "
            "a whale and a human, and one with the label feathers, with a sparrow and a duck. No box crosses another. "
            "Panel b: three circles with the labels wheels, engine and wings overlap. A bicycle has wheels only, a boat has "
            "an engine only and a kite has wings only. A car stands where wheels and engine overlap, and an airliner "
            "stands in the middle, where all three overlap.")
def nested_groups(cs):
    a, b = cs
    for c in cs:
        c.view(0, PW, 0, 2.85)
    a.caption = "groups of living things"
    b.caption = "groups of made things"
    a.rounded_rect(0.03, 0.05, PW - 0.06, 2.80, 0.10, color="ink", width=1.1, fill="white")
    a.text((0.12, 2.66), r"\textbf{backbone}", pos="right")
    a.text((PW - 0.30, 2.66), "trout", pos="left")
    a.rounded_rect(0.13, 0.15, PW - 0.16, 2.48, 0.09, color="series1", width=1.1, fill=tint("series1", 0.92))
    a.text((0.22, 2.32), r"\textbf{four limbs}", pos="right")
    a.text((PW - 0.38, 2.32), "frog", pos="left")
    a.rounded_rect(0.23, 0.95, PW - 0.26, 2.12, 0.08, color="series2", width=1.1, fill=tint("series2", 0.82))
    a.text((0.32, 1.95), r"\textbf{hair and milk}", pos="right")
    for x, y, t in ((0.55, 1.60, "mouse"), (1.70, 1.60, "bat"), (0.55, 1.22, "whale"), (1.70, 1.22, "human")):
        a.text((x + 0.10, y), t, pos="center")
    a.rounded_rect(0.23, 0.25, PW - 0.26, 0.85, 0.08, color="series3", width=1.1, fill=tint("series3", 0.82))
    a.text((0.32, 0.69), r"\textbf{feathers}", pos="right")
    a.text((0.65, 0.42), "sparrow", pos="center")
    a.text((1.80, 0.42), "duck", pos="center")

    r = 0.82
    P = {"wheels": (0.86, 1.72), "engine": (PW - 0.86, 1.72), "wings": (PW / 2, 0.90)}
    for (n, p), col in zip(P.items(), ("series1", "series2", "series3")):
        b.circle(p, r, color=col, width=1.2)
    b.text((0.62, 2.68), r"\textbf{wheels}", pos="center")
    b.text((PW - 0.62, 2.68), r"\textbf{engine}", pos="center")
    b.text((0.24, 0.42), r"\textbf{wings}", pos="center")
    b.text((0.50, 1.95), "bicycle", pos="center")
    b.text((PW - 0.46, 1.95), "boat", pos="center")
    b.text((PW / 2, 1.98), "car", pos="center")
    b.text((PW / 2, 0.42), "kite", pos="center")
    b.text((PW / 2, 1.42), "airliner", pos="center")
