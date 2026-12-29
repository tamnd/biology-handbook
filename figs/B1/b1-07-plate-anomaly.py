"""B1, Chapter 7, fig:b1-07-plate-anomaly (section 5). Eight waters of Razumov (1932), each counted on plates and under the microscope."""

from _b1_07 import Scale, frame, say, w
from bhb.figlib import figure

W, H = w(1), 3.45
ROWS = (("sewage, raw", 3_400_000, 307_000_000, "90"), ("sewage, treated", 280_000, 140_000_000, "500"), ("River Ural, Navruzova", 2_700, 199_000, "74"),
        ("pond, Magnitogorsk", 3_100, 1_018_000, "330"), ("River Ural, second hill", 190, 590_000, "3,100"), ("Lake Seliger", 193, 1_162_000, "6,000"),
        ("Lake Mauzly", 13, 256_000, "20,000"), ("Lake Sabakty", 25, 801_000, "32,000"))


@figure("b1-07-plate-anomaly", size=(W, H), aspect="equal",
        alt="Eight horizontal rows on a scale in powers of ten, from 1 to 1,000 million bacteria in a millilitre. Each row has an open dot for the count on "
            "plates at the left, a filled dot for the count under the microscope at the right, and a line between them. The cells for each colony are "
            "written at the right end. Sewage, raw 90; sewage, treated 500; River Ural at Navruzova 74; pond in Magnitogorsk 330; River Ural at the second "
            "hill 3,100; Lake Seliger 6,000; Lake Mauzly 20,000; Lake Sabakty 32,000.")
def plate_anomaly(c):
    c.view(0, W, 0, H)
    top, step, floor = 2.76, 0.285, 0.52
    sx, sy = Scale(1, 1e9, 1.78, 4.52, log=True), Scale(0, 1, floor, top + 0.16)
    for k in range(1, 10):
        c.segment((sx(10 ** k), floor), (sx(10 ** k), top + 0.16), color="light", width=0.6)
    for k, (name, plate, scope, ratio) in enumerate(ROWS):
        y = top - step * k
        assert abs(scope / plate / float(ratio.replace(",", "")) - 1) < 0.03, name
        say(c, 1.70, y, name, pos="left")
        c.segment((sx(plate), y), (sx(scope), y), color="muted", width=1.6)
        c.circle((sx(plate), y), 0.055, fill="white", color="accent", width=1.5)
        c.circle((sx(scope), y), 0.055, fill="accent", color="accent", width=1.0)
        say(c, 5.22, y, ratio, pos="left")
    frame(c, sx, sy, [(10 ** k, f"$10^{{{k}}}$") for k in range(0, 10)], [])
    say(c, (sx.p0 + sx.p1) / 2, 0.14, "bacteria in a millilitre, each step ten times more")
    c.circle((0.62, H - 0.12), 0.055, fill="white", color="accent", width=1.5)
    say(c, 0.72, H - 0.12, "colonies on a plate", pos="right")
    c.circle((2.12, H - 0.12), 0.055, fill="accent", color="accent", width=1.0)
    say(c, 2.22, H - 0.12, "cells in the microscope", pos="right")
    say(c, 5.22, H - 0.12, "cells for", pos="left")
    say(c, 5.22, H - 0.28, "one colony", pos="left")
