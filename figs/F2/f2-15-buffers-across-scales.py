"""F2, Chapter 15, fig:buffers-across-scales. Each body buffer sits near the pH it has to hold."""

from _f2_15 import CODE, w  # noqa: F401
from bhb.figlib import figure

# weak acids and their pKa (Flowers OpenStax 2e; carbonic as the apparent pKa of the blood pair)
BUFFERS = [
    (4.76, r"\text{acetic acid}"),
    (6.1, r"\text{carbonic acid}"),
    (7.2, r"\mathrm{H_2PO_4^-}"),
    (9.25, r"\mathrm{NH_4^+}"),
]
# a body window, its pH, and the pKa of the buffer drawn beside it
WINDOWS = [
    (2.0, "the stomach", 4.76),
    (7.2, "inside a cell", 7.2),
    (7.4, "the blood", 6.1),
]
SCALE_X = 4.3


@figure("f2-15-buffers-across-scales", size=(w(1), 3.2), aspect="auto",
        alt="A vertical pH scale from 1 at the bottom to 11 at the top. On the left, four weak acids are marked at"
            " their pKa values: acetic acid at 4.76, the carbonic acid pair at 6.1, the dihydrogenphosphate ion at"
            " 7.2, and the ammonium ion at 9.25. On the right, three windows of body pH are shaded: the stomach near"
            " pH 2, the inside of a cell near pH 7.2 beside the phosphate mark, and the blood near pH 7.4 beside the"
            " carbonic acid mark. Lines join each body window to the buffer whose pKa is closest. A note reads each"
            " buffer sits near the pH it holds.")
def buffers_across_scales(c):
    # the vertical pH scale
    c.path([(SCALE_X, 1), (SCALE_X, 11)], color="ink", width=1.0, arrow="->")
    c.label((SCALE_X, 11), r"\mathrm{pH}", pos="above", size="footnotesize", color="ink")
    for p in range(1, 11):
        c.path([(SCALE_X - 0.08, p), (SCALE_X + 0.08, p)], color="ink", width=0.7)
        c.text((SCALE_X - 0.15, p), f"{p}", pos="left", size="scriptsize", color="mutedtext")
    # the buffers, on the left at their pKa
    for pka, name in BUFFERS:
        c.point((SCALE_X - 0.08, pka), color="accent", r=2.4)
        c.label((SCALE_X - 0.7, pka), name, pos="left", size="scriptsize", color="accent")
        c.text((SCALE_X - 0.7, pka - 0.3), f"pKa {pka}", pos="below left", size="scriptsize", color="mutedtext")
    # the body windows, on the right, joined to the nearest buffer
    for ph, name, pka in WINDOWS:
        c.region([(SCALE_X + 0.6, ph - 0.18), (SCALE_X + 2.6, ph - 0.18),
                  (SCALE_X + 2.6, ph + 0.18), (SCALE_X + 0.6, ph + 0.18)], color="muted", k=0.4)
        c.text((SCALE_X + 1.6, ph), name, pos="center", size="scriptsize", color="ink")
        c.helper((SCALE_X - 0.08, pka), (SCALE_X + 0.6, ph))
    c.text((SCALE_X + 1.6, 10.3), "each buffer sits near the pH it holds", pos="center", size="footnotesize",
           color="mutedtext")
