"""C1, Chapter 6, fig:chapter-map. The path through the chapter. Two questions come out of the wet salad, and the sodium-potassium pump is why the cell is not at rest to begin with. A map, not to scale."""

import numpy as np

from bhb.figlib import figure
from _c1_06 import membrane

CODE = "C1"

# Each box: centre (x, y), its text, its section number.
BOXES = {
    "salad": ((2.4, 7.5), "The wet salad", 1),
    "across": ((2.4, 5.0), "Across the membrane", 2),
    "osmosis": ((6.0, 7.5), "Osmosis", 3),
    "tonicity": ((9.6, 7.5), "Tonicity", 4),
    "ccp": ((6.3, 2.5), "Channels, carriers and pumps", 5),
    "pump": ((11.9, 5.0), "Sodium-potassium pump", 6),
    "lab": ((11.9, 2.5), "The lab", 7),
}


def hw(key):
    return {"salad": 1.85, "osmosis": 1.2, "tonicity": 1.2, "lab": 1.5}.get(key, 0.093 * len(BOXES[key][1]) + 0.5)


HH = 0.78


def edge(key, towards):
    (cx, cy), *_ = BOXES[key]
    d = np.array([towards[0] - cx, towards[1] - cy], float)
    if not d.any():
        return cx, cy
    s = min(hw(key) / abs(d[0]) if d[0] else np.inf, HH / abs(d[1]) if d[1] else np.inf)
    return cx + d[0] * s, cy + d[1] * s


@figure("c1-06-chapter-map", size=(4.77, 2.55),
        alt="A path with stops. The wet salad leads to across the membrane, which splits into osmosis then tonicity on the upper branch and channels, carriers and pumps below. Both branches meet at the sodium-potassium pump on the right, with the lab below it. Two dashed arrows run from the pump back to osmosis and tonicity.")
def chapter_map(c):
    for key, ((cx, cy), text, number) in BOXES.items():
        accent = key == "pump"
        col = "accent" if accent else "ink"
        w = hw(key)
        c.rounded_rect(cx - w, cy - HH, cx + w, cy + HH, 0.26, color=col,
                       width=1.3 if accent else 0.9)
        c.text((cx, cy), text, pos="center", color=col)
        c.label((cx - w + 0.08, cy + HH - 0.08), str(number), pos="above right",
                color="accent", size="footnotesize")

    def arrow(a, b, **kw):
        c.arrow(edge(a, BOXES[b][0]), edge(b, BOXES[a][0]), **kw)

    for a, b in (("salad", "across"), ("across", "osmosis"), ("osmosis", "tonicity"),
                 ("across", "ccp"), ("tonicity", "pump"), ("ccp", "pump"), ("pump", "lab")):
        arrow(a, b)
    # The pump feeds back into osmosis and tonicity, along a clear lane above the top row.
    for target, lane in (("tonicity", 8.9), ("osmosis", 9.3)):
        (tx, ty), *_ = BOXES[target]
        c.path([(BOXES["pump"][0][0] - 0.3, 5.0 + HH), (BOXES["pump"][0][0] - 0.3, lane),
                (tx, lane), (tx, ty + HH)], color="muted", dash="dashed", arrow="->")
