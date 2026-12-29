"""F9, Chapter 11, fig:f9-11-timeline (Section 4). 1929 to 1965 in equal steps: above what was done to people, below offices and orders."""

from _f9_11 import rect, w, words
from bhb.figlib import figure, tint

Y0, Y1 = 1929, 1965
L, R, Y = 0.75, 15.25, 4.35


def X(year):
    return L + (R - L) * (year - Y0) / (Y1 - Y0)


# (year, height of the words, lines, middle of the words)
ABOVE = [(1932.5, 5.75, ["arrests at the", "institute, from 1932"], 2.15), (1940.6, 8.1, ["Vavilov arrested,", "August 1940"], 4.0),
         (1941.57, 9.35, ["Karpechenko shot,", "July 1941"], 6.0), (1943.07, 8.1, ["Vavilov dies in", "prison, January 1943"], 8.75),
         (1948.7, 5.75, ["teachers dismissed,", "autumn 1948"], 10.6)]
BELOW = [(1931.3, 2.9, ["order to vernalise,", "1931"], 1.95), (1938.15, 1.55, ["Lysenko president of", "the academy, 1938"], 4.5),
         (1948.59, 2.9, ["session of", "August 1948"], 8.65), (1955.65, 1.55, ["Vavilov's name", "cleared, 1955"], 11.4),
         (1964.79, 2.9, ["support ends,", "October 1964"], 14.05)]


@figure("f9-11-timeline", size=(w(1), 3.35), aspect="equal",
        alt="A time line from 1929 to 1965 in equal steps. Above: arrests from 1932, academy members shot 1936 to 1938, "
            "Vavilov arrested 1940, Karpechenko shot 1941, siege 1941 to 1944, Vavilov dies 1943, teachers dismissed "
            "1948. Below: order to vernalise 1931, Lysenko president 1938, session of 1948, Vavilov's name cleared 1955, "
            "support ends 1964.")
def timeline(c):
    c.view(0, 15.87, 0, 10.05)
    for y, h, t, x in ABOVE:
        c.path([(X(y), Y), (X(y), h - 0.95 if abs(x - X(y)) < 1.7 else h)], color="accent", width=0.8)
        words(c, x, h - 0.45, t, color="ink")
    for y, h, t, x in BELOW:
        c.path([(X(y), Y), (X(y), h + 0.05)], color="muted", width=0.8)
        words(c, x, h - 0.45, t, color="ink")
    # spans
    rect(c, X(1936), Y + 0.12, X(1939), Y + 0.42, fill=tint("accent", 0.45), color="accent", width=0.7)
    rect(c, X(1941.69), Y + 0.12, X(1944.07), Y + 0.42, fill=tint("accent", 0.75), color="accent", width=0.7)
    words(c, X(1937.4) - 0.35, 6.55, ["12 of the academy", "shot, 1936 to 1938"], color="ink")
    c.path([(X(1937.5), Y + 0.42), (X(1937.5), 6.0)], color="accent", width=0.8)
    words(c, X(1943.07) + 1.2, 6.6, ["siege,", "1941 to 1944"], color="ink")
    c.path([(X(1943.6), Y + 0.42), (X(1943.6), 6.05)], color="accent", width=0.8)
    # the axis
    c.path([(X(Y0) - 0.35, Y), (X(Y1) + 0.45, Y)], color="ink", width=1.1, arrow="->")
    for y in range(1930, 1966, 5):
        c.path([(X(y), Y - 0.13), (X(y), Y + 0.13)], color="ink", width=0.9)
        if y % 10 == 0:
            words(c, X(y), Y - 0.45, [str(y)])
    for y, *_ in ABOVE:
        c.circle((X(y), Y + 0.1), 0.13, fill="accent", color="accent", width=0.5)
    for y, *_ in BELOW:
        c.circle((X(y), Y - 0.1), 0.13, fill="white", color="ink", width=1.0)
