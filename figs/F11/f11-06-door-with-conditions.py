"""F11, Chapter 6, fig:door-with-conditions. Five gates in a row; under each of them the way out leads to one bar."""

from _f11_06 import CODE, box, mid, w, words  # noqa: F401
from _f11_table import hx
from bhb.figlib import figure

GATES = [("a country has", "debated and", "permits it"), ("precise", "changes can", "be made", "reliably"),
         ("a serious", "illness that", "comes from", "one gene"), ("no other way,", "or an", "extremely", "poor one"),
         ("small steps,", "with care and", "follow-up", "for years")]
WOOD = hx("E3D8C6")


@figure("f11-06-door-with-conditions", size=(w(1), 3.3), aspect="equal",
        alt="A path through five gates. One: a country has debated and permits it. Two: precise changes can be "
            "made reliably. Three: a serious illness that comes from one gene. Four: no other way, or an "
            "extremely poor one. Five: small steps, with care and follow-up for years. Under each gate an arrow "
            "leads down to one bar: if not, stop. A note at gate two: in 2020 no method had passed this gate.")
def door_with_conditions(c):
    c.arrow((0.02, 1.62), (5.27, 1.62), color="muted", width=2.4)
    for k, lines in enumerate(GATES):
        x = 0.53 + 1.045 * k
        for i, line in enumerate(lines):
            mid(c, x, 2.48 + 0.165 * (len(lines) - 1 - i), line)
        for d in (-1, 1):
            box(c, x + d * 0.27 - 0.045, 1.42, x + d * 0.27 + 0.045, 2.1, fill=WOOD)
        box(c, x - 0.36, 2.1, x + 0.36, 2.33, fill=WOOD)
        mid(c, x, 2.215, str(k + 1))
        c.arrow((x, 1.5), (x, 0.42), color="ink", width=1.2)
    words(c, 0.53 + 1.045 + 0.04, 1.2, ("in 2020", "no method", "had passed", "this gate"))
    box(c, 0.02, 0.06, 5.27, 0.38, fill=hx("E4E6EA"), width=1.4)
    mid(c, 2.645, 0.22, "if not, stop")
