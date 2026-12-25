"""F1, Chapter 16, fig:provenance-chain. How a number travels: born in the primary paper, it moves forward through

reviews to the textbook table you read, and to check it you follow the trail back from the table to the paper that
measured it.
"""

from _f1_16 import CODE, document, w  # noqa: F401
from bhb.figlib import figure, tint

NODES = [
    (1.3, "primary", ["the primary", "paper"], "the measurement"),
    (4.1, "review", ["a review"], ""),
    (6.9, "review", ["a review"], ""),
    (9.7, "table", ["a textbook", "table"], "the number you read"),
]
YC = 1.4


@figure("f1-16-provenance-chain", size=(w(0.95), 2.4), aspect="auto",
        alt="A chain of four documents left to right, joined by grey forward arrows labelled cites. On the far"
            " left a primary paper, headed the measurement, drawn with a small chart on it. Next two review"
            " articles, then on the far right a textbook table drawn as a plain grid. A bold arrow runs back along"
            " the top from the textbook to the primary paper, labelled the trail back. The number travels forward"
            " as each later work cites the one before, and you check it by following the trail back to the"
            " measurement.")
def provenance_chain(c):
    # Forward arrows, left to right, each later work cites the one before.
    for a, b in zip(NODES[:-1], NODES[1:]):
        c.path([(a[0] + 0.55, YC), (b[0] - 0.55, YC)], color="muted", width=1.0, arrow="->")
    cx_mid = (NODES[0][0] + NODES[2][0]) / 2
    c.text((cx_mid, YC - 0.08), "cites", pos="below", size="footnotesize", color="mutedtext")

    for x, kind, title, caption in NODES:
        if kind == "table":
            c.rounded_rect(x - 0.42, YC - 0.56, x + 0.42, YC + 0.56, 0.03, color="ink", width=1.0, fill="white")
            for k in range(1, 3):
                c.segment((x - 0.42, YC - 0.56 + 0.37 * k), (x + 0.42, YC - 0.56 + 0.37 * k), color="muted",
                          width=0.6)
            for k in (1,):
                c.segment((x - 0.42 + 0.42 * (k + 1), YC - 0.56), (x - 0.42 + 0.42 * (k + 1), YC + 0.56),
                          color="muted", width=0.6)
        else:
            document(c, x, YC, s=1.0, fill=(tint("ink", 0.9) if kind == "primary" else "white"))
            if kind == "primary":
                c.segment((x - 0.25, YC - 0.2), (x - 0.05, YC - 0.2), color="ink", width=1.0)
                c.segment((x - 0.05, YC - 0.2), (x - 0.05, YC + 0.1), color="ink", width=1.0)
                c.point((x + 0.18, YC + 0.18), color="ink", r=1.4)
        for k, line in enumerate(title):
            c.text((x, YC - 0.85 - 0.4 * k), line, pos="below", size="footnotesize")
        if caption:
            c.text((x, YC + 0.95), caption, pos="above", size="footnotesize", color="mutedtext")

    # The trail back, a bold arrow from the table to the primary paper along the top.
    ytop = YC + 1.55
    c.path([(NODES[-1][0], YC + 0.65), (NODES[-1][0], ytop), (NODES[0][0], ytop), (NODES[0][0], YC + 0.65)],
           color="ink", width=1.3, arrow="->")
    c.text(((NODES[0][0] + NODES[-1][0]) / 2, ytop + 0.05), "the trail back", pos="above", size="footnotesize")
