"""F6, Chapter 3, fig:f6-03-summary (summary.md). Choose, repeat, keep, and check both ends."""

import numpy as np

from _f6_03 import bean, bent, box, code, head, say, w
from bhb.figlib import figure, tint

W, H = w(1), 3.40


@figure("f6-03-summary", size=(W, H), aspect="equal",
        alt="One picture in three parts. On the left, choose: a bean at a fork with the ways true and false. In the middle, repeat: a ring of six beans with an arrow around it, and one bean that is asked the question. On the right, keep: a "
            "box count and a box sum that are filled from the ring. Below runs a row of six letter boxes with the indexes 0 to 5, and the first and the last one are marked with the words check both ends.")
def summary(c):
    c.view(0, W, 0, H)
    head(c, 0.80, 3.24, "choose")
    bean(c, 0.30, 2.24, 0.42, 12)
    bent(c, (0.58, 2.32), (0.82, 2.60), (1.22, 2.72))
    bent(c, (0.58, 2.16), (0.82, 1.88), (1.22, 1.76))
    code(c, 0.98, 2.86, "true")
    code(c, 0.98, 1.60, "false")
    # the ring
    head(c, 2.62, 3.24, "repeat")
    cx, cy, r = 2.62, 2.22, 0.60
    for i in range(6):
        a = np.radians(90 - 60 * i)
        s = 0.40 if i == 0 else 0.27
        bean(c, cx + r * np.cos(a), cy + r * np.sin(a), s, 10 + 25 * i if i else 0, k=1.0 if i == 0 else 0.75, fill=tint("accent", 0.42 if i == 0 else 0.72))
    t = np.radians(np.linspace(60, -270, 60))
    c.path(np.stack([cx + 0.36 * np.cos(t), cy + 0.36 * np.sin(t)], axis=1), color="accent", width=1.8, arrow="->")
    say(c, cx, cy, "next")
    c.arrow((3.42, 2.40), (3.86, 2.60), width=1.2)
    c.arrow((3.42, 2.10), (3.86, 1.90), width=1.2)
    head(c, 4.38, 3.24, "keep")
    box(c, 4.38, 2.62, 0.72, 0.32, "4", "count")
    box(c, 4.38, 1.90, 0.72, 0.32, "1358", "sum")
    # both ends
    c.segment((0.10, 1.40), (W - 0.10, 1.40), color="light", width=0.6)
    s = 0.36
    x0 = W / 2 - 3 * s
    for i in range(6):
        end = i in (0, 5)
        box(c, x0 + (i + 0.5) * s, 0.92, s, s, "ATGCGA"[i], fill=tint("accent", 0.80) if end else "white", k=0.8)
        code(c, x0 + (i + 0.5) * s, 0.61, str(i))
    say(c, W / 2, 0.20, "check both ends")
    bent(c, (1.98, 0.22), (1.62, 0.34), (x0 + 0.5 * s - 0.02, 0.50), color="accent", width=1.1)
    bent(c, (W - 1.98, 0.22), (W - 1.62, 0.34), (x0 + 5.5 * s + 0.02, 0.50), color="accent", width=1.1)
