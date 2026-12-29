"""M1, Chapter 8, fig:m1-08-read-a-curve (section 7). The light of FAD against the total MnmG, with the curve of one pocket."""

from _m1_08 import Plot, inch, pair, rows, say
from bhb.figlib import figure

W, H = 5.29, 3.1
FAD, KD = 5.0, 10.0


def table():
    out = []
    for r in rows("fad-binding"):
        if r["tab"] == "C":
            v = [float(r[k]) for k in ("reading_1", "reading_2", "reading_3") if r[k]]
            out.append((float(r["protein_uM"]), sum(v) / len(v), min(v), max(v)))
    return sorted(out)


@figure("m1-08-read-a-curve", size=(W, H),
        alt="Light, 35 to 80, against total MnmG, 0.1 to 200 micromoles in a litre on an axis in tens. Fourteen dots stay near 75, fall between 3 and 40, and end near "
            "40. A dashed line at 57.6 meets them at 12.4. A curve for one pocket passes the same half point but falls less steeply.")
def read_a_curve(c):
    inch(c, W, H)
    data = table()
    assert len(data) == 14
    top, low = data[0][1], min(d[1] for d in data)
    half = (top + low) / 2
    f = Plot(c, (0.46, 0.56, 4.98, 2.60), (0.1, 250), (35, 80), log=True)
    f.axes([0.1, 1, 10, 100], [40, 50, 60, 70, 80], r"total MnmG (µmol/L)", "light (units of the machine)", xnames=["0.1", "1", "10", "100"])
    for m in (2, 3, 4, 5, 6, 7, 8, 9):
        for d in (0.1, 1, 10, 100):
            if m * d <= 200:
                x = f(m * d, 35)[0]
                c.segment((x, 0.56), (x, 0.535), width=0.4)
    f.guide((0.1, half), (12.4, half), (12.4, 35), color="accent")
    f.curve(lambda p: top - (top - low) * pair(p, FAD, KD) / FAD, 0.1, 250, width=1.4)
    for x, y, a, b in data:
        c.segment(f(x, a), f(x, b), color="ink", width=1.0)
        f.dot(x, y, r=2.5)
    say(c, *f(0.115, half + 2.6), f"half way, {half:.1f}", pos="right", gap=0, color="accent")
    say(c, *f(13.4, 37.2), "12.4", pos="right", gap=0, color="accent")
    q = f(24, 75)
    f.dot(24, 75, r=2.5)
    say(c, q[0] + 0.24, q[1], "measured", pos="right", gap=0)
    q = f(24, 69.5)
    c.segment((q[0] - 0.14, q[1]), (q[0] + 0.14, q[1]), color="protein", width=1.4)
    say(c, q[0] + 0.24, q[1], "one pocket, 10 µmol/L", pos="right", gap=0)
