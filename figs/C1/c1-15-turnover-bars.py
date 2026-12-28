"""C1, Chapter 15, fig:turnover-bars. Nested rectangles (a treemap) whose areas show the share of the body's daily
cell turnover by type. Red blood cells dominate, and blood as a whole is about 86 percent. The shares are drawn from
sender2021, Figure 1b; they are the figure's own data and sum to 100. Our own schematic, not to scale."""

from _c1_kit import inches, lines
from bhb.figlib import figure, tint
from _c1_15 import KEY, lead, w


# Share of all cells replaced each day, by type, in percent (sender2021, Fig 1b). The figure's own data.
RBC, NEU, GUT, LYM, SKN, MON, REST = 65.0, 18.0, 12.0, 2.2, 1.1, 0.5, 1.2
BLOOD = RBC + NEU + LYM + MON
OTHER = GUT + SKN + REST
assert round(RBC + NEU + GUT + LYM + SKN + MON + REST, 6) == 100.0
assert round(BLOOD, 1) == 85.7 and round(OTHER, 1) == 14.3

W, H = 10.0, 6.4


RED, NEUTRO, LYMPHO, MONO, GUT, HIDE, REST = 65.0, 18.0, 2.2, 0.5, 12.0, 1.1, 1.2   # percent (sender2021, Fig 1b)


@figure("c1-15-turnover-bars", size=(w(0.85), 3.0),
        alt="A set of nested rectangles whose areas show the share of the body's daily cell turnover by type. The "
            "largest area is red blood cells at 65 percent. Next are neutrophils at 18 percent and the gut lining "
            "at 12 percent. Smaller areas are lymphocytes 2.2, skin 1.1, monocytes 0.5, and the rest 1.2 percent. "
            "Blood types together make about 86 percent.")
def turnover_bars(c):
    inches(c, w(0.85), 3.0)
    W, low, H = 3.5, 0.3, 2.22

    def box(x, y, wide, high, fill):
        c.polygon([(x, y), (x + wide, y), (x + wide, y + high), (x, y + high)], fill=fill, color="ink", width=0.7)
    red, other = W * RED / 100, W * (NEUTRO + LYMPHO + MONO) / 100
    gut = W - red - other
    box(0, low, red, H, tint(KEY, 0.62))
    lines(c, (red / 2, low + H / 2), r"red cells\\65\%")
    foot = H * (LYMPHO + MONO) / (NEUTRO + LYMPHO + MONO)
    box(red, low + foot, other, H - foot, tint(KEY, 0.84))
    lines(c, (red + other / 2, low + foot + (H - foot) / 2), r"neutrophils\\18\%")
    cut = other * LYMPHO / (LYMPHO + MONO)
    box(red, low, cut, foot, tint(KEY, 0.84))
    box(red + cut, low, other - cut, foot, tint(KEY, 0.84))
    lead(c, (red + 0.1, low - 0.1), (red + 0.25, low + foot / 2))
    lead(c, (red + other + 0.12, low - 0.1), (red + cut + (other - cut) / 2, low + 0.1))
    c.text((red + 0.2, low - 0.1), r"lymphocytes 2.2\%", pos="below left", gap=1)
    c.text((red + other - 0.06, low - 0.1), r"monocytes 0.5\%", pos="below right", gap=1)
    y = low
    for v, name in ((REST, r"rest 1.2\%"), (HIDE, r"skin 1.1\%"), (GUT, "")):
        h = H * v / (GUT + HIDE + REST)
        box(red + other, y, gut, h, tint("muted", 0.8))
        if name:
            c.text((W, y + h / 2), name, pos="right")
        else:
            lines(c, (red + other + gut / 2, y + h / 2), r"gut\\12\%")
        y += h
    c.brace((0, low + H + 0.05), (red + other, low + H + 0.05), label=r"blood, about 86\%", color="ink", math=False)
