"""F12, Chapter 5, fig:f12-05-chapter-map (index.md). A potted plant cut open; each of the six numbers is a section of the chapter."""

from _f12_05 import basil, cut_pot, lead, light, roots, say, soil, w

from bhb.figlib import figure

W, H = w(1), 3.0
Y, HIGH, BASE, TOP = 0.12, 0.98, 0.94, 1.22


@figure("f12-05-chapter-map", size=(W, H), aspect="equal",
        alt="A potted plant cut open, with six numbered labels round it: 1 from air, 2 light, 3 bending, 4 water and air, 5 minerals, 6 the air of the room.")
def draw(c):
    c.view(0, W, 0, H)
    x, rim = 2.72, Y + HIGH
    level = rim - 0.08
    soil(c, x, Y + 0.05, BASE, BASE + (TOP - BASE) * 0.92, level - Y - 0.05, 6, coat=0.014, r=(0.04, 0.075), gap=0.036)
    roots(c, x, level - 0.02, 0.90, 0.76, 7, n=5, width=2.4)
    cut_pot(c, x, Y, TOP, BASE, HIGH, wall=0.06, fill=None)
    basil(c, [(x, level - 0.05), (x + 0.03, level + 0.5), (x - 0.06, level + 0.98), (x - 0.34, level + 1.38), (x - 0.56, level + 1.56)], s=0.46, pairs=5, start=0.26)
    light(c, 0.98, 2.30, n=3, gap=0.26, length=0.62, tilt=-0.08)
    say(c, 0.88, 2.00, "2  light", pos="left", gap=0)
    say(c, 0.98, 2.84, "3  bending", pos="center")
    lead(c, (1.44, 2.80), (x - 0.60, level + 1.64))
    right = 3.86
    say(c, right, 2.62, "6  the air of the room", pos="right", gap=0)
    say(c, right, 1.50, "1  from air", pos="right", gap=0)
    c.path([(right - 0.10, 1.50), (x + 0.53, 1.50)], color="ink", width=1.8, arrow="->")
    say(c, right, 0.92, "4  water and air", pos="right", gap=0)
    lead(c, (right - 0.06, 0.92), (x + 0.49, 0.80))
    say(c, right, 0.42, "5  minerals", pos="right", gap=0)
    lead(c, (right - 0.06, 0.42), (x + 0.38, 0.45))
