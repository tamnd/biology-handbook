"""F11, Chapter 1, fig:where-they-part. Two people walk over the same three stones and part at one question."""

from _f11_01 import CODE, box, mid, slab, stone, w, walker  # noqa: F401
from bhb.figlib import figure, tint

STONES = [(0.05, 0.88, "fact", ("the long", "treatment", "works")), (0.94, 1.83, "fact", ("these women", "do not", "get it")),
          (1.89, 2.62, "value", ("each", "must be", "asked"))]


@figure("f11-01-where-they-part", size=(w(1), 3.3), aspect="equal",
        alt="Two people stand on one path. It runs over three stones: the long treatment works; these women "
            "do not get it; each must be asked. Then it forks at a signpost: what does a trial owe each "
            "woman? Upper branch: the best that is known anywhere; so no placebo here. Lower branch: no less"
            " than without the trial, and an answer for her country; so a placebo may be right.")
def where_they_part(c):
    grey = tint("muted", 0.5)
    c.spline([(2.6, 1.55), (2.86, 1.6), (3.05, 1.95), (3.3, 2.25)], color=grey, width=7)
    c.spline([(2.6, 1.55), (2.86, 1.5), (3.05, 1.15), (3.3, 0.85)], color=grey, width=7)
    for x0, x1, kind, lines in STONES:
        stone(c, x0, 1.2, x1, 1.9, kind)
        mid(c, (x0 + x1) / 2, 1.55, lines)
    walker(c, 0.35, 1.92, cloth=0.8)
    walker(c, 0.75, 1.92, cloth=0.35)
    c.segment((2.76, 1.55), (2.76, 2.8), color="ink", width=2.0)
    box(c, 1.45, 2.78, 3.0, 3.22, fill="white")
    mid(c, 2.225, 3.0, ("what does a trial", "owe each woman?"))
    stone(c, 3.32, 1.98, 5.24, 2.5, "value")
    mid(c, 4.28, 2.24, ("the best that is", "known anywhere"))
    slab(c, 3.26, 2.5, 5.28, 2.78)
    mid(c, 4.27, 2.64, "no placebo here")
    stone(c, 3.32, 0.4, 5.24, 1.1, "value")
    mid(c, 4.28, 0.75, ("no less than without", "the trial, and an answer", "for her country"))
    slab(c, 3.26, 1.1, 5.28, 1.38)
    mid(c, 4.27, 1.24, "a placebo may be right")
