"""F6, Chapter 13, fig:f6-13-lost-count (05-many-hands-at-once.md). Two workers and one shared box."""

from _f6_13 import NEW, code, head, rect, say, w, worker
from bhb.figlib import figure, tint

W, H = w(1), 2.96


@figure("f6-13-lost-count", size=(W, H), aspect="equal",
        alt="Three moments of the shared box total and two workers. First: total holds 57, and both workers read 57. Second: "
            "each worker holds 58 in its own hand. Third: both write 58, so total holds 58. A note says that two letters "
            "were counted and the box grew by one.")
def lost_count(c):
    c.view(0, W, 0, H)
    wide = W / 3
    rows = (("1 both read", 57, 57, "up"), ("2 both add 1", 58, 57, ""), ("3 both write", 58, 58, "down"))
    for k, (title, hand, total, way) in enumerate(rows):
        x = (k + 0.5) * wide
        if k:
            c.segment((k * wide, 0.48), (k * wide, 2.88), color=tint("ink", 0.75), width=0.8)
        head(c, x, 2.78, title)
        for m, shirt in ((-1, tint("water", 0.55)), (1, tint("plastid", 0.55))):
            u = x + m * 0.42
            worker(c, u, 2.06, 0.52, shirt=shirt)
            rect(c, u - 0.18, 1.74, 0.36, 0.27, fill=NEW if k == 1 else "white", color="ink", width=1.0)
            say(c, u, 1.875, str(hand))
            if way == "up":
                c.arrow((x + m * 0.13, 1.06), (u, 1.70), width=1.3)
            elif way == "down":
                c.arrow((u, 1.70), (x + m * 0.13, 1.06), width=1.3)
        rect(c, x - 0.24, 0.72, 0.48, 0.31, fill=NEW if k == 2 else "white", color="ink", width=1.5)
        say(c, x, 0.875, str(total))
        code(c, x - 0.30, 0.875, "total", pos="left")
    say(c, W / 2, 0.24, "two letters counted, and the box grew by 1")
