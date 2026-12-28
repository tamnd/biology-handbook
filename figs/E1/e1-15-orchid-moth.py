"""E1, Chapter 15, fig:e1-15-orchid-moth (05-flowers-and-long-tongues.md). The orchid of Darwin and the predicted moth on one
scale. The spur is 11.5 inches with nectar in the lowest 1.5 inches, ref darwin1862; the mean tongues of males and females
are from Minet and others 2021, ref minet2021. The bodies are not exact."""

import numpy as np

from _e1_15 import BELLY, CODE, moth, orchid, w  # noqa: F401
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(0.95), 3.55
K = 0.085                      # inches on paper for one centimetre
SPUR, NECTAR, MALE, FEMALE = 29.2, 3.8, 20.65, 21.97
TOP = 2.68                     # the height of the mouth of the flower and of the moth


def ruler(c, x, y0, y1, words, pos):
    for y in (y0, y1):
        c.segment((x - 0.05, y), (x + 0.05, y), color="ink", width=0.8)
    c.path([(x, y0), (x, y1)], color="ink", width=0.8, arrow="<->")
    c.text((x, 0.5 * (y0 + y1)), words, pos=pos, gap=4)


@figure("e1-15-orchid-moth", size=(W, H), aspect="equal",
        alt="A white star-shaped orchid with a spur 29 centimetres long, nectar in its lowest 4 centimetres. Beside it a hawk moth"
            " with its tongue stretched down 25 centimetres. Two bars show mean tongues of 21 and 22 centimetres.")
def orchid_moth(c):
    c.view(0, W, 0, H)
    x = 1.18
    line = orchid(c, x, TOP, 0.62, SPUR * K, width=0.075)
    low = line[line[:, 1] < TOP - (SPUR - NECTAR) * K]
    low = np.vstack([[np.interp(TOP - (SPUR - NECTAR) * K, line[::-1, 1], line[::-1, 0]), TOP - (SPUR - NECTAR) * K], low])
    c.polygon(sh.tube(low, 0.045, taper=0.2), fill=tint(BELLY, 0.1), color=None)
    ruler(c, 0.4, TOP - SPUR * K, TOP, "", "right")
    c.text((0.43, 1.1), "29 cm", pos="right", gap=2)
    c.text((1.35, 0.36), "nectar", pos="right")
    c.segment((1.36, 0.36), (1.21, 0.36), color="muted", width=0.6)
    c.text((1.24, 1.1), "spur", pos="right")
    m = 2.35
    moth(c, m, TOP, 0.48)
    u = np.linspace(0, 1, 30)
    c.path(np.stack([m - 0.05 * np.sin(np.pi * u), TOP - 25.4 * K * u], axis=1), color="accent", width=1.6)
    ruler(c, m + 0.2, TOP - 25.4 * K, TOP - 0.12, "tongue, 25 cm", "right")
    for bx, v, words, n in ((4.1, MALE, "males", "21 cm"), (4.6, FEMALE, "females", "22 cm")):
        c.polygon([(bx - 0.08, TOP - v * K), (bx + 0.08, TOP - v * K), (bx + 0.08, TOP), (bx - 0.08, TOP)], fill=tint("accent", 0.6),
                  color="ink", width=0.7)
        c.text((bx, TOP - v * K), "\\strut " + n, pos="below", gap=2)
        c.text((bx, TOP - v * K - 0.17), "\\strut " + words, pos="below", gap=2)
    c.text((4.3, 0.25), "mean tongues")
