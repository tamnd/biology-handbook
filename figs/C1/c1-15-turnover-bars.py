"""C1, Chapter 15, fig:turnover-bars. Nested rectangles (a treemap) whose areas show the share of the body's daily
cell turnover by type. Red blood cells dominate, and blood as a whole is about 86 percent. The shares are drawn from
sender2021, Figure 1b; they are the figure's own data and sum to 100. Our own schematic, not to scale."""

from bhb.figlib import figure, tint

from _c1_15 import CODE, KEY  # noqa: F401

# Share of all cells replaced each day, by type, in percent (sender2021, Fig 1b). The figure's own data.
RBC, NEU, GUT, LYM, SKN, MON, REST = 65.0, 18.0, 12.0, 2.2, 1.1, 0.5, 1.2
BLOOD = RBC + NEU + LYM + MON
OTHER = GUT + SKN + REST
assert round(RBC + NEU + GUT + LYM + SKN + MON + REST, 6) == 100.0
assert round(BLOOD, 1) == 85.7 and round(OTHER, 1) == 14.3

W, H = 10.0, 6.4


def _worst(row, w):
    s = sum(row)
    return max(w * w * max(row) / (s * s), (s * s) / (w * w * min(row)))


def squarify(sizes, x, y, dx, dy):
    """A squarified treemap: rectangles (x, y, w, h) whose areas are proportional to `sizes`, filling the box."""
    total = sum(sizes)
    sizes = [s * dx * dy / total for s in sizes]
    out = []

    def layout(row, x, y, dx, dy):
        if dx >= dy:
            w = sum(row) / dy
            yy = y
            for s in row:
                out.append((x, yy, w, s / w))
                yy += s / w
            return x + w, y, dx - w, dy
        h = sum(row) / dx
        xx = x
        for s in row:
            out.append((xx, y, s / h, h))
            xx += s / h
        return x, y + h, dx, dy - h

    def rec(sizes, x, y, dx, dy):
        if not sizes:
            return
        if len(sizes) == 1:
            layout(sizes, x, y, dx, dy)
            return
        w = min(dx, dy)
        i = 1
        while i < len(sizes) and _worst(sizes[:i], w) >= _worst(sizes[:i + 1], w):
            i += 1
        x, y, dx, dy = layout(sizes[:i], x, y, dx, dy)
        rec(sizes[i:], x, y, dx, dy)

    rec(sizes, x, y, dx, dy)
    return out


@figure("c1-15-turnover-bars", size=(4.5, 2.9),
        alt="A set of nested rectangles whose areas show the share of the body's daily cell turnover by type. The "
            "largest area is red blood cells at 65 percent. Next are neutrophils at 18 percent and the gut lining "
            "at 12 percent. Smaller areas are lymphocytes 2.2, skin 1.1, monocytes 0.5, and the rest 1.2 percent. "
            "Blood types together make about 86 percent.")
def turnover_bars(c):
    # split the whole into a blood block and a non-blood block, then fill each with its types
    (bx, by, bdx, bdy), (ox, oy, odx, ody) = squarify([BLOOD, OTHER], 0, 0, W, H)
    blood = list(zip(["red cells", "neutrophils", "lympho.", "mono."], [RBC, NEU, LYM, MON]))
    other = list(zip(["gut", "skin", "rest"], [GUT, SKN, REST]))
    inside = {"red cells", "neutrophils", "gut"}        # big enough to hold a label
    side = []
    for items, (x, y, dx, dy) in ((blood, (bx, by, bdx, bdy)), (other, (ox, oy, odx, ody))):
        rects = squarify([v for _, v in items], x, y, dx, dy)
        for (name, v), (rx, ry, rw, rh) in zip(items, rects):
            fill = tint(KEY, 0.65) if name == "red cells" else tint("muted", 0.12)
            c.polygon([(rx, ry), (rx + rw, ry), (rx + rw, ry + rh), (rx, ry + rh)], fill=fill, color="ink", width=0.7)
            if name in inside:
                c.text((rx + rw / 2, ry + rh / 2 + 0.28), name, pos="center")
                c.text((rx + rw / 2, ry + rh / 2 - 0.35), f"{v:g}\\%", pos="center")
            else:
                side.append((name, v, rx + rw / 2, ry + rh / 2))
    # the four small boxes sit along the top; their labels stack down the right, ordered left to right to keep the
    # leader lines from crossing
    side.sort(key=lambda t: t[2])
    cx = W + 0.7
    ys = [H - 0.1 - i * 0.85 for i in range(len(side))]
    for (name, v, px, py), ly in zip(side, ys):
        c.segment((px, py), (cx - 0.1, ly), color="muted", width=0.4)
        c.text((cx, ly), f"{name} {v:g}\\%", pos="right")
    c.brace((bx, by + bdy + 0.15), (bx + bdx, by + bdy + 0.15), label="blood, about 86\\%", color="ink", math=False)
