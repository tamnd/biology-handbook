"""F7, Chapter 6, fig:f7-06-three-moments. A charge column at three moments and the chromatogram that grows under it.

A column of 50 plates is followed plate by plate. In each plate a protein shares itself between liquid and beads, and its
hold falls with a power of the salt. All numbers of the model are made up; the picture is computed from them."""

import numpy as np
from _f7_06 import CODE, GREEN, GREY, RED, Plot, band, bed, inch, say, tube  # noqa: F401
from bhb.figlib import BACK, figure, tint

W, H = 5.29, 3.55
CELLS, FREE = 50, 2.0  # plates, and millilitres of liquid in the bed
MOVE = 0.4  # the share of the liquid of a plate that moves on in one step
SITES = 0.2  # what the beads of one plate can hold
START, END = 6.0, 26.0  # the salt rises from 20 to 400 mmol/L between these volumes
# strength of the hold at 100 mmol/L, its power, amount in the load of 1 mL
KIND = {"albumin": (75.0, 4.2, 1.45), "gfp": (6.0, 3.2, 1.1), "cytc": (0.0, 1.0, 1.0)}
MOMENTS = (2.4, 15.3, 27.0)


def salt(v):
    return float(np.interp(v, [START, END], [20.0, 400.0]))


def run():
    """The outflow of each protein, and its place in the bed at the three moments."""
    dv = MOVE * FREE / CELLS
    steps = int(30.0 / dv)
    flow = {k: np.zeros(steps) for k in KIND}
    shots = {k: [] for k in KIND}
    ion = np.full(CELLS, 20.0)
    total = {k: np.zeros(CELLS) for k in KIND}
    marks = [round(m / dv) for m in MOMENTS]
    for i in range(steps):
        ion += MOVE * (np.concatenate([[salt(i * dv)], ion[:-1]]) - ion)
        left = np.full(CELLS, SITES)
        for k, (hold, power, amount) in KIND.items():
            kk = np.minimum(hold * (100.0 / ion) ** power, 1e5)
            held = np.minimum(total[k] * kk / (1 + kk), left)
            left = left - held
            go = MOVE * (total[k] - held)
            flow[k][i] = go[-1] / dv
            fed = amount * dv if i * dv < 1.0 else 0.0
            total[k] = total[k] - go + np.concatenate([[fed], go[:-1]])
        if i in marks:
            for k in KIND:
                shots[k].append(total[k].copy())
    return np.arange(steps) * dv, flow, shots


@figure(
    "f7-06-three-moments",
    size=(W, H),
    alt=(
        "Three panels, each with a column above and a chromatogram below it. Panel 1, after 3 millilitres: a red band is leaving the column, and a green and a grey band stand together at the top. The chart shows the first half of a red peak. "
        "Panel 2, after 15.5 millilitres: the green band is leaving, the grey one is still at the top. The chart shows the whole red peak and the first part of a green one, and the dashed salt line has begun to rise. "
        "Panel 3, after 25 millilitres: the column is almost empty. The chart shows three peaks, red, green and grey."
    ))
def moments(c):
    inch(c, W, H)
    v, flow, shots = run()
    rng = np.random.default_rng(7)
    noisy = sum(flow.values()) + rng.normal(0, 0.007, len(v))
    for p, m in enumerate(MOMENTS):
        x0 = 0.2 + p * 1.74
        x, w, y0, y1 = x0 + 0.7, 0.23, 1.98, 3.18
        tube(c, x, y0, y1, w, tap=0.1, wet=y1 + 0.08)
        bed(c, x, y0, y1, w, r=0.0455)
        ys = y1 - (np.arange(CELLS) + 0.5) * (y1 - y0) / CELLS
        for k, col in (("albumin", GREY), ("gfp", GREEN), ("cytc", RED)):
            band(c, x, w, ys, np.minimum(1, shots[k][p] / 0.035), col)
        say(c, x0 - 0.05, 3.3, f"\\textbf{{{p + 1}}}", pos="right")
        f = Plot(c, (x0, 0.52, x0 + 1.4, 1.5), (0, 30), (0, 1.1))
        f.axes([0, 10, 20, 30], [], "", "", drop=0.3)
        c.path([f(a, 0.04 + 0.9 * (salt(a) - 20) / 380) for a in np.linspace(0, m, 90)], color="mutedtext", width=0.9, dash="dashed")
        for k, col in (("cytc", RED), ("gfp", GREEN), ("albumin", GREY)):
            ok = (flow[k] > 0.01) & (v <= m)
            if ok.sum() > 1:
                pts = [f(a, b) for a, b in zip(v[ok], flow[k][ok], strict=True)]
                c.polygon([(pts[0][0], f(0, 0)[1]), *pts, (pts[-1][0], f(0, 0)[1])], fill=tint(col, 0.6), color=None, layer=BACK)
        ok = v <= m
        c.path([f(a, max(0, b)) for a, b in zip(v[ok][::6], noisy[ok][::6], strict=True)], width=1.0)
        c.path([(x, y0 - 0.25), (x, 1.6)], color="muted", width=0.8, arrow="->")
    say(c, 2.65, 0.12, "volume that has run out (mL)")
