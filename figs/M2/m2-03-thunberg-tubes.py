"""M2, Chapter 3, fig:m2-03-thunberg-tubes. Four tubes without air, and what is in each."""

from _m2_03 import BLUE, CLEAR, inch, lines, tube
from bhb.figlib import BACK, figure, tint

XS = (1.55, 2.60, 3.65, 4.70)
RAW, BOILED = tint("series5", 0.45), tint("ink", 0.55)
ROWS = [("washed muscle", ("+", "+", "-", "boiled")), ("succinate", ("+", "-", "+", "+"))]


@figure("m2-03-thunberg-tubes", size=(5.29, 2.85),
        alt="Four closed glass tubes with methylene blue and no air. Washed muscle with succinate is colourless. Washed"
            " muscle with water, succinate without muscle, and boiled muscle with succinate are blue.")
def draw(c):
    inch(c)
    c.rounded_rect(1.12, 0.62, 5.16, 1.38, 0.05, fill=tint("water", 0.88), color="muted", width=1.0, layer=BACK)
    lines(c, (0.0, 1.00), "water bath|35 °C", pos="right", align="left", gap=0)
    for i, x in enumerate(XS):
        tube(c, x, 0.72, CLEAR if i == 0 else BLUE, bits=(RAW, RAW, None, BOILED)[i], h=1.25)
        c.text((x, 2.22), "colourless" if i == 0 else "blue", pos="center", color="ink" if i == 0 else "series1")
    c.text((0.0, 2.22), "the dye", pos="right", gap=0)
    for (name, marks), y in zip(ROWS, (0.36, 0.08)):
        c.text((0.0, y), name, pos="right", gap=0)
        for x, s in zip(XS, marks):
            if s in "+-":
                c.label((x, y), s, pos="center")
            else:
                c.text((x, y), s, pos="center")
    c.path([(0.0, 0.22), (5.16, 0.22)], color="light", width=0.6)
