"""C1, Chapter 11, fig:cadherins. Two joins that reach across a gap: the adherens junction, tied to actin, and the
desmosome, tied to keratin. One drawn unit is one nanometre, so the gaps are to scale. A drawing of our own.

Gaps [farquhar1963]: adherens 20 nm, desmosome 24 nm."""


import numpy as np

from _c1_kit import inches
from bhb.figlib import figure, tint
from bhb.figlib import physics as ph
from _c1_11 import ACTIN, CELL, KERATIN, REACH, box, cell, lead, loop, skin_v

CODE = "C1"

ADHERENS, DESMOSOME = 20, 24      # the gaps in nanometres [farquhar1963]
assert ADHERENS == 20 and DESMOSOME == 24


@figure("c1-11-cadherins", size=(4.8, 2.9), alt="Two panels. Left, an adherens junction: rod-shaped cadherins from two cells meet in the gap, and"
            " inside each cell a round catenin links the cadherin to a bundle of actin that runs beside the"
            " membrane. Right, a desmosome: desmoglein and desmocollin meet in the gap, which has a dense line in"
            " the middle, and inside each cell a dense plaque anchors a thick keratin cable that loops away into"
            " the cell.")
def cadherins(c):
    inches(c, 4.8, 2.9)
    s, y0, y1 = 0.022, 0.8, 2.0         # inches for one nanometre of the gap
    light = tint(REACH, 0.45)
    for m, gap, name in ((1.17, 20, "adherens junction"), (3.5, 24, "desmosome")):
        h = gap * s / 2
        c.text((m, 2.62), name, pos="center")
        for way in (-1, 1):
            box(c, m + way * h, y0, m + way * 0.98, y1, fill=CELL, color=None)
            skin_v(c, m + way * (h + 0.035), y0, y1)
        for k, y in enumerate(np.linspace(y0 + 0.2, y1 - 0.2, 5)):
            for way in (-1, 1):
                col = REACH if gap == 20 or (k + (way > 0)) % 2 else light
                c.segment((m + way * (h + 0.1), y), (m + way * 0.012, y), color=col, width=2.2)
                if gap == 20:
                    c.circle((m + way * (h + 0.14), y), 0.048, fill=tint(REACH, 0.65), color=REACH, width=0.8)
        for way in (-1, 1):
            if gap == 20:
                for u in (0.215, 0.255, 0.295, 0.335):
                    c.segment((m + way * (h + u), y0 + 0.04), (m + way * (h + u), y1 - 0.04), color=ACTIN, width=1.4)
            else:
                box(c, min(m + way * (h + 0.09), m + way * (h + 0.17)), y0 + 0.1, max(m + way * (h + 0.09), m + way * (h + 0.17)), y1 - 0.1,
                    fill=KERATIN, color=None)
                for y in (1.17, 1.63):
                    loop(c, (m + way * (h + 0.16), y), way, 0.5, 0.36, width=2.2)
        c.arrow((m - h, 0.68), (m + h, 0.68), color="accent", width=1.0, both=True)
        c.text((m, 0.65), f"{gap} nm", pos="below", color="accent", gap=1.5)
    c.segment((3.5, y0 + 0.08), (3.5, y1 - 0.08), color="ink", width=1.3, dash="dotted")
    lead(c, (0.45, 2.18), (0.66, 1.85))
    c.text((0.42, 2.18), "actin", pos="above", color=ACTIN, gap=1)
    lead(c, (1.17, 2.18), (1.1, 1.81))
    c.text((1.17, 2.18), "cadherin", pos="above", color=REACH, gap=1)
    lead(c, (1.95, 2.18), (1.54, 1.83))
    c.text((1.95, 2.18), "catenin", pos="above", color=REACH, gap=1)
    lead(c, (2.75, 2.18), (2.8, 1.77))
    c.text((2.75, 2.18), "keratin", pos="above", color=KERATIN, gap=1)
    lead(c, (3.5, 2.18), (3.5, 1.93))
    c.text((3.5, 2.18), "dense line", pos="above", gap=1)
    lead(c, (4.25, 2.18), (3.9, 1.86))
    c.text((4.25, 2.18), "plaque", pos="above", color=KERATIN, gap=1)
    lead(c, (2.9, 0.42), (3.32, 0.99))
    c.text((2.86, 0.42), "desmoglein", pos="below", color=REACH, gap=1)
    lead(c, (4.12, 0.42), (3.68, 0.99))
    c.text((4.16, 0.42), "desmocollin", pos="below", color=REACH, gap=1)
