"""E4, Chapter 5, fig:e4-05-summary. The finds of the chapter on one line of time, 1,800 to 500 million years ago. Dates: porter2020,
miao2024b, gibson2018, tang2020, brocks2023. The small drawings are those of the other figures and are not to one scale."""

from _e4_05 import BAG, FAT, GREEN, THREAD, barrels, green_tuft, red_thread, spiny, w
from bhb.figlib import figure, tint

W, H = w(1), 3.4
X0, X1 = 0.30, 5.05


def X(t):
    return X0 + (1800 - t) / 1300 * (X1 - X0)


@figure("e4-05-summary", size=(W, H), aspect="equal",
        alt="A line of time from 1,800 to 500 million years ago. Above it a spiny bag at 1,650, a thread of barrel cells at 1,635, a red alga "
            "at 1,047 and a branched green alga at 1,000. Below it bars: simple sterols from 1,640 to 800, modern steranes from 800 on, and "
            "the second guest, in place before 1,047, with a dashed start and a question mark.")
def summary(c):
    c.view(0, W, 0, H)
    y = 1.62
    c.segment((X0, y), (X1 + 0.10, y), color="ink", width=1.2)
    for t in (1800, 1500, 1200, 900, 600):
        c.segment((X(t), y), (X(t), y - 0.06), color="ink", width=0.9)
        c.text((X(t), y - 0.17), f"{t:,}" if t > 999 else str(t), pos="center")
    c.text((X1 + 0.18, 0.10), "million years ago", pos="left")
    spiny(c, 0.52, 2.52, 0.30, n=22, long=0.07, wide=0.016, width=0.7)
    c.segment((0.62, 2.13), (X(1650), y), color=BAG, width=0.7)
    c.text((0.02, 3.24), "a wall with spines", pos="right")
    c.text((0.02, 3.06), "about 1,650", pos="right")
    barrels(c, 1.34, 2.18, 0.10, [0.15, 0.13, 0.16, 0.12, 0.17, 0.14, 0.15], spore=4)
    c.segment((1.34, 2.06), (X(1635), y), color=THREAD, width=0.7)
    c.text((1.34, 2.62), "a thread of cells", pos="right")
    c.text((1.34, 2.44), "1,635", pos="right")
    red_thread(c, 2.94, 1.98, 0.95, 0.052, tall=0.046, wide_from=0.5, wide_half=0.09, width=0.4)
    c.segment((2.94, 1.95), (X(1047), y), color="series5", width=0.7)
    c.text((2.94, 3.24), "a red alga", pos="center")
    c.text((2.94, 3.06), "1,047", pos="center")
    green_tuft(c, 4.10, 2.00, 0.95)
    c.segment((4.08, 1.97), (X(1000), y), color=GREEN, width=0.7)
    c.text((4.10, 3.24), "a green alga", pos="center")
    c.text((4.10, 3.06), "about 1,000", pos="center")

    def band(a, b, yy, color, k):
        c.polygon([(X(a), yy - 0.065), (X(b), yy - 0.065), (X(b), yy + 0.065), (X(a), yy + 0.065)], fill=tint(color, k), color=color, width=0.8)

    band(1640, 800, 1.00, FAT, 0.65)
    c.text((X(1640), 1.17), "fossil fats of simple sterols", pos="right")
    band(800, 500, 0.72, FAT, 0.10)
    c.text((X(800) - 0.06, 0.72), "steranes of the modern kind", pos="left")
    band(1047, 500, 0.44, GREEN, 0.55)
    c.segment((X(1250), 0.44), (X(1047), 0.44), color=GREEN, width=1.4, dash="dashed")
    c.text((X(1250) - 0.05, 0.44), r"\textbf{?}", pos="left")
    c.text((X(1250) - 0.20, 0.44), "chloroplasts", pos="left")
