"""C1, Chapter 13, fig:attach-pull. One chromosome caught by the spindle, in three panels. First, probe fibres from
both poles grow and shrink near it with nothing caught. Then each sister is caught by a fibre from a different pole and
the chromosome is pulled taut. Then the glue at the centromere is cut and the two single rods slide to opposite poles.
This is why the sisters part to opposite ends. A drawing of our own, schematic, not to scale."""

import math

from _c1_kit import inches
from bhb.figlib import figure, tint
from _c1_13 import CHROMO, POLE, SPINDLE, fibre, pair, pole, vee


CODE = "C1"

LP, RP = (-1.7, 0), (1.7, 0)


@figure("c1-13-attach-pull", size=(4.54, 1.5), alt="Three panels of one chromosome, a joined X. Panel 1: ragged probe fibres from the left and right poles "
            "reach near it but none has caught it, with a question mark above. Panel 2: the left sister is caught by a "
            "fibre from the left pole and the right sister by a fibre from the right pole, and the chromosome is "
            "pulled taut between them. Panel 3: the glue at the centromere is cut and the two single rods slide along "
            "the fibres toward opposite poles.")
def attach_pull(c):
    inches(c, 4.54, 1.5)
    y = 0.78
    for k, words in enumerate(("fibres probe", "caught, under tension", "the sisters part")):
        x = 0.72 + 1.49 * k
        left, right = (x - 0.6, y), (x + 0.6, y)
        if k == 0:
            for s, p in ((-1, left), (1, right)):
                for a, q in ((58, 0.42), (28, 0.36), (2, 0.36), (-24, 0.42), (-52, 0.36)):
                    q *= 1 if s < 0 else 0.86
                    c.arrow(p, (p[0] - s * q * math.cos(math.radians(a * -s)), y + q * math.sin(math.radians(a * -s))), color=SPINDLE, width=0.7, both=False)
            pair(c, (x, y), 0.46, 12, CHROMO, 0.07, plate=True, open=0.05)
            c.text((x, y + 0.42), "?", pos="center")
        elif k == 1:
            for s, p in ((-1, left), (1, right)):
                for e in (-0.02, 0.02):
                    fibre(c, (p[0], y + e), (x + s * 0.12, y + e))
            pair(c, (x, y), 0.46, 0, CHROMO, 0.07, part=0.035, plate=True, open=0.05)
        else:
            for s, p in ((-1, left), (1, right)):
                for e in (-0.02, 0.02):
                    fibre(c, (p[0], y + e), (x + s * 0.3, y + e))
                vee(c, (x + s * 0.27, y), 0.46, s, CHROMO, 0.07, plate=True)
                c.arrow((x + s * 0.12, y + 0.34), (x + s * 0.42, y + 0.34), color="ink")
        for p in (left, right):
            c.circle(p, 0.06, color=POLE, width=1.0, fill=tint(POLE, 0.35))
        c.text((x - 0.62, 1.3), str(k + 1), pos="center", color="accent")
        c.text((x, 0.14), words, pos="center")
