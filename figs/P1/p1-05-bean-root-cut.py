"""P1, Chapter 5, fig:p1-05-bean-root-cut (section 4). A young bean root cut across. A scheme with few cells: Harris and Sinnott (1921) report four arms of xylem as the usual number."""


from _p1_05 import NET, SOFT, band, bean_strand, cells, lead, oval, ray, rings, say, w
from bhb.figlib import figure, tint
from bhb.figlib.bio import shape as sh

W, H = w(1), 3.50
X, Y, R = 1.98, 1.75, 1.42
E0, E1 = 0.56, 0.70


@figure("p1-05-bean-root-cut", size=(W, H), aspect="equal",
        alt="A cross cut of a young bean root. Outside is a skin of one cell layer with some hairs. Inside it is a wide ground tissue of round cells with gaps between them. A ring of "
            "one layer of cells with dark side walls surrounds the strand in the middle. In the strand the xylem forms a cross with four arms, and a patch of phloem lies between each "
            "two arms.")
def bean_cut(c):
    c.view(0, W, 0, H)
    n = 44
    for k in (0, 6, 9, 14, 17, 20, 24, 28, 33, 35, 38):
        a = 360 / n * (k + 0.5)
        s = 0.34 if k % 3 else 0.25
        c.polygon(sh.tube(sh.spline([ray((X, Y), a, R - 0.06), ray((X, Y), a + 1.5, R + 0.5 * s), ray((X, Y), a, R + s)], 8), 0.062), fill="white", color="ink", width=0.7)
    c.polygon(oval(X, Y, R - 0.10, n=90), fill="white", color=None)
    c.shapes(cells(rings(X, Y, E1 + 0.01, R - 0.13, 4, 24, "cortex"), wall=0.012, reach=1.02, k=0.42), fill=SOFT, color=NET, width=0.6, layer=2, spline=False)
    for k in range(n):
        c.polygon(band(X, Y, R - 0.13, R, 360 / n * k + 0.5, 360 / n * (k + 1) - 0.5, n=5), fill="white", color="ink", width=0.7)
    m = 26
    for k in range(m):
        c.polygon(band(X, Y, E0, E1, 360 / m * k, 360 / m * (k + 1), n=5), fill="white", color="ink", width=0.6)
    for k in range(m):
        a = 360 / m * k
        c.path([ray((X, Y), a, E0 + 0.035), ray((X, Y), a, E1 - 0.035)], color="ink", width=2.6)
    c.shapes(cells(rings(X, Y, 0.02, E0 - 0.005, 5, 5, "strand"), wall=0.004, reach=1.1, k=0.2), fill="white", color=tint("ink", 0.55), width=0.4, layer=2, spline=False)
    bean_strand(c, X, Y, E0 * 0.94)
    lx = 3.98
    for y, words, p in ((3.24, "root hair", tuple(ray((X, Y), 53, R + 0.25))), (2.72, "skin", tuple(ray((X, Y), 33, R - 0.06))), (2.22, "cortex", tuple(ray((X, Y), 20, 1.10))), (1.72, "endodermis", tuple(ray((X, Y), -2, 0.63))),
                        (1.22, "xylem", tuple(ray((X, Y), -4, 0.42))), (0.72, "phloem", tuple(ray((X, Y), -45, 0.35)))):
        say(c, lx, y, words, pos="right")
        lead(c, (lx - 0.03, y), p)
