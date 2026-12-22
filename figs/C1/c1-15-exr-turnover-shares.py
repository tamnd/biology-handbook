"""C1, Chapter 15, fig:exr-turnover-shares. A bar chart of the share of the body's daily cell turnover, grouped into
four: red blood cells, other blood cells, the gut lining, and skin with the rest. The four shares are the exercise's
own data and sum to 100. Our own schematic."""

from bhb.figlib import figure, tint
from bhb.figlib import physics as ph

from _c1_15 import CODE, KEY  # noqa: F401

# Share of all cells replaced each day, grouped, in percent. The exercise's own data.
NAMES = ["red cells", "other blood", "gut", "skin+rest"]
SHARES = [65, 21, 12, 2]
assert sum(SHARES) == 100


@figure("c1-15-exr-turnover-shares", size=(3.5, 2.5), aspect="auto",
        alt="A bar chart with four bars showing the share of daily cell turnover. Red blood cells 65 percent, other "
            "blood cells 21 percent, the gut lining 12 percent, and skin with the rest 2 percent.")
def exr_turnover_shares(c):
    f = ph.Frame(c, (0, 5), (0, 80))
    f.axes(x="", y=r"\mathrm{share}", yunit=r"\%", xticks=[1, 2, 3, 4],
           xticklabels=[rf"\text{{{n}}}" for n in NAMES],
           yticks=[0, 20, 40, 60], grid=True, over=(0.3, 0.3))
    for i, (name, v) in enumerate(zip(NAMES, SHARES), start=1):
        fill = tint(KEY, 0.65) if name == "red cells" else tint("muted", 0.15)
        pts = [f(i - 0.38, 0), f(i + 0.38, 0), f(i + 0.38, v), f(i - 0.38, v)]
        c.polygon(pts, fill=fill, color="ink", width=0.7)
        c.label(f(i, v), f"{v}", pos="above", gap=2.4)
