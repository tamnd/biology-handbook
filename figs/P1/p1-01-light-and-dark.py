"""P1, Chapter 1, fig:p1-01-light-and-dark (section 6). Two beans after 25 days, and their dry mass (boussingault1868)."""

from _p1_01 import HEART, LEAF, PALE, SOIL, YELLOW, bean_plant, blade, box, head, line, say, sh, w
from bhb.figlib import figure, tint

W, H = w(1), 3.55
G = 0.42
CM = 2.55 / 44                               # one centimetre of the plants on the page
GRAM = 1.95                                  # one gram of dry mass on the page
BARS = [("seed", 0.922, 0.405, 0.375), ("light", 1.293, 0.599, 0.532), ("dark", 0.566, 0.248, 0.198)]


@figure("p1-01-light-and-dark", size=(W, H), aspect="equal",
        alt="Left: two bean plants after 25 days. The one in the light is 22 centimetres high, green and leafy. The one in the dark is 44 centimetres long, thin and "
            "pale, with tiny folded leaves. Right: three stacked bars of dry mass in grams: the seed 0.92, the plant in the light 1.29 and the plant in the dark 0.57. "
            "Each bar is divided into carbon, oxygen, and the rest.")
def beans(c):
    c.view(0, W, 0, H)
    x0 = 0.42
    c.segment((x0, G), (x0, G + 47 * CM), color="ink", width=0.8)
    for h in (0, 22, 44):
        c.segment((x0 - 0.06, G + h * CM), (x0, G + h * CM), color="ink", width=0.8)
        say(c, x0 - 0.10, G + h * CM, str(h), pos="left")
    say(c, 0.04, H - 0.12, "height in cm", pos="right")
    box(c, 0.56, G - 0.12, 2.62, G, fill=SOIL, color=None)
    c.segment((0.56, G), (2.62, G), color="ink", width=1.0)
    bean_plant(c, 1.16, G, 20.2 * CM, leaves=3, size=0.30, pair=0.31, wide=0.62)
    # the pale plant: long thin stem, hanging tip, tiny folded leaves
    x = 2.22
    p = sh.spline([(x, G), (x + 0.05, G + 14 * CM), (x - 0.05, G + 29 * CM), (x + 0.02, G + 41 * CM), (x + 0.07, G + 44 * CM), (x + 0.13, G + 42.5 * CM)], 20)
    c.polygon(sh.tube(p, 0.042), fill=YELLOW, color="wall", width=0.7)
    for m in (1, -1):
        q = (x - 0.03 + m * 0.02, G + 27 * CM)
        line(c, q, (q[0] + m * 0.10, q[1] + 0.06), color="wall", width=1.0)
        blade(c, HEART, q[0] + m * 0.10, q[1] + 0.06, 0.15, 90 - m * 60, fill=YELLOW, edge="wall", veins=False, squash=0.55)
    blade(c, HEART, x + 0.13, G + 42.6 * CM, 0.12, -80, fill=YELLOW, edge="wall", veins=False, squash=0.55)
    say(c, 1.16, 0.16, "light")
    say(c, 2.22, 0.16, "dark")
    say(c, 3.02, H - 0.12, "dry mass in g", pos="right")
    for k, (name, whole, carbon, oxygen) in enumerate(BARS):
        x = 3.16 + 0.52 * k
        y = G
        parts = (carbon, oxygen, whole - carbon - oxygen)
        for part, fill in zip(parts, (tint("ink", 0.45), tint("water", 0.62), PALE), strict=True):
            box(c, x, y, x + 0.38, y + part * GRAM, fill=fill)
            y += part * GRAM
        head(c, x + 0.19, y + 0.12, f"{whole:.2f}")
        say(c, x + 0.19, 0.16, name)
    # the names of the parts stand beside the bar of the light, over the short bar of the dark
    x, y = 3.16 + 0.52 + 0.38, G
    for part, name in ((0.599, "carbon"), (0.532, "oxygen"), (0.162, "the rest")):
        m = y + part * GRAM / 2 if name != "carbon" else G + 0.599 * GRAM - 0.06
        y += part * GRAM
        if name == "carbon":
            continue
        c.segment((x, m), (x + 0.10, m), color="ink", width=0.6)
        say(c, x + 0.13, m, name, pos="right")
    m = G + 0.124 * GRAM
    c.segment((x + 0.52, m), (x + 0.60, m), color="ink", width=0.6)
    say(c, x + 0.62, m, "carbon", pos="right")
