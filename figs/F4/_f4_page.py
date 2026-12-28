"""A page in inches, a plot in a box of the page, and a chapter map, for the figures of F4, Chapters 12, 13 and 15.

On a page one unit is one inch of the print, so a gap between two labels keeps its size in both languages. A plot
takes its values in the units of the data: plot() gives a ph.Frame, and the frame does the only scaling there is.
"""

from bhb.figlib import physics as ph
from bhb.figlib import tint

PAD = 0.12                 # inches, the two margins of the canvas together
LINE = 0.155               # inches from one line of words to the next


def page(c, width, height):
    """Fix the window of a canvas with aspect="equal", so that one unit is one inch. Gives the inner width and
    height."""
    c.view(0, width - PAD, 0, height - PAD)
    return width - PAD, height - PAD


def words(c, x, y, lines, pos="center", color="ink"):
    """Lines of words, the first at the height y and each next one below it."""
    for k, line in enumerate(lines):
        c.text((x, y - LINE * k), line, pos=pos, color=color)


def plot(c, xr, yr, box, xlabel="", ylabel="", xticks=(), yticks=(), yticklabels=None, over=0.13):
    """The axes of a plot whose data range xr by yr fills the box (x0, y0, x1, y1) of the page. The name of the x
    axis is centred under it, the name of the y axis stands over its arrow. No x ticks and no name of the x axis:
    the x axis has groups, so it is a line with no arrow. Gives the frame: frame(x, y) is a point of the data."""
    f = ph.Frame(c, xr, yr, box=box)
    x0, y0, x1, y1 = box
    if xticks or xlabel:
        c.segment((x0, y0), (x1 + over, y0), width=0.5, arrow="->")
    else:
        c.segment((x0, y0), (x1, y0), width=0.5)
    for t in xticks:
        p = f(t, yr[0])
        c.tick(p, (0, 1))
        c.label(p, f"{t:g}", pos="below", size="footnotesize", gap=2.6, tick=True)
    if xlabel:
        c.text(((x0 + x1) / 2, y0 - (0.27 if xticks else 0.12)), xlabel)
    if ylabel or yticks:
        c.segment((x0, y0), (x0, y1 + over), width=0.5, arrow="->")
    for k, t in enumerate(yticks):
        p = f(xr[0], t)
        c.tick(p, (1, 0))
        c.label(p, yticklabels[k] if yticklabels else f"{t:g}", pos="left", size="footnotesize", gap=2.6, tick=True)
    if ylabel:
        c.text((x0 - 0.1, y1 + over + 0.1), ylabel, pos="right", gap=0)
    return f


def area(f, fn, x0, x1, n=80):
    """The outline of the area under y = fn(x) from x0 to x1, in the frame f."""
    return [f(x0, 0.0), *f.fn(fn, x0, x1, n), f(x1, 0.0)]


def chapter_map(c, width, height, stops):
    """The path of a chapter: for each stop an icon in a circle, its number, a dot on the path and its title. The
    sizes are those of the map of Chapter 14. An icon draws inside 0.2 inches of its centre."""
    wid, hei = page(c, width, height)
    step, radius = 0.963, 0.255
    top = hei - radius - 0.01
    path = top - 0.54
    c.segment((0.05, path), (wid - 0.02, path), color="muted", width=1.2, arrow="->")
    for k, (icon, title) in enumerate(stops):
        x = wid / 2 + step * (k - (len(stops) - 1) / 2)
        c.circle((x, top), radius, color="muted", width=0.8, fill=tint("ink", 0.95))
        icon(c, x, top)
        c.text((x, path + 0.135), str(k + 1), color="muted")
        c.point((x, path), r=2.2)
        words(c, x, path - 0.165, title)
