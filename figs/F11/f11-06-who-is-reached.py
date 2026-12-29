"""F11, Chapter 6, fig:who-is-reached. One hundred births with sickle cell disease as one hundred circles, and the size
of the treatment programme in England beside them."""

from _f11_06 import CODE, w, words  # noqa: F401
from bhb.figlib import figure, tint

FILL = tint("series1", 0.35)


@figure("f11-06-who-is-reached", size=(w(1), 2.45), aspect="equal",
        alt="A square of 100 small circles. 79 are filled: born in sub-Saharan Africa. 21 are empty: born in "
            "all other parts of the world. Beside it stand the numbers: 515,000 births in 2021, about 405,000 "
            "in sub-Saharan Africa, and the treatment in England, about 50 people a year.")
def who_is_reached(c):
    for k in range(100):
        row, col = divmod(k, 10)
        c.circle((0.14 + 0.225 * col, 2.27 - 0.225 * row), 0.085, color="ink", width=0.8, fill=FILL if k < 79 else "white")
    x = 2.65
    for y, fill, head, line in ((2.2, FILL, "79 of 100", "born in sub-Saharan Africa"),
                                (1.72, "white", "21 of 100", "born in all other parts of the world")):
        c.circle((x, y), 0.085, color="ink", width=0.8, fill=fill)
        words(c, x + 0.12, y, (head, line))
    c.segment((x - 0.08, 1.33), (5.27, 1.33), color="muted", width=0.8)
    words(c, x - 0.12, 1.14, ("births in 2021: 515,000", "in sub-Saharan Africa: about 405,000"))
    c.segment((x - 0.08, 0.77), (5.27, 0.77), color="muted", width=0.8)
    words(c, x - 0.12, 0.57, ("the treatment in England:", "about 50 people a year"))
