"""P1, Chapter 16, fig:p1-16-hundred (section 4). One hundred land plants in the shares of the named species of the Catalogue of Life (2026)."""

from _p1_16 import LEAF, daisy, fern, head, moss, say, w
from bhb.figlib import figure

W, H = w(1), 3.44
D, X0, Y0 = 0.325, 0.08, 3.32
FLOWER, FERN, MOSS, LIVER, REST = 354403, 12524, 11954, 7376, 2961
TOTAL = FLOWER + FERN + MOSS + LIVER + REST
COUNTS = [91, 3, 3, 2, 1]
assert [round(100 * n / TOTAL) for n in (FLOWER, FERN, MOSS, LIVER, REST)] == COUNTS


def liverwort(c, x, y, s):
    """A flat green body that forks."""
    for m in (1, -1):
        c.spline([(x, y - 0.42 * s), (x + m * 0.02 * s, y - 0.05 * s), (x + m * 0.26 * s, y + 0.30 * s)], color="ink", width=6.0, cap="round")
    for m in (1, -1):
        c.spline([(x, y - 0.42 * s), (x + m * 0.02 * s, y - 0.05 * s), (x + m * 0.26 * s, y + 0.30 * s)], color=LEAF, width=4.4, cap="round")


ICONS = [lambda c, x, y: daisy(c, x, y, 0.115, width=0.4), lambda c, x, y: fern(c, x - 0.07, y - 0.11, 0.26, angle=58, width=0.35, pairs=6),
         lambda c, x, y: moss(c, x, y - 0.12, 0.21, n=6, width=0.35), lambda c, x, y: liverwort(c, x, y, 0.23), lambda c, x, y: say(c, x, y, "+")]


@figure("p1-16-hundred", size=(W, H), aspect="equal",
        alt="A field of 100 small squares in ten rows of ten. 91 squares show a flower, 3 a fern leaf, 3 a moss, 2 a flat liverwort. One last square is shared by conifers and "
            "their kin, clubmosses and hornworts. A key at the right gives the counts: 354,403 flowering plants; 12,524 ferns and horsetails; 11,954 mosses; 7,376 "
            "liverworts; and 2,961 for the three others together.")
def hundred(c):
    c.view(0, W, 0, H)
    kinds = [k for k, n in enumerate(COUNTS) for _ in range(n)]
    for i, k in enumerate(kinds):
        x, y = X0 + D * (i % 10 + 0.5), Y0 - D * (i // 10 + 0.5)
        c.rounded_rect(x - 0.145, y - 0.145, x + 0.145, y + 0.145, 0.03, fill="white", color="muted", width=0.6)
        ICONS[k](c, x, y)
    rows = [("354,403", ["flowering plants"]), ("12,524", ["ferns and horsetails"]), ("11,954", ["mosses"]), ("7,376", ["liverworts"]), ("2,961", ["conifers and kin,", "clubmosses, hornworts"])]
    y = 3.10
    for k, (n, words) in enumerate(rows):
        ICONS[k](c, 3.62, y - 0.02)
        head(c, 3.84, y + 0.08, n, pos="right")
        for j, t in enumerate(words):
            say(c, 3.84, y - 0.11 - 0.18 * j, t, pos="right")
        y -= 0.62
