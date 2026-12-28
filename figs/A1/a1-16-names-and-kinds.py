"""A1, Chapter 16, fig:a1-16-names-and-kinds (02-many-names-for-one-mussel.md). The two mistakes of a list of names. The
numbers of labels and of animals are fewer than in nature. Our own drawing."""

from _a1_16 import BLUE, CODE, PATTERNS, caterpillar, mussel, spread, tag, w  # noqa: F401
from bhb.figlib import figure

PW, H = 2.55, 2.3


@figure("a1-16-names-and-kinds", size=(w(1), 2.75), panels=2,
        alt="Two panels. Panel a, many names for one species: one mussel in the middle, with lines to four labels; one label"
            " reads 1758 valid, the others read synonym. Panel b, one name for many species: one label at the top reads one"
            " name, 1775; lines lead down to four butterflies that look the same, and below each hangs a caterpillar with its"
            " own pattern: plain, with rings, with spots, and with a stripe.")
def names_and_kinds(a, b):
    for p in (a, b):
        p.view(0, PW, 0, H)
    for x, y, words in ((0.52, 2.0, "1758 valid"), (1.98, 2.0, "synonym"), (0.52, 0.35, "synonym"), (1.98, 0.35, "synonym")):
        a.segment((x, y - 0.13 if y > 1 else y + 0.13), (1.27 + 0.4 * (x - 1.27), 1.18 + 0.28 * (y - 1.18)), color="muted", width=0.8)
        a.rounded_rect(x - 0.47, y - 0.14, x + 0.47, y + 0.14, 0.03, color="accent" if "1758" in words else "ink", width=1.4 if "1758" in words else 0.7, fill="white")
        a.text((x, y), "\\strut " + words, color="accent" if "1758" in words else "ink")
    mussel(a, 1.25, 1.17, 1.15)
    a.caption = "many names, one species"
    b.rounded_rect(0.66, 1.98, 1.9, 2.26, 0.03, color="accent", width=1.4, fill="white")
    b.text((1.28, 2.12), "\\strut one name, 1775", color="accent")
    for k, pattern in enumerate(PATTERNS):
        x = 0.33 + 0.633 * k
        b.segment((1.28 + 0.4 * (x - 1.28), 1.98), (x, 1.62), color="muted", width=0.8)
        spread(b, x, 1.32, 0.52, colour=BLUE, light=0.25, tails=True, feather=False)
        b.segment((x, 0.98), (x, 0.62), color="ink", width=0.7, dash="dashed")
        caterpillar(b, x, 0.4, 0.56, pattern)
    b.caption = "one name, many species"
