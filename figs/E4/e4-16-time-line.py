"""E4, Chapter 16, fig:e4-16-time-line (09-twenty-five-marks-and-a-news-story.md). The 25 marks of the volume on two lines of time."""

from _e4_16 import ERA, box, line, number, say, tint, w
from bhb.figlib import figure

W, H = w(1), 3.55
TINT = tint("accent", 0.45)
UP = [(1, 4540, 4540, -0.05), (2, 4374, 4374, 0.03), (3, 3480, 3480, 0.0), (4, 2450, 2220, 0.0), (5, 1650, 1650, 0.0), (6, 1047, 1047, 0.0), (7, 717, 635, 0.0)]
# number, start, end (or the dates), how far the number stands from the middle
RANGES = [(8, 574, 539, 0.0), (9, 538.8, 487, 0.0), (10, 487, 443, 0.0), (13, 390, 386, -0.06), (14, 376, 359, 0.05), (16, 325, 303, 0.0), (20, 140, 130, 0.0), (22, 53, 37, 0.0), (23, 34, 0, 0.0)]
DOTS = [(12, (472,), 0.0), (11, (443,), 0.0), (15, (307,), 0.0), (17, (251.9,), -0.03), (18, (230, 225), 0.03), (19, (150,), 0.0), (21, (66,), 0.0), (24, (0.03,), -0.15), (25, (0.3,), 0.08)]


@figure("e4-16-time-line", size=(W, H), aspect="equal",
        alt="Two level lines of time with 25 numbered marks. The upper line runs from 4,600 million years ago to today and holds marks 1 to 7; its last part, from 600, is tinted. The lower line opens "
            "that part and holds marks 8 to 25 above and below three tinted eras. Ranges are bars, single dates are dots.")
def time_line(c):
    c.view(0, W, 0, H)
    x0, x1 = 0.14, 5.10
    assert sorted([m[0] for m in UP] + [m[0] for m in RANGES] + [m[0] for m in DOTS]) == list(range(1, 26))
    # the whole age of the Earth
    u = lambda t: x1 - (x1 - x0) * t / 4600                                          # noqa: E731
    y = 2.80
    box(c, u(4600), y - 0.055, u(600), y + 0.055, tint("muted", 0.78), width=0.7)
    box(c, u(600), y - 0.055, u(0), y + 0.055, tint("accent", 0.72), width=0.7)
    for t in range(0, 4001, 1000):
        line(c, (u(t), y - 0.055), (u(t), y - 0.105), width=0.8)
        say(c, u(t), y - 0.20, f"{t:,}")
    for n, a, b, dx in UP:
        mid = (u(a) + u(b)) / 2
        if a == b:
            line(c, (mid, y), (mid + dx, y + 0.25), width=0.7)
            c.circle((mid, y), 0.042, fill="ink", color="ink", width=0.4, n=24)
        else:
            box(c, u(a), y + 0.10, u(b), y + 0.17, TINT, width=0.6)
            line(c, (mid, y + 0.17), (mid, y + 0.25), width=0.7)
        number(c, mid + dx, y + 0.35, n, r=0.1)
    say(c, x0, H - 0.12, "the whole age of the Earth, in million years ago", pos="right")
    # the last 600 million years
    v = lambda t: x1 - (x1 - x0) * t / 600                                           # noqa: E731
    z = 1.15
    c.polygon([(u(600), y - 0.30), (u(0), y - 0.30), (x1, z + 0.66), (x0, z + 0.66)], fill=tint("accent", 0.90), color=None)
    for a, b, tone in ((600, 538.8, "muted"), (538.8, 251.9, ERA["Paleozoic"]), (251.9, 66.0, ERA["Mesozoic"]), (66.0, 0, ERA["Cenozoic"])):
        box(c, v(a), z - 0.11, v(b), z + 0.11, tint(tone, 0.68), width=0.7)
    for a, b, word in ((538.8, 251.9, "Paleozoic"), (251.9, 66.0, "Mesozoic"), (66.0, 0, "Cenozoic")):
        say(c, (v(a) + v(b)) / 2, z, word)
    for n, a, b, dx in RANGES:
        mid = (v(a) + v(b)) / 2
        box(c, v(a), z + 0.18, v(b), z + 0.25, TINT, width=0.6)
        if n == 16:                                              # its start is no mark of the table
            line(c, (v(345), z + 0.215), (v(a), z + 0.215), width=0.9, dash="dashed")
        line(c, (mid, z + 0.25), (mid + dx, z + 0.33), width=0.7)
        number(c, mid + dx, z + 0.43, n, r=0.1)
    for n, dates, dx in DOTS:
        mid = sum(v(t) for t in dates) / len(dates)
        for t in dates:
            c.circle((v(t), z - 0.18), 0.036, fill="ink", color="ink", width=0.4, n=24)
        line(c, (mid, z - 0.18), (mid + dx, z - 0.29), width=0.7)
        number(c, mid + dx, z - 0.38, n, r=0.1)
    q = 0.42
    line(c, (x0, q), (x1, q), width=0.9)
    for t in range(0, 601, 100):
        line(c, (v(t), q), (v(t), q - 0.05), width=0.8)
        say(c, v(t), q - 0.15, str(t))
    say(c, (x0 + x1) / 2, 0.08, "million years ago")
