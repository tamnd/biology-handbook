"""E4, Chapter 9, fig:e4-09-summary. The finds of the chapter on one line of time.

Periods after the chart of the International Commission on Stratigraphy (2026). Bars: ranges given by the papers of the
sections; a hollow dot marks an age that is disputed or a find whose nature is disputed."""
from _e4_09 import w

from bhb.figlib import figure, tint

W, H = w(1), 3.5
L, R, T0, T1 = 1.72, 5.18, 520.0, 360.0


def X(t):
    return L + (T0 - t) / (T0 - T1) * (R - L)


@figure("e4-09-summary", size=(W, H), aspect="equal",
        alt="A chart of time from 520 to 360 million years ago, with the past on the left and the bands Cambrian, Ordovician, "
            "Silurian and Devonian. From the top the rows are: the molecular clock for land plants, a bar from 515 to 474; spores, a hollow "
            "dot at 480 and a filled one at 472; Cooksonia at 432; the millipede with two hollow dots at 428 and 414; the "
            "Rhynie chert with two dots at 411.5 and 407; the trees of Somerset at 390, Cairo at 386 and Xinjiang at 374. "
            "At the bottom an arrow marks more mud on land from about 443 onwards.")
def summary(c):
    c.view(0, W, 0, H)
    top, bot = 3.18, 0.50
    for a, b, name, k in ((520, 486.9, "Cambrian", 0.90), (486.9, 443.1, "Ordovician", 0.80), (443.1, 419.6, "Silurian", 0.90), (419.6, 360, "Devonian", 0.80)):
        c.polygon([(X(a), bot), (X(b), bot), (X(b), top), (X(a), top)], fill=tint("membrane", k), color=None, width=0)
        c.text(((X(a) + X(b)) / 2, 3.33), name, pos="center")
    c.segment((L, bot), (R, bot), color="ink", width=0.7)
    for t in range(520, 359, -40):
        c.segment((X(t), bot), (X(t), bot - 0.05), color="ink", width=0.7)
        c.text((X(t), bot - 0.16), str(t), pos="center")
    c.text(((L + R) / 2, 0.10), "million years ago", pos="center")
    rows = [("molecular clock", [(515.2, 473.5, None, 1)]), ("spores", [(482, 478, 480, 0), (473, 471, 472, 1)]),
            (r"\textit{Cooksonia}", [(433, 431, 432, 1)]), ("millipede", [(430, 426, 428, 0), (418.1, 409.3, 413.7, 0)]),
            ("Rhynie chert", [(412.8, 410.2, 411.5, 1), (409.3, 404.9, 407.1, 1)]), ("tree, Somerset", [(392, 388, 390, 1)]),
            ("roots, Cairo", [(387, 385, 386, 1)]), ("tree, Xinjiang", [(375, 373, 374, 1)])]
    dy = (top - bot - 0.10) / 9
    for i, (name, marks) in enumerate(rows):
        y = top - 0.05 - dy * (i + 0.5)
        c.text((0.02, y), name, pos="right")
        for a, b, m, solid in marks:
            col = "dna" if m is None else "accent"
            if m is None:
                c.segment((X(a), y), (X(b), y), color=col, width=4.0)
                continue
            c.segment((X(a), y), (X(b), y), color=col, width=1.6)
            c.circle((X(m), y), 0.036, color=col, width=1.2, fill=col if solid else "white", n=30)
    y = top - 0.05 - dy * 8.5
    c.text((0.02, y), "more mud on land", pos="right")
    c.arrow((X(443), y), (X(361), y), color="ink", width=1.8)
