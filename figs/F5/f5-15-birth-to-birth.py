"""F5, Chapter 15, fig:f5-15-birth-to-birth (01-rods-that-divide-in-a-channel.md). One generation of a rod at the closed
end of a channel. The lengths are in proportion to the means at 37 degrees Celsius: 2.11 um at birth, 4.55 at division,
and a share of 0.464 for the followed daughter. Our own drawing."""

from _f5_15 import BIRTH, CODE, RULER, SHARE, channel, half, rod, w, words  # noqa: F401
from bhb.figlib import figure

PANELS = 4           # one panel for each step of mech:f5-15-birth-to-birth
HIGH = 2.5
UM = 0.38            # inches for one micrometre


@figure("f5-15-birth-to-birth", size=(w(1), HIGH), panels=PANELS, cols=4,
        alt="Four panels of a channel with its closed end below: a short rod, a longer rod, a rod more than twice as"
            " long with a pinch in the middle, and two short rods of which the lower one is the next birth.")
def strip(cs):
    for c, (parts, name, mark) in zip(cs, (((BIRTH,), "birth", "$L_b$"), ((3.1,), "growth", ""),
                                           ((RULER,), "division", "$L_d$"),
                                           ((SHARE * RULER, (1 - SHARE) * RULER), "next birth", "$L_b$"))):
        half(c, HIGH, cols=4)
        x, r, y0 = 0.42, 0.15, 0.12
        channel(c, x, y0, 2.08, r + 0.015)
        y = y0 + 0.02
        for k, long in enumerate(parts):
            y1 = y + UM * long
            rod(c, x, y, y1 - (0.02 if len(parts) > 1 else 0), r, pinch=name == "division",
                fill="muted" if k == 0 else None)
            if k == 0 and mark:
                c.segment((x + 0.34, y), (x + 0.34, y1), color="accent", width=0.9, arrow="<->")
                words(c, x + 0.42, (y + y1) / 2, mark, pos="right", color="accent")
            y = y1
        c.caption = name
