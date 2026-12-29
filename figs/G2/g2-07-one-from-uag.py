"""G2, Chapter 7, fig:g2-07-one-from-uag. The nine codons that are one letter away from UAG."""

from _g2_07 import CODE, bead, card, codon, inch, say, stop_sign  # noqa: F401
from bhb.figlib import figure, tint

STEP = 0.165
# the codons with the first, the second and the third letter changed, each with its meaning
LEFT = (("AAG", "Lys"), ("CAG", "Gln"), ("GAG", "Glu"))
LOW = (("UCG", "Ser"), ("UGG", "Trp"), ("UUG", "Leu"))
RIGHT = (("UAA", "stop"), ("UAC", "Tyr"), ("UAU", "Tyr"))


def near(c, x, y, item, changed, dx, dy):
    """A codon with a red frame round the changed letter, and its meaning at the distance (dx, dy)."""
    word, meaning = item
    codon(c, x, y - 0.1, word, STEP)
    h = 0.215 if word[changed] in "AG" else 0.17
    left = x + (changed - 1) * STEP
    c.rounded_rect(left - 0.078, y - 0.1, left + 0.078, y - 0.1 + h, 0.015, color="series5", width=1.8)
    if meaning == "stop":
        stop_sign(c, x + dx, y + dy, 0.2)
        c.text((x + dx, y + dy), r"\smash{stop}\vphantom{H}")
    else:
        bead(c, x + dx, y + dy, meaning, 0.17)


@figure(
    "g2-07-one-from-uag",
    size=(5.29, 2.75),
    alt=(
        "In the middle the codon UAG in a red box marked stop. Nine lines lead to nine codons around it, three for each "
        "letter. First letter changed: AAG Lys, CAG Gln, GAG Glu. Second letter changed: UCG Ser, UGG Trp, UUG Leu. Third "
        "letter changed: UAA stop, UAC Tyr, UAU Tyr."
    ))
def one_from_uag(c):
    inch(c)
    x, y = 2.6, 1.45
    card(c, x - 0.42, y - 0.38, x + 0.42, y + 0.28, fill=tint("series5", 0.88), color="series5", width=1.4)
    codon(c, x, y - 0.06, "UAG", STEP)
    say(c, x, y - 0.24, "stop")
    for k in range(3):
        yy = 2.1 - k * 0.65
        near(c, 0.95, yy, LEFT[k], 0, -0.52, 0.0)
        c.segment((1.25, yy), (x - 0.47, y + (yy - y) * 0.25), color="muted", width=1.0)
        near(c, 4.25, yy, RIGHT[k], 2, 0.52, 0.0)
        c.segment((3.95, yy), (x + 0.47, y + (yy - y) * 0.25), color="muted", width=1.0)
        xx = x + (k - 1) * 0.78
        near(c, xx, 0.4, LOW[k], 1, 0.0, -0.32)
        c.segment((xx, 0.55), (x + (xx - x) * 0.3, y - 0.42), color="muted", width=1.0)
    say(c, 0.1, 2.45, "first letter changed", pos="right")
    say(c, 5.1, 2.45, "third letter changed", pos="left")
    say(c, x, -0.24, "second letter changed")
