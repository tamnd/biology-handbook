"""F7, Chapter 3, fig:f7-03-opening-plate. Two bottles with two names, and one profile."""

from _f7_03 import CODE, PALE, PLACES, SHADE, bottle, inch, lines, profiles, say  # noqa: F401
from bhb.figlib import figure

STEP, GAP = 0.215, 0.09


@figure(
    "f7-03-opening-plate",
    size=(5.29, 3.1),
    alt=(
        "Two flat bottles, one above the other. The label of the upper bottle says ECV304, blood vessel. The label "
        "of the lower one says T24, bladder. Beside each is a row of bars with numbers for nine places in the DNA. "
        "The rows are equal except at one place, where the upper has one bar and the lower two."
    ))
def opening_plate(c):
    inch(c)
    data = profiles()
    for y, line, organ in ((1.66, "ECV304", "blood vessel"), (0, "T24", "bladder")):
        bottle(c, 0.6, y + 0.38, 1.2)
        c.rounded_rect(0.15, y + 0.06, 1.05, y + 0.56, 0.03, fill="white", color="ink", width=0.8)
        c.text((0.6, y + 0.42), r"\strut\textbf{" + line + "}")
        say(c, 0.6, y + 0.2, organ)
        x = 1.5
        for p in PLACES:
            long, here = data["T24"][p], data[line][p]
            assert set(here) <= set(long)
            c.segment((x - 0.02, y - 0.03), (x + STEP * len(long) - 0.02, y - 0.03), color="muted", width=1.6)
            for number in long:
                if number in here:
                    h = float(number) / 29 * 0.98
                    c.rounded_rect(x + 0.02, y, x + STEP - 0.06, y + h, 0.012, fill=SHADE, color="ink", width=0.8)
                    c.label((x + STEP / 2 - 0.02, y + h), number, pos="above", gap=1.5)
                x += STEP
            x += GAP
    say(c, 3.25, -0.2, "nine places in the DNA")
