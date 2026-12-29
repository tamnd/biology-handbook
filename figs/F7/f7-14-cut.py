"""F7, Chapter 14, fig:f7-14-cut. The 129 amino acids of hen lysozyme with every place where trypsin can cut."""

from _f7_14 import CODE, PALE, STAR, cut, inch, letter, say, sequence  # noqa: F401
from bhb.figlib import BACK, figure, tint

W, H = 5.29, 2.45
ROW, DX, DY = 33, 0.1555, 0.5


@figure(
    "f7-14-cut",
    size=(W, H),
    alt=(
        "The 129 letters of hen lysozyme in four rows. The letters K and R are bold, and a short dashed line stands after each of them except the last amino acid. "
        "The 18 pieces between the lines lie on pale and white strips in turn. One piece of 16 letters, NTDGSTDYGILQINSR, has its own colour."
    ))
def lysozyme(c):
    inch(c, W, H)
    chain = sequence()
    n = 0
    for i, piece in enumerate(cut(chain)):
        fill = tint("accent", 0.72) if piece == STAR else PALE if i % 2 == 0 else None
        for r in range(n // ROW, (n + len(piece) - 1) // ROW + 1) if fill else ():  # one strip for each row that the piece touches
            a, b = max(n, r * ROW) - r * ROW, min(n + len(piece), (r + 1) * ROW) - r * ROW
            x0, x1, y = 0.12 + DX * (a - 0.5), 0.12 + DX * (b - 0.5), H - 0.32 - DY * r
            c.polygon([(x0, y - 0.12), (x1, y - 0.12), (x1, y + 0.12), (x0, y + 0.12)], fill=fill, color=None, layer=BACK)
        for a in piece:
            x, y = 0.12 + DX * (n % ROW), H - 0.32 - DY * (n // ROW)
            letter(c, x, y, a, bold=a in "KR")
            n += 1
            if a in "KR" and n < len(chain):
                c.segment((x + DX / 2, y - 0.2), (x + DX / 2, y + 0.2), color="ink", width=1.0, dash="dashed")
    y = 0.2
    c.segment((0.3, y - 0.14), (0.3, y + 0.14), width=1.0, dash="dashed")
    say(c, 0.42, y, "trypsin cuts here", pos="right")
    c.polygon([(2.3, y - 0.1), (2.6, y - 0.1), (2.6, y + 0.1), (2.3, y + 0.1)], fill=tint("accent", 0.72), color=None)
    say(c, 2.7, y, "the piece of the next sections", pos="right")
