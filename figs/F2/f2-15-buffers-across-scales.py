"""F2, Chapter 15, fig:buffers-across-scales. Each body buffer sits near the pH it has to hold."""

from _f2_14 import acid_colour
from _f2_15 import CODE, w
from bhb.figlib import figure, tint

STEP, WIDE = 0.27, 0.16          # inches for one unit of pH, and half the width of the scale
BUFFERS = [(4.76, "acetic acid"), (6.1, "the carbonic acid pair"), (7.2, "dihydrogenphosphate ion"), (9.25, "ammonium ion")]
WINDOWS = [(2, 2, "the stomach", None), (7.2, 6.95, "inside a cell", None), (7.4, 7.95, "the blood", 6.1)]


@figure("f2-15-buffers-across-scales", size=(w(1), 3.3),
        alt="A vertical pH scale from 1 at the bottom to 11 at the top. On the left, four weak acids are marked at"
            " their pKa values: acetic acid at 4.76, the carbonic acid pair at 6.1, the dihydrogenphosphate ion at"
            " 7.2, and the ammonium ion at 9.25. On the right, three windows of body pH are marked: the stomach near"
            " pH 2, the inside of a cell near pH 7.2 beside the phosphate mark, and the blood near pH 7.4. A dashed"
            " line joins the blood to the carbonic acid pair that holds it, a little more than one step lower. A note"
            " reads a closed buffer sits near the pH it holds.")
def buffers_across_scales(c):
    for i in range(50):
        a = 1 + i / 5
        c.polygon([(-WIDE, a * STEP), (WIDE, a * STEP), (WIDE, min(a + 0.22, 11) * STEP), (-WIDE, min(a + 0.22, 11) * STEP)],
                  fill=acid_colour(a + 0.1), color=None)
    c.polygon([(-WIDE, STEP), (WIDE, STEP), (WIDE, 11 * STEP), (-WIDE, 11 * STEP)], width=1.0)
    c.label((0, 11 * STEP + 0.03), r"\mathrm{pH}", pos="above")
    for ph in range(1, 12):
        c.tick((WIDE, ph * STEP), (-1, 0), length=3.0)
        c.tick((-WIDE, ph * STEP), (1, 0), length=3.0)
        if 1 < ph < 11:
            c.text((0, ph * STEP), str(ph))
    for pka, name in BUFFERS:
        c.segment((-WIDE, pka * STEP), (-0.42, pka * STEP), color="accent", width=1.6)
        c.point((-WIDE, pka * STEP), color="accent", r=2.4)
        c.text((-0.46, pka * STEP), name, pos="left")
        c.label((-0.46, pka * STEP - 0.16), rf"\mathrm{{p}}K_\mathrm{{a}}={pka}", pos="left", color="accent")
    for ph, high, name, pka in WINDOWS:
        y = high * STEP
        c.rounded_rect(0.95, y - 0.115, 2.25, y + 0.115, 0.05, fill=tint("energy", 0.75), width=0.9)
        c.text((1.6, y), f"{name}: {ph:g}")
        c.path([(WIDE, ph * STEP), (0.3, ph * STEP), (0.85, y), (0.95, y)], width=0.9)
        c.point((WIDE, ph * STEP), color="ink", r=2.2)
        if pka:         # the line from the window back to the pKa of its buffer
            c.path([(2.25, y), (2.45, y), (2.45, pka * STEP), (WIDE, pka * STEP)], color="accent", width=1.1, dash="dashed")
            c.point((WIDE, pka * STEP), color="accent", r=2.4)
    c.text((1.45, 10.3 * STEP), "a closed buffer sits near the pH it holds", pos="center", color="accent")
