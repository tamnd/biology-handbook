"""E1, Chapter 9, fig:e1-09-summary (summary.md). The chapter on one page. Our own drawing, without measured values."""

from _e1_09 import CODE, FAINT, PALE, box, sheet, w, widowbird, words  # noqa: F401
from bhb.figlib import figure

CHAIN = [("One sex gives", "more time to young."), ("More of the other", "are ready to mate."), ("They compete, by", "contest or by choice.")]
REASONS = [("direct", "gain"), ("costly", "signal"), ("Fisher", "process"), ("sensory", "bias")]


@figure("e1-09-summary", size=(w(1), 9.1 / 2.54), aspect="equal",
        alt="A page in three rows. Top, a chain of three boxes: one sex gives more time to the young; more of the other are ready"
            " to mate; they compete, by contest or by choice. Middle, four boxes: direct gain, costly signal, Fisher process,"
            " sensory bias. Bottom, a balance with more mates on one side and hunters, parasites and lost strength on the other,"
            " and a male with a long tail above it.")
def summary(c):
    sheet(c, 13.4, 9.1)
    words(c, 0.2, 8.75, "Why one sex competes", pos="right", color="mutedtext")
    for i, two in enumerate(CHAIN):
        x = 0.2 + 4.55 * i
        box(c, x, 7.1, x + 3.9, 8.4, fill=PALE)
        for k, t in enumerate(two):
            words(c, x + 1.95, 8.0 - 0.48 * k, t)
        if i < 2:
            c.arrow((x + 3.95, 7.75), (x + 4.5, 7.75), width=1.2)
    words(c, 0.2, 6.45, "Where a preference comes from", pos="right", color="mutedtext")
    for i, two in enumerate(REASONS):
        x = 0.2 + 3.37 * i
        box(c, x, 4.8, x + 2.89, 6.1, fill=FAINT)
        for k, t in enumerate(two):
            words(c, x + 1.445, 5.7 - 0.48 * k, t)
    words(c, 0.2, 4.15, "What stops an ornament", pos="right", color="mutedtext")
    c.polygon([(6.7, 1.9), (6.3, 0.3), (7.1, 0.3)], fill=PALE, color="ink", width=0.8)
    c.segment((2.4, 1.9), (11.0, 1.9), color="ink", width=2.0)
    for x, lines in ((2.6, ("more mates",)), (10.8, ("hunters, parasites,", "lost strength"))):
        for d in (-1.7, 1.7):
            c.segment((x, 1.9), (x + d, 1.15), color="ink", width=0.7)
        box(c, x - 1.8, 0.1, x + 1.8, 1.15, fill="white")
        for k, t in enumerate(lines):
            words(c, x, (0.62 if len(lines) == 1 else 0.85) - 0.44 * k, t)
    widowbird(c, 7.5, 2.65, 0.055, 50)
