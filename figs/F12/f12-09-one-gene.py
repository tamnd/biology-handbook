"""F12, Chapter 9, fig:f12-09-one-gene (section 5). The two copies of one gene and the size of the breed (Plassais and others, 2022)."""

from _f12_09 import MID, RED, dog, head, put, say, w
from bhb.figlib import figure

W, H = w(1), 2.36


def copies(c, x, y, small):
    """Two short pieces of a thread, one for each copy of the gene: the small form is a filled block, the large form an open one."""
    for d in (0.10, -0.10):
        c.segment((x - 0.36, y + d), (x + 0.36, y + d), width=1.4)
        c.polygon([(x - 0.13, y + d - 0.05), (x + 0.13, y + d - 0.05), (x + 0.13, y + d + 0.05), (x - 0.13, y + d + 0.05)], fill=RED if small else "white", color="ink", width=1.0)


@figure("f12-09-one-gene", size=(W, H), aspect="equal",
        alt="Two rows of four dogs. Upper row, two small copies: three small dogs in colour and one large dog in grey. Lower row, two large copies: three large dogs in grey "
            "and one small dog in colour. At the left of each row two short threads with a block on each: filled blocks for the small form, open blocks for the large form.")
def one_gene(c):
    c.view(0, W, 0, H)
    rows = [(1.38, True, ("village", "pom", "pug", "dane")), (0.14, False, ("village", "dane", "collie", "pom"))]
    for y, small, kinds in rows:
        c.segment((1.52, y), (W - 0.02, y), width=1.0)
        copies(c, 0.62, y + 0.46, small)
        say(c, 0.62, y + 0.80, "two small copies" if small else "two large copies")
        for i, kind in enumerate(kinds):
            tall = {"dane": 0.55, "collie": 0.47, "village": 0.29 if small else 0.50, "pom": 0.24, "pug": 0.27}[kind]
            little = tall < 0.35
            dog(c, put(1.90 + 0.95 * i - (0.14 if kind == "dane" and small else 0), y, tall), kind, fill=RED if little else MID, k=0.65 if little else 0.75)
