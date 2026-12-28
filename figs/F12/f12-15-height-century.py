"""F12, Chapter 15, fig:f12-15-height-century (section 2). Mean height at the age of 18 by year of birth: NCD-RisC, eLife 2016, file of the 200 countries, every tenth year from 1896."""

from _f12_15 import say, w
from bhb.figlib import figure

W, H = w(1), 3.30
YEARS = list(range(1896, 1997, 10))
KOR_W = [142.2, 144.7, 147.2, 149.9, 152.8, 155.4, 157.4, 159.1, 160.5, 161.5, 162.3]
KOR_M = [159.8, 161.1, 162.5, 164.1, 165.8, 167.5, 169.4, 171.5, 173.3, 174.4, 174.9]
VNM_W = [144.8, 145.9, 147.0, 148.3, 150.2, 152.0, 153.3, 153.5, 153.3, 153.3, 153.6]
VNM_M = [155.3, 156.6, 157.9, 159.1, 160.3, 161.6, 162.9, 163.2, 163.2, 163.7, 164.4]
X0, X1, Y0, Y1 = 0.48, W - 1.52, 0.50, H - 0.30


def px(t):
    return X0 + (X1 - X0) * (t - 1890) / 110


def py(v):
    return Y0 + (Y1 - Y0) * (v - 140) / 40


@figure("f12-15-height-century", size=(W, H), aspect="equal",
        alt="A chart of the mean height of young adults by year of birth, from 1896 to 1996. Women in South Korea rise from 142 to 162 centimetres and men there from 160 to 175. Women in Viet Nam "
            "rise from 145 to 154 and men from 155 to 164. The two lines of Viet Nam are nearly flat for births between 1956 and 1986.")
def chart(c):
    c.view(0, W, 0, H)
    for v in (140, 150, 160, 170, 180):
        c.segment((X0, py(v)), (X1, py(v)), color="light" if v > 140 else "ink", width=0.6 if v > 140 else 0.9)
        say(c, X0 - 0.07, py(v), str(v), pos="left")
    c.segment((X0, Y0), (X0, Y1), color="ink", width=0.9)
    say(c, 0.02, H - 0.10, "mean height, cm", pos="right")
    for t in (1900, 1920, 1940, 1960, 1980, 2000):
        c.segment((px(t), Y0), (px(t), Y0 - 0.05), color="ink", width=0.9)
        say(c, px(t), Y0 - 0.16, str(t))
    say(c, (X0 + X1) / 2, Y0 - 0.38, "year of birth")
    for data, color, full, words, dy in ((KOR_M, "accent", True, "South Korea, men", 0.0), (VNM_M, "ink", False, "Viet Nam, men", 0.07), (KOR_W, "accent", True, "South Korea, women", -0.07),
                                         (VNM_W, "ink", False, "Viet Nam, women", 0.0)):
        c.path([(px(t), py(v)) for t, v in zip(YEARS, data, strict=True)], color=color, width=1.4)
        for t, v in zip(YEARS, data, strict=True):
            c.circle((px(t), py(v)), 0.036, fill=color if full else "white", color=color, width=1.1)
        say(c, X1 + 0.02, py(data[-1]) + dy, words, pos="right", color=color)
