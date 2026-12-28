"""F12, Chapter 9, fig:f12-09-timeline (section 2). What is sure and what is open about the first dogs, on one line of time."""

from _f12_09 import GREY, RED, SHADE, dog, head, put, say, w
from bhb.figlib import figure

W, H = w(1), 2.62
X0, X1 = 0.20, W - 0.20
Y = 1.00


def at(years):
    """The place of a time, given in thousands of years before today, on a line of 40 thousand years."""
    return X1 - (X1 - X0) * years / 40


@figure("f12-09-timeline", size=(W, H), aspect="equal",
        alt="A line of time from 40,000 years ago at the left to today at the right. Above the line stand three filled dots, dogs by their DNA: Türkiye 15,800, England "
            "14,300, and five branches of dogs 11,000 years ago. Below the line two hollow dots at 34,000 and 33,000 years ago: wolves after all. A pale band left of the "
            "first filled dot has question marks: the first dogs. A thick mark at the right end: breeds with books, 160 years.")
def timeline(c):
    c.view(0, W, 0, H)
    c.polygon([(X0, Y), (at(15.8), Y), (at(15.8), Y + 0.34), (X0, Y + 0.34)], fill=SHADE, color=None)
    for v in (36, 29, 22):
        head(c, at(v), Y + 0.17, "?")
    say(c, (X0 + at(15.8)) / 2, Y + 0.53, "the first dogs: open")
    c.arrow((X0, Y), (X1 + 0.10, Y), color="ink", width=1.3)
    for v, words in ((40, "40,000"), (30, "30,000"), (20, "20,000"), (10, "10,000"), (0, "today")):
        c.segment((at(v), Y - 0.05), (at(v), Y + 0.05), width=1.0)
        say(c, at(v) + (0.05 if v == 40 else -0.02 if v == 0 else 0), Y - 0.19, words)
    say(c, at(20) + 0.30, 0.54, "years before today", pos="right")
    for v, up, words in ((15.8, 1.36, "Türkiye, 15,800"), (14.3, 1.06, "England, 14,300"), (11.0, 0.76, "five branches, 11,000")):
        c.segment((at(v), Y), (at(v), Y + up), width=0.8)
        c.circle((at(v), Y), 0.055, fill="ink", color="ink", width=0.8)
        say(c, at(v) + 0.05, Y + up - 0.02, words, pos="right")
    for v in (34, 33):
        c.circle((at(v), Y - 0.46), 0.048, fill="white", color="ink", width=1.2)
    say(c, at(33) + 0.12, Y - 0.46, "wolves after all", pos="right")
    c.polygon([(X1 - 0.05, Y), (X1, Y), (X1, Y + 0.32), (X1 - 0.05, Y + 0.32)], fill=RED, color="ink", width=0.7)
    say(c, X1 + 0.10, Y + 0.44, "breeds with books, 160", pos="left")
    dog(c, put(1.30, 1.86, 0.44), "wolf", fill=GREY, k=0.7)
    dog(c, put(4.70, 1.98, 0.34), "village", fill=RED, k=0.7)
