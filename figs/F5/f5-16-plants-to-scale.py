"""F5, Chapter 16, fig:f5-16-plants-to-scale (02-rebuild-a-sunflower-of-1919.md). The mean sunflower of Reed and Holland
[reed1919] on seven days, to scale beside a person."""

from _f5_16 import CODE, heights, sunflower, w  # noqa: F401
from bhb.figlib import figure
from bhb.figlib.bio.bodies import person

W, H = w(1), 3.5
CM = 0.01            # inches for one centimetre
DAYS = (7, 21, 35, 49, 63, 77, 84)
GROUND = 0.42


@figure("f5-16-plants-to-scale", size=(W, H), aspect="equal",
        alt="Seven drawings of a sunflower side by side against a scale in centimetres, with a person of 170 centimetres"
            " at the left. The heights above the ink mark are 18 centimetres on day 7, 68 on day 21, 131 on day 35, 206"
            " on day 49, 247 on day 63, 254 on day 77 and 254.5 on day 84. The last three plants carry a flower head.")
def plants_to_scale(c):
    c.view(0, W, 0, H)
    known = dict(zip(*heights(), strict=True))
    c.path([(0.42, GROUND), (0.42, GROUND + 265 * CM)], color="ink", width=0.8, arrow="->")
    for v in range(0, 251, 50):
        c.segment((0.42, GROUND + v * CM), (0.375, GROUND + v * CM), color="ink", width=0.8)
        c.text((0.37, GROUND + v * CM), f"{v}", pos="left")
    c.text((0.05, 3.35), "cm above the ink mark", pos="right")
    c.segment((0.42, GROUND), (W, GROUND), color="muted", width=0.8)
    person(c, at=(0.92, GROUND), long=170 * CM, level=2)
    c.text((0.92, 0.27), "170 cm")
    for k, day in enumerate(DAYS):
        x = 1.6 + 0.56 * k
        sunflower(c, x, GROUND, known[day] * CM, head=0.13 if day >= 63 else 0.0)
        c.text((x, 0.27), "\\strut day")
        c.text((x, 0.1), f"{day}")
