"""E4, Chapter 15, fig:e4-15-losses-by-region (06-why-are-there-no-mammoths.md). Genera of large mammals lost and living in five regions,
after the summary by Barnosky (2008), and the range of dates for the first people: Clarkson and others (2017) for Australia, Pigati and
others (2023) for the oldest date in North America, Barnosky (2008) for the others."""

from _e4_15 import LATE, box, line, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.5
ROWS = [                       # name, lost, all, first people (from, to), the times of loss
    (["Australia"], 14, 16, (65, 50), [(50, 32)]),
    (["South", "America"], 50, 60, (14.6, None), [(12, 8)]),
    (["North", "America"], 34, 47, (23, 15), [(15.6, 11.5)]),
    (["Europe", "and Asia"], 9, 26, (70, 45), [(48, 23), (14, 10)]),
    (["Africa"], 10, 48, (70, 0), []),
]
X0, UNIT = 0.80, 0.0245        # the bars of the genera: inches for one genus
T0, TU = 5.12, 0.0305          # today, and inches for a thousand years
BASE = 0.60


@figure("e4-15-losses-by-region", size=(W, H), aspect="equal",
        alt="Five rows. At the left bars show the genera of large mammals, with the lost part dark: Australia 14 of 16, South America 50 of 60, North America 34 of 47, Europe and Asia 9 of 26,"
            " Africa 10 of 48. At the right, on an axis from 70 thousand years ago to today, a hollow bar shows the first people and a full bar most of the losses. Australia: people 65 to 50, losses"
            " 50 to 32. South America: 14.6, and 12 to 8. North America: 23 to 15, and 15.6 to 11.5. Europe and Asia: before 45, and 48 to 23 and 14 to 10. Africa: people all the time, no bar of losses.")
def losses(c):
    c.view(0, W, 0, H)
    x = lambda t: T0 - t * TU  # noqa: E731
    say(c, X0, 3.36, "genera, lost and living", pos="right")
    for u, kind, words in ((x(70), "white", "people"), (x(35), "accent", "losses")):
        box(c, u, 3.31, u + 0.24, 3.41, kind, color="ink", width=0.8)
        say(c, u + 0.29, 3.36, words, pos="right")
    for t in (60, 40, 20, 0):
        line(c, (x(t), BASE), (x(t), 3.18), color="light", width=0.6)
    for k, (name, lost, total, people, times) in enumerate(ROWS):
        y = 2.93 - 0.50 * k
        for j, one in enumerate(name):
            say(c, 0.02, y + (0.08 if len(name) == 2 else 0) - 0.16 * j, one, pos="right")
        box(c, X0, y - 0.09, X0 + lost * UNIT, y + 0.09, "accent", width=0.6)
        box(c, X0 + lost * UNIT, y - 0.09, X0 + total * UNIT, y + 0.09, tint("muted", 0.80), width=0.6)
        say(c, X0 + total * UNIT + 0.05, y, f"{lost}/{total}", pos="right")
        first, last = people
        up = y + 0.075
        if last is None:
            c.circle((x(first), up), 0.045, fill="white", color="ink", width=1.0, n=30)
        else:
            c.polygon([(x(first), up - 0.045), (x(last), up - 0.045), (x(last), up + 0.045), (x(first), up + 0.045)], fill="white", color="ink", width=0.8)
        for a, b in times:
            box(c, x(a), y - 0.12, x(b), y - 0.03, "accent", width=0.6)
    line(c, (x(70), BASE), (x(0) + 0.03, BASE), width=0.7)
    for t in (60, 40, 20, 0):
        line(c, (x(t), BASE), (x(t), BASE - 0.05), width=0.7)
        say(c, x(t), BASE - 0.15, "today" if t == 0 else str(t))
    say(c, x(35), 0.20, "thousand years ago")
    say(c, X0 + 0.72, 0.62, "dark: lost", color="mutedtext")
    assert LATE
