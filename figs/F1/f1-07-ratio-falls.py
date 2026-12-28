"""F1, Chapter 7, fig:ratio-falls. The surface-to-volume ratio against the width of a body, both axes by powers of
ten. The line S/V = 6/L falls one decade for every decade across. A bacterium, a human cell and a whole person sit on
it, a million apart from end to end.
"""

from _f1_07 import CODE, log_pos, w  # noqa: F401
from bhb.figlib import figure, tint

LO_X, HI_X = 1e-6, 1e1      # width of a body, in metres
LO_Y, HI_Y = 1e0, 1e7       # surface-to-volume ratio, in per metre
PX0, PX1 = 1.5, 10.6
PY0, PY1 = 0.9, 6.1


def px(value):
    return log_pos(value, LO_X, HI_X, PX0, PX1)


def py(value):
    return log_pos(value, LO_Y, HI_Y, PY0, PY1)


@figure("f1-07-ratio-falls", size=(w(0.85), 3.2), aspect="auto",
        alt="A chart with powers of ten on both axes. Across the bottom, the width of a body from one micrometre to"
            " ten metres. Up the side, the surface-to-volume ratio in units of one over metre, from one to ten"
            " million. A straight line falls from top left to bottom right, from about six million at one micrometre"
            " down to a few at a metre. Three points sit on the line: a bacterium at one micrometre with a ratio near"
            " six million, a human cell at twenty micrometres with a ratio near three hundred thousand, and a whole"
            " person at one metre with a ratio near six. Each step along an axis is a factor of ten, and the line"
            " falls one step for every step across, showing the ratio falls as one over the length.")
def ratio_falls(c):
    # axes
    c.segment((PX0, PY0), (PX1 + 0.3, PY0), color="muted", width=1.0, arrow="->")
    c.segment((PX0, PY0), (PX0, PY1 + 0.3), color="muted", width=1.0, arrow="->")

    # x ticks, powers of ten in metres
    xlabels = {1e-6: r"1\,\mu\mathrm{m}", 1e-3: r"1\,\mathrm{mm}", 1e0: r"1\,\mathrm{m}"}
    v = 1e-6
    while v <= 1e1 * 1.0001:
        x = px(v)
        c.segment((x, PY0 - 0.08), (x, PY0 + 0.08), color="muted", width=0.7)
        if v in xlabels:
            c.label((x, PY0 - 0.16), xlabels[v], pos="below", size="footnotesize", color="mutedtext")
        v *= 10
    c.text((PX1 + 0.3, PY0 - 0.85), "width of a body", pos="left", size="footnotesize", color="mutedtext")

    # y ticks, powers of ten in per metre
    for p in range(0, 8):
        yv = 10.0 ** p
        y = py(yv)
        c.segment((PX0 - 0.08, y), (PX0 + 0.08, y), color="muted", width=0.7)
        c.label((PX0 - 0.14, y), rf"10^{{{p}}}", pos="left", size="footnotesize", color="mutedtext")
    c.label((PX0 + 0.12, PY1 + 0.42), r"S/V \ / \ \mathrm{m}^{-1}", pos="right", size="footnotesize",
            color="mutedtext")

    # the falling line S/V = 6/L, from (1e-6, 6e6) to (6, 1)
    c.segment((px(1e-6), py(6e6)), (px(6.0), py(1.0)), color="accent", width=1.4)
    c.label((px(5e-3) + 0.1, py(1.2e3) + 0.1), r"S/V = 6/L", pos="right", size="footnotesize", color="accent")

    # three bodies on the line
    pts = [(1e-6, 6e6, "bacterium"), (2e-5, 3e5, "human cell"), (1e0, 6e0, "a person")]
    for lx, ly, name in pts:
        c.point((px(lx), py(ly)), color="ink", r=2.4)
        c.text((px(lx) + 0.12, py(ly) + 0.18), name, pos="right", size="footnotesize", color="ink")
