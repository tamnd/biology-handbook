"""B1, Chapter 13, fig:b1-13-fat-and-food (section 3). Body fat and food of mice with and without microbes, after Backhed and co-workers (2004)."""

from _b1_13 import GREY, head, say, w
from bhb.figlib import figure

W, H = w(1), 1.95
ROWS = [("germ-free", 100, 100, GREY), ("one bacterium", 123, None, GREY), ("raised with microbes", 142, 71, GREY), ("new microbes, 14 days", 157, 73, "accent")]
S = 1.28 / 157
X1, X2 = 1.78, 3.62


@figure("b1-13-fat-and-food", size=(W, H), aspect="equal",
        alt="Two bar charts with the germ-free mice set to 100. Body fat: germ-free 100, one bacterium 123, raised with microbes 142, new microbes for 14 days 157. "
            "Food eaten: germ-free 100, one bacterium not shown, raised with microbes 71, new microbes for 14 days 73.")
def bars(c):
    c.view(0, W, 0, H)
    head(c, X1, H - 0.12, "Body fat", pos="right")
    head(c, X2, H - 0.12, "Food eaten", pos="right")
    for k, (name, fat, food, fill) in enumerate(ROWS):
        y = 1.45 - 0.40 * k
        say(c, X1 - 0.08, y, name, pos="left")
        for x, v in ((X1, fat), (X2, food)):
            if v is None:
                say(c, x + 0.02, y, "not shown", pos="right")
                continue
            c.polygon([(x, y - 0.12), (x + v * S, y - 0.12), (x + v * S, y + 0.12), (x, y + 0.12)], fill=fill, color=None)
            say(c, x + v * S + 0.03, y, str(v), pos="right")
    for x in (X1, X2):
        c.segment((x, 0.05), (x, 1.65), color="ink", width=1.0)
