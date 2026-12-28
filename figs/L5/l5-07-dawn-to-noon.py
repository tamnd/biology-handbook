"""L5, Chapter 7, fig:l5-07-dawn-to-noon (06-ten-minutes.md). Singing birds counted at 36 places round Saint-Nazaire on 9 May
2022, one minute in each ten (Godet et al. 2023, a preprint, Figure 2A, CC BY 4.0). The heights were read from the
published figure, so each may be wrong by about 3. Sunrise at 06:41."""

from _l5_07 import SOFT, w
from bhb.figlib import figure

COUNTS = [37, 70, 120, 174, 222, 243, 247, 267, 261, 232, 209, 216, 229, 206, 194, 213, 198, 203, 170, 185, 160, 178, 166, 193, 172, 183, 168, 183,
          178, 196, 184, 175, 146, 174, 154, 173, 157, 173, 156, 171, 147]
START = 5 + 21 / 60
SUNRISE = 6 + 41 / 60


@figure("l5-07-dawn-to-noon", size=(w(1), 2.45), aspect="auto",
        alt="Bars for the number of singing birds from 5:20 to noon. The bars climb steeply from 37 to 267 at 6:31, ten"
            " minutes before the dashed line of sunrise, and then fall slowly to 147 at noon. The highest bar and the last"
            " bar are red.")
def dawn(c):
    c.view(4.45, 12.6, -46, 325)
    c.axes(5, 12.2, 0, 300, "", "", xticks=[5, 6, 7, 8, 9, 10, 11, 12], yticks=[100, 200, 300], origin=(5, 0), over=0.0,
           xticklabels=[f"{h}{{:}}00" for h in range(5, 13)])
    top = max(COUNTS)
    assert top == 267 and COUNTS.index(top) == 7 and len(COUNTS) == 41
    for k, n in enumerate(COUNTS):
        t = START + k / 6
        c.polygon([(t - 0.062, 0), (t + 0.062, 0), (t + 0.062, n), (t - 0.062, n)], fill="accent" if k in (7, 40) else SOFT, color=None)
    c.segment((SUNRISE, 0), (SUNRISE, 300), color="ink", width=0.9, dash="dashed")
    c.text((SUNRISE + 0.08, 296), r"\strut sunrise", pos="right")
    c.text((START + 7 / 6 - 0.12, 284), r"\strut 267", pos="left", color="accent")
    c.text((12.02, 192), r"\strut 147", color="accent")
    c.text((9.75, 262), r"\strut birds that sing, in one minute at 36 places", color="mutedtext")
