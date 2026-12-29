"""E4, Chapter 5, fig:e4-05-finds-and-clocks. Finds in rocks and worked-out ages of the last common ancestor of all living
eukaryotes, in million years. Finds: elalbani2010, schneider2002, porter2020, miao2024b, zhu2016, bengtson2017, gibson2018,
tang2020, brocks2023. Clocks: strassert2021 (2,386 to 1,958), betts2018 (younger than 1,840), porter2020 (1,350 to 1,050)."""

from _e4_05 import BAG, FAT, GREEN, RED, THREAD, w
from bhb.figlib import figure, tint

W, H = w(1), 3.58
X0, X1 = 1.86, 5.16


def X(t):
    return X0 + (2500 - t) / 2000 * (X1 - X0)


@figure("e4-05-finds-and-clocks", size=(W, H), aspect="equal",
        alt="A time chart from 2,500 to 500 million years ago. Above, ten finds as dots and bars, three of them hollow because they are "
            "disputed. Below, three bars for the last common ancestor of living eukaryotes: 2,386 to 1,958, younger than 1,840, and 1,350 to 1,050.")
def finds_and_clocks(c):
    c.view(0, W, 0, H)
    y, d = 3.26, 0.197
    c.text((0.02, 3.47), r"\textbf{finds in rocks}", pos="right")
    base = 0.42
    for t in range(2500, 499, -500):
        c.segment((X(t), base), (X(t), 3.38), color="muted", width=0.35)

    def row(name):
        nonlocal y
        c.text((0.02, y), name, pos="right")
        y -= d
        return y + d

    def dot(t, yy, color, hollow=False):
        c.circle((X(t), yy), 0.050, color="muted" if hollow else color, width=1.2, fill="white" if hollow else color)

    def band(a, b, yy, color, h=0.050, fill=0.35):
        c.polygon([(X(a), yy - h), (X(b), yy - h), (X(b), yy + h), (X(a), yy + h)], fill=tint(color, fill), color=color, width=0.8)

    dot(2100, row("pyrite forms, Gabon"), BAG, True)
    dot(1874, row("coils, Michigan"), BAG, True)
    yy = row("spiny bags")
    c.segment((X(1744), yy), (X(1411), yy), color=BAG, width=1.0)
    dot(1650, yy, BAG)
    dot(1635, row(r"\textit{Qingshania}"), THREAD)
    band(1625, 1560, row("large sheets, China"), THREAD, fill=0.0)
    dot(1600, row("threads, India"), RED, True)
    band(1640, 800, row("fats of simple sterols"), FAT, fill=0.65)
    dot(1047, row(r"\textit{Bangiomorpha}"), RED)
    dot(1000, row("branched green alga"), GREEN)
    band(800, 500, row("steranes, modern kind"), FAT, fill=0.10)
    y -= 0.07
    c.segment((0.02, y + 0.13), (X1, y + 0.13), color="ink", width=0.5)
    c.text((0.02, y), r"\textbf{the ancestor of all living}", pos="right")
    y -= d
    band(2386, 1958, row("genes, early camp"), "muted", h=0.062, fill=0.35)
    yy = row("genes, another study")
    c.arrow((X(1840), yy), (X(1240), yy), color="muted", width=1.6, )
    c.segment((X(1840), yy - 0.07), (X(1840), yy + 0.07), color="muted", width=1.6)
    band(1350, 1050, row("rocks, late camp"), "muted", h=0.062, fill=0.35)
    c.segment((X0, base), (X1, base), color="ink", width=0.8)
    for t in range(2500, 499, -500):
        c.segment((X(t), base), (X(t), base - 0.05), color="ink", width=0.8)
        c.text((X(t), base - 0.15), f"{t:,}" if t > 999 else str(t), pos="center")
    c.text(((X0 + X1) / 2, 0.09), "million years ago", pos="center")
