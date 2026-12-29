"""F9, Chapter 7, fig:f9-07-seven-ratios. The seven crosses of 1866 with one character, with one standard error."""

import math

from _f9_07 import CODE, frame, rect, tables, w  # noqa: F401
from bhb.figlib import figure

NAMES = [("f2-seed-shape", "round seeds"), ("f2-seed-colour", "yellow seeds"), ("f2-coat-colour", "grey-brown coat"),
         ("f2-pod-shape", "smooth pods"), ("f2-pod-colour", "green pods"), ("f2-flower-place", "flowers along stem"),
         ("f2-stem-length", "long stems")]


@figure("f9-07-seven-ratios", size=(w(1), 2.75), aspect="auto",
        alt=("Seven rows, one for each character. The axis is the share of the dominant form, with a dashed "
             "line at 75 percent. Each row has a grey bar of one standard error to each side of 75 and a red "
             "dot for the counted share, from 73.8 to 75.9. All seven dots lie inside their bars."))
def ratios(c):
    data = tables()
    frame(c, 71, 79, 0.3, 7.7, x="share of the dominant form (\\%)", drop=0.21, xticks=[71, 73, 75, 77, 79], yticks=[],
          grid=False)
    for k, (key, name) in enumerate(NAMES):
        y = 7 - k
        rows = data[key][1]
        n = sum(o for _, o, _ in rows)
        se = 100 * math.sqrt(0.75 * 0.25 / n)
        rect(c, 75 - se, y - 0.22, 75 + se, y + 0.22, fill="light", color="muted", width=0.8)
        share = 100 * rows[0][1] / n
        assert abs(share - 75) < se
        c.text((71, y), "\\strut " + name, pos="left", size="footnotesize", gap=5)
        c.text((78.9, y), f"\\strut {share:.1f}", pos="left", size="footnotesize")
    c.segment((75, 0.3), (75, 7.7), color="ink", width=1.0, dash="dashed")
    for k, (key, _) in enumerate(NAMES):
        rows = data[key][1]
        c.point((100 * rows[0][1] / sum(o for _, o, _ in rows), 7 - k), color="accent", r=3.6)
