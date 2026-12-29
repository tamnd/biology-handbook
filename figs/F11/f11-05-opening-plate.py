"""F11, Chapter 5, fig:opening-plate. A list of invented people without names, before and after a paper of 2013."""

from _f11_05 import CODE, bars, box, door, mid, w, words  # noqa: F401
from bhb.figlib import figure, tint

AGES = (41, 67, 23, 58, 35)
GENOMES = ("1101001011", "0110110100", "1011000110", "0100111001", "1110010100")


@figure("f11-05-opening-plate", size=(w(1), 2.45), aspect="equal",
        alt="Two lists of five rows and no names. The left one, open in 2012, has a number, an age and a "
            "genome in each row. The ages are 41, 67, 23, 58 and 35, and each genome is a row of dark and "
            "light bars. The right one, open after January 2013, has the same numbers and bars and no ages. "
            "Beside it stands a closed door: ages, on request.")
def opening_plate(c):
    for side, x in enumerate((0.0, 2.42)):
        box(c, x, 0.02, x + 2.05, 1.98, fill="white", width=1.2)
        box(c, x, 1.7, x + 2.05, 1.98, fill=tint("ink", 0.9), width=1.2)
        mid(c, x + 1.02, 2.14, ("open in 2012", "open after January 2013")[side])
        mid(c, x + 0.2, 1.84, "no.")
        mid(c, x + 0.58, 1.84, "age")
        mid(c, x + 1.42, 1.84, "genome")
        for k, (age, genome) in enumerate(zip(AGES, GENOMES)):
            y = 1.52 - 0.33 * k
            if k:
                c.segment((x, y + 0.165), (x + 2.05, y + 0.165), color="muted", width=0.6)
            mid(c, x + 0.2, y, str(k + 1))
            if side == 0:
                mid(c, x + 0.58, y, str(age))
            else:
                box(c, x + 0.42, y - 0.09, x + 0.74, y + 0.09, fill="white", color="muted", width=0.8, dash="dashed")
            bars(c, x + 0.93, y, genome, dx=0.103)
    door(c, 4.92, 0.62, wide=0.52, high=1.0)
    mid(c, 4.92, 0.35, ("ages,", "on request"))
