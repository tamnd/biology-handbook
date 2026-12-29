"""A2, Chapter 9, fig:a2-09-cells-to-scale (section 1). A red cell from its face and cut through, a platelet and a neutrophil at one scale (micrometres)."""

from _a2_09 import RED, RIM, say, w
from bhb.figlib import bio, figure
from bhb.figlib.bio import shape as sh
from bhb.figlib.bio.tissues import _biconcave

W, H = w(1), 2.45
U = 44.0 / W                      # micrometres in an inch


@figure("a2-09-cells-to-scale", size=(W, H), aspect="equal",
        alt="Four pieces of blood at one scale above a scale bar of 10 micrometres. A red blood cell from its face, round with a pale middle, 7.7 micrometres wide. The "
            "same cell cut through the middle: 2.8 micrometres thick at the rim and 1.4 in the middle. A platelet, about 3 micrometres wide. A white blood cell of the "
            "kind called neutrophil, about 8.4 micrometres wide, with a nucleus of several lobes.")
def cells(c):
    c.view(0, 44, 0, H * U)
    y = 13.2
    bio.red_cell(c, (5.6, y), seed=2)
    c.polygon(sh.place(_biconcave(7.7, 2.84, 1.44 / 2.84), (17.6, y), 0), fill=RED, color=RIM, width=1.0)
    bio.platelet(c, (27.6, y), seed=1)
    bio.white_cell(c, (37.6, y), seed=3, kind="neutrophil")
    c.path([(17.6, y + 0.9), (17.6, y + 3.0)], color="ink", width=0.6)
    say(c, 17.6, y + 4.0, r"1.4 \textmu m")
    c.path([(20.45, y + 1.5), (21.4, y + 3.0)], color="ink", width=0.6)
    say(c, 22.3, y + 4.0, r"2.8 \textmu m")
    for x, one, two in ((5.6, "red cell, face", r"7.7 \textmu m"), (17.6, "red cell, cut", r"7.7 \textmu m"), (27.6, "platelet", r"about 3 \textmu m"), (37.6, "neutrophil", r"about 8.4 \textmu m")):
        say(c, x, y - 5.8, one)
        say(c, x, y - 7.3, two)
    bio.scale_bar(c, (17.0, 3.2), 10)
