"""M2, Chapter 2, fig:m2-02-opening-plate. A desk from above: a school book open at ATP, two pairs of magnets, a pencil."""

from _m2_02 import inch, math, np, phosphate, w
from bhb.figlib import BACK, figure

W, H = w(1), 3.3
WOOD, GRAIN, PAPER, EDGE, COVER = "#C99B6B", "#B08050", "#FBF7EC", "#CFC4AA", "#3E5C76"
RED, BLUE, FLASH, WORDS = "#B5362B", "#2F5D8C", "#F2C230", "#B9B2A2"


def magnet(c, at, angle, long=0.92, high=0.27):
    """A bar magnet seen from above, one half red and one half blue; gives back the two ends."""
    a = math.radians(angle)
    u, v = np.array([math.cos(a), math.sin(a)]), np.array([-math.sin(a), math.cos(a)])
    p = np.asarray(at, float)

    def box(s, t, k):
        return [p + s * u - k * v, p + t * u - k * v, p + t * u + k * v, p + s * u + k * v]

    shade = np.array([0.035, -0.045])
    c.polygon([q + shade for q in box(-long / 2, long / 2, high / 2)], fill="#8A5F36", color=None)
    c.polygon(box(-long / 2, 0, high / 2), fill=RED, color="ink", width=0.7)
    c.polygon(box(0, long / 2, high / 2), fill=BLUE, color="ink", width=0.7)
    for s in (-0.44 * long, 0.40 * long):  # a light edge, so that the bar looks solid
        c.path([p + s * u + 0.3 * high * v, p + (s + 0.04 * long) * u + 0.3 * high * v], color="white", width=1.2)
    return p - long / 2 * u, p + long / 2 * u


@figure("m2-02-opening-plate", size=(W, H), aspect="equal",
        alt="A wooden desk. An open school book shows on its left page a chain of three phosphates with a bond that breaks, and on its right page a yellow flash with a "
            "question mark. In front of the book lie two bar magnets that touch, one red and one blue. Two more magnets lie apart, with an arrow that pulls between them. "
            "A pencil lies at the side.")
def plate(c):
    c.view(0, W, 0, H)
    inch(c)
    c.polygon([(0, 0), (W, 0), (W, H), (0, H)], fill=WOOD, color=None, layer=BACK)
    for k, y in enumerate((0.82, 1.66, 2.48)):
        c.path([(0, y), (W, y)], color=GRAIN, width=1.1, layer=BACK)
    rng = np.random.default_rng(2)
    for _ in range(26):
        x, y = rng.uniform(0, W - 0.9), rng.uniform(0.06, H - 0.06)
        t = np.linspace(0, rng.uniform(0.5, 0.9), 5)
        c.spline(np.stack([x + t, y + 0.012 * np.sin(5 * t + x)], axis=1).tolist(), color=GRAIN, width=0.5, layer=BACK)

    # the book
    m, lo, hi, half = 2.42, 1.14, 3.12, 1.92
    c.polygon([(m - half - 0.02, lo - 0.10), (m + half + 0.10, lo - 0.10), (m + half + 0.10, hi - 0.02), (m - half - 0.02, hi - 0.02)], fill="#8A5F36", color=None)
    c.polygon([(m - half - 0.06, lo - 0.05), (m + half + 0.06, lo - 0.05), (m + half + 0.06, hi + 0.05), (m - half - 0.06, hi + 0.05)], fill=COVER, color="ink", width=0.8)
    for s in (-1, 1):
        for k in (2, 1, 0):  # three sheets, the lower ones a little wider
            t = np.linspace(0, 1, 9)
            x = m + s * t * (half - 0.03 * (2 - k))
            rise = 0.07 * np.sin(math.pi * t) * (1 - 0.35 * t)
            top = np.stack([x, hi - 0.02 * k + rise - 0.05], axis=1)
            low = np.stack([x, lo + 0.03 - 0.0 * k + rise * 0.8], axis=1)
            c.path([*top.tolist(), *low[::-1].tolist()], fill=PAPER, color=EDGE, width=0.7, closed=True)
    c.path([(m, lo + 0.03), (m, hi - 0.05)], color="#A79C82", width=1.6)
    for x0 in (m - half + 0.20, m + 0.20):  # lines of print
        for k in range(4):
            y = lo + 0.24 + 0.115 * k
            c.path([(x0, y), (x0 + (0.85 if k == 0 else 1.45), y)], color=WORDS, width=2.0)

    # left page: the chain, and the last bond that breaks
    y = 2.42
    xs = [m - 1.66, m - 1.02, m - 0.56]
    c.path([(xs[1], y), (xs[2], y)], color="ink", width=2.0)
    c.path([(xs[2], y), (m - 0.18, y)], color="ink", width=2.0)
    c.path([(xs[0], y), (xs[0] + 0.24, y)], color="ink", width=2.0)
    c.path([(xs[1], y), (xs[1] - 0.24, y)], color="ink", width=2.0)
    x = (xs[0] + xs[1]) / 2
    c.path([(x - 0.02, y + 0.20), (x + 0.03, y + 0.07), (x - 0.03, y - 0.05), (x + 0.02, y - 0.20)], color=RED, width=1.6)
    for p in xs:
        phosphate(c, (p, y), r=0.15, color=BLUE, fill="#C9D6E4")

    # right page: a flash and a question mark
    fx, fy = m + 0.72, 2.42
    star = [(fx + r * math.cos(t), fy + r * math.sin(t)) for t, r in
            zip(np.linspace(0, 2 * math.pi, 20, endpoint=False), [0.40, 0.22] * 10, strict=True)]
    c.polygon(star, fill=FLASH, color="#C48F10", width=0.8)
    c.text((m + 1.42, fy), r"\textbf{?}", pos="center", size="LARGE")

    # the magnets
    magnet(c, (0.76, 0.52), 0)
    magnet(c, (1.68, 0.52), 0)
    _, e1 = magnet(c, (2.98, 0.52), 0)
    e2, _ = magnet(c, (4.62, 0.52), 0)
    c.arrow(tuple(e2 + (-0.05, 0.0)), tuple(e1 + (0.09, 0.0)), color="ink", width=2.0)

    # the pencil
    a, b = np.array([4.98, 3.06]), np.array([4.70, 1.12])
    u = (b - a) / np.linalg.norm(b - a)
    v = np.array([-u[1], u[0]]) * 0.055
    tip = b + 0.0 * u
    neck, end = b - 0.20 * u, a
    s = np.array([0.04, -0.03])
    c.polygon([end + v + s, neck + v + s, tip + s, neck - v + s, end - v + s], fill="#8A5F36", color=None)
    c.polygon([end + v, neck + v, neck - v, end - v], fill="#E0A72E", color="ink", width=0.7)
    c.path([end, neck], color="#B9831B", width=1.0)
    c.polygon([neck + v, tip, neck - v], fill="#F0D9B5", color="ink", width=0.7)
    c.polygon([tip - 0.07 * u + 0.35 * v, tip, tip - 0.07 * u - 0.35 * v], fill="ink", color="ink", width=0.4)
    c.polygon([end + v, end - v, end - v - 0.13 * u, end + v - 0.13 * u], fill="#D98880", color="ink", width=0.7)
