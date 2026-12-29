"""M2, Chapter 8, fig:m2-08-shared-steps. The eleven enzymes of the cycle, sorted by the other paths in which they stand."""

from _m2_08 import inch, lines, sugar
from bhb.figlib import BACK, figure, tint

ST, R = 0.098, 0.042


def step(c, x, y, left, right, name):
    """One row: what goes in and what comes out as chains, and the name of the enzyme below."""
    p = x
    for k, n in enumerate(left):
        if k:
            c.label((p - 0.035, y), "+", pos="center")
            p += 0.07
        sugar(c, p, y, n, step=ST, r=R, hot=(1,) if n == 1 else ())
        p += (n - 1) * ST + 0.13
    a = p - 0.02
    c.path([(a, y), (a + 0.27, y)], arrow="->", width=1.2)
    p = a + 0.36
    for k, n in enumerate(right):
        if k:
            c.label((p - 0.035, y), "+", pos="center")
            p += 0.07
        sugar(c, p, y, n, step=ST, r=R, hot=(1,) if name == "rubisco" and not k else ())
        p += (n - 1) * ST + 0.13
    c.text((x - 0.05, y - 0.165), name, pos="right", gap=0, color="protein")


NINE = [((3,), (3,), "phosphoglycerate kinase"), ((3,), (3,), "glyceraldehyde 3-phosphate dehydrogenase"),
        ((3,), (3,), "triose phosphate isomerase"), ((3, 3), (6,), "aldolase"), ((6,), (6,), "fructose bisphosphatase")]
TEN = [((6, 3), (4, 5), "transketolase"), ((5,), (5,), "epimerase"), ((5,), (5,), "isomerase")]
OWN = [((5, 1), (3, 3), "rubisco"), ((7,), (7,), "sedoheptulose bisphosphatase"), ((5,), (5,), "phosphoribulokinase")]


@figure(
    "m2-08-shared-steps",
    size=(5.35, 3.55),
    alt=(
        "Eleven enzymes in three frames. In the first frame, also in Chapter 9, the way back to glucose: phosphoglycerate kinase,"
        " glyceraldehyde 3-phosphate dehydrogenase, triose phosphate isomerase, aldolase and fructose bisphosphatase. In the second,"
        " also in Chapter 10, the other path: transketolase, epimerase and isomerase. In the third, almost only here: rubisco,"
        " sedoheptulose bisphosphatase and phosphoribulokinase. Above each name chains of discs show how many carbons go in and"
        " come out: rubisco takes a five and a one, a full disc, and gives two threes, one with the full disc."
    ))
def shared(c):
    inch(c)
    dy = 0.44

    def frame(x0, y1, w, n, words, fill, edge, items):
        y0 = y1 - 0.3 - n * dy
        c.rounded_rect(x0, y0, x0 + w, y1, 0.07, fill=fill, color=edge, width=1.0, layer=BACK)
        c.text((x0 + w / 2, y1 - 0.14), words)
        for k, (a, b, name) in enumerate(items):
            step(c, x0 + 0.13, y1 - 0.4 - k * dy, a, b, name)
        return y0

    y = frame(0, 0, 2.55, 5, "also in Chapter 9", PALE9, "muted", NINE)
    lines(c, (1.27, y - 0.42), "five steps from the way|back to glucose, three from|the other path, three of its own")
    y = frame(2.72, 0, 2.55, 3, "also in Chapter 10", PALE9, "muted", TEN)
    frame(2.72, y - 0.12, 2.55, 3, "almost only here", tint("accent", 0.9), "accent", OWN)


PALE9 = "#F4F5F7"
