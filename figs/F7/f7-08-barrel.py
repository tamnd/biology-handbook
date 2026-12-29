"""F7, Chapter 8, fig:f7-08-barrel. Green fluorescent protein, from data/F7/gfp-1ema."""

import numpy as np
from _f7_08 import BONDS, CODE, GREEN, barrel, inch, say, smooth  # noqa: F401
from bhb.figlib import figure

S = 0.52  # inches for one nanometre
NEAR, FAR = (70, 160, 105), (205, 228, 213)


def shade(depth):
    t = np.clip((depth + 1.3) / 2.6, 0, 1)
    return "#" + "".join(f"{round(a + t * (b - a)):02X}" for a, b in zip(FAR, NEAR, strict=True))


def draw(c, at, flat, skip=()):
    """`flat` turns (x, height, depth) into the page and the depth."""
    atoms = barrel(200)
    chain = [a for a in atoms if a[0] == "chain"]
    runs, last = [], None
    for a in chain:
        s = a[2]
        if s != last or a[1] - prev > 1:
            if runs and a[1] - prev == 1:
                runs[-1][1].append(a[4:])
            runs.append([s, [a[4:]]])
        else:
            runs[-1][1].append(a[4:])
        last, prev = s, a[1]
    items = []
    for s, pts in runs:
        if len(pts) < 2:
            continue
        q = smooth(pts)
        page = np.array([flat(p) for p in q])
        items.append((page[:, 2].mean(), s, page))
    light = {a[3]: flat(a[4:]) for a in atoms if a[0] == "light"}
    items.append((np.mean([p[2] for p in light.values()]), "light", None))
    for depth, s, page in sorted(items, key=lambda t: t[0]):
        if s == "light":
            for p, q in BONDS:
                c.segment(np.array(at) + S * np.array(light[p][:2]), np.array(at) + S * np.array(light[q][:2]), color="ink", width=2.2)
            for n, p in light.items():
                if n[0] in "NO":
                    c.circle(np.array(at) + S * np.array(p[:2]), 0.035, fill="#C8372D" if n[0] == "O" else "#2563C4", color="ink", width=0.4)
            continue
        xy = np.array(at) + S * page[:, :2]
        if s == "-":
            c.polyline(xy, color="muted" if depth > 0 else "light", width=1.0)
        elif s in skip:
            c.polyline(xy, color=shade(depth), width=1.4, dash="dashed")
        else:
            arrow_band(c, xy, shade(depth))


def arrow_band(c, xy, fill, half=0.062):
    """A strand as a flat band with an arrow head at its end."""
    d = np.gradient(xy, axis=0)
    d = d / np.maximum(np.linalg.norm(d, axis=1), 1e-6)[:, None]
    n = np.stack([-d[:, 1], d[:, 0]], axis=1)
    way = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(xy, axis=0), axis=1))])
    cut = way[-1] - 0.2
    body = way <= max(cut, way[1])
    w = np.where(body, half, 0)
    k = int(np.sum(body)) - 1
    left = [*(xy[: k + 1] + n[: k + 1] * w[: k + 1, None]), xy[k] + n[k] * 1.9 * half, xy[-1]]
    right = [*(xy[: k + 1] - n[: k + 1] * w[: k + 1, None]), xy[k] - n[k] * 1.9 * half]
    c.polygon([*left, *right[::-1]], fill=fill, color="ink", width=0.7)


@figure(
    "f7-08-barrel",
    size=(5.29, 3.3),
    alt=(
        "Two views of a protein drawn as bands. From the side: a barrel about 4 nanometres high and 2.4 wide whose wall "
        "is made of upright bands with arrow heads. Two bands in front are drawn as dashed lines, and through this "
        "window a small group of two joined rings stands in the middle. From above: the bands form a ring, and the "
        "group lies inside it. A bar shows 1 nanometre."
    ))
def barrel_figure(c):
    inch(c)
    draw(c, (1.15, 1.45), lambda p: (p[0], p[1], p[2]), skip=FRONT_STRANDS)
    draw(c, (3.95, 1.45), lambda p: (p[0], -p[2], p[1]))
    say(c, 1.15, 0.0, "from the side")
    say(c, 3.95, 0.0, "from above")
    c.segment((2.3, 0.35), (2.3 + S, 0.35), width=2.0)
    c.label((2.3 + S / 2, 0.33), r"1~\mathrm{nm}", pos="below")


FRONT_STRANDS = ("9", "10")
