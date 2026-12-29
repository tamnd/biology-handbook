"""F11, Chapter 9, fig:f11-09-summary. Six cases: the good that was sought, and who was not asked or said no."""

from _f11_09 import CODE, box, inch, w, words  # noqa: F401
from bhb.figlib import figure, tint

ROWS = [
    (("papaya,", "Hawaii, 1998"), "a harvest saved", ("buyers in Japan",)),
    (("seed, two courts,", "2004 and 2013"), "pay for new kinds", ("farmers who", "keep seed")),
    (("golden rice,", "Hunan, 2008"), "sight for children", ("their parents",)),
    (("calves without", "horns, 2017"), "an end to a pain", ("no calf can", "be asked")),
    (("mosquitoes, Burkina", "Faso, 2019 to 2025"), "less malaria", ("five people,", "later the state")),
    (("white wolves, 2025",), "a lost species", ("specialists of", "the IUCN")),
]
X = (0.08, 1.85, 3.65)
STEP = 0.43


@figure("f11-09-summary", size=(w(1), 3.1), aspect="equal",
        alt="A table with six rows and three columns. The columns are headed: the case, the good that was sought, who was not "
            "asked, or said no. Papaya, Hawaii, 1998: a harvest saved; buyers in Japan. Seed, two courts, 2004 and 2013: pay "
            "for new kinds; farmers who keep seed. Golden rice, Hunan, 2008: sight for children; their parents. Calves "
            "without horns, 2017: an end to a pain; no calf can be asked. Mosquitoes, Burkina Faso, 2019 to 2025: less "
            "malaria; five people, later the state. White wolves, 2025: a lost species; specialists of the IUCN.")
def summary(c):
    inch(c)
    top = len(ROWS) * STEP
    box(c, 0, top, 5.29, top + 0.42, fill=tint("ink", 0.9), width=1.0)
    for x, head in zip(X, (("the case",), ("the good", "that was sought"), ("who was not asked,", "or said no"))):
        words(c, x, top + 0.21 + 0.085 * (len(head) - 1), head, step=0.17)
    for k, (case, good, who) in enumerate(ROWS):
        y = top - STEP * (k + 0.5)
        box(c, 0, y - STEP / 2, 5.29, y + STEP / 2, color="muted", width=0.7)
        words(c, X[0], y + 0.085 * (len(case) - 1), case, step=0.17)
        words(c, X[1], y, good)
        words(c, X[2], y + 0.085 * (len(who) - 1), who, color="accent", step=0.17)
