# Figures

A figure of Biology 3.0 is a short Python program in `figs/<code>/`. The program draws with `bhb.figlib`, the figure library of biology-agent, and `bhb figs` writes the picture beside the program. The other source of a picture is a real image with an open licence ([images.md](images.md)). There is no third source: no picture comes from an image generator, and nobody copies a figure by hand from a book or a paper (K12).

This page gives the steps, the rules of a biology figure, and one example for each main kind. The full reference of the library is `docs/figures.md` of tamnd/biology-agent. The reasons are in [plan/42-figures-and-code.md](plan/42-figures-and-code.md). How many pictures a chapter needs is in [writing.md](writing.md), section 10.

The mark **from bhb 0.3.0** stands beside each part that the library does not have yet: the parts library (`bhb.figlib.bio`), molecules (`bhb.figlib.mol`), trees (`bhb.figlib.tree`), maps (`bhb.figlib.maps`), and the strips. Until then a program draws these with the canvas, as the examples below do.

## A first figure

Two cells at one scale, with a scale bar:

```python
"""C1, Chapter 1, fig:two-cells. A red blood cell and a bacterium at one scale. Lengths in micrometres."""

from bhb.figlib import HALF, figure
from bhb.figlib import physics as ph

RED, ROD = 7.5, (2.0, 0.8)        # the width of a red blood cell; the length and width of E. coli


@figure("c1-01-two-cells", size=(HALF, 1.8),
        alt="A red blood cell is a disc almost four times as wide as an E. coli cell is long.")
def two_cells(c):
    c.circle((0, 0), RED / 2)
    c.circle((0, 0), RED / 5, color="muted")
    x, (w, h) = 5.5, ROD
    c.rounded_rect(x, -h / 2, x + w, h / 2, 0.39, color="accent")
    c.segment((3.5, -3.6), (8.5, -3.6), width=2.4)
    c.label((6.0, -3.6), r"5\ \mathrm{\mu m}", pos="above")
```

The canvas uses the units of the drawing, and here one unit is one micrometre. So the sizes in the program are the true sizes, and the scale bar is right by construction. Use `assert` to check each number that the text gives.

## Set up

1. Run the `bhb` that `EDITION` pins, with `uvx` (`uvx --python 3.14 --from git+https://github.com/tamnd/biology-agent@<agent_version> bhb`). Do not use the `bhb` of main: it has checks and code that are in no release.
2. Put the program in `figs/<code>/`. Name the figure `<code in lower case>-<chapter>-<name>`, as `c1-02-cube-strip`. A helper that the programs of one chapter share goes in a file whose name starts with `_`, as `figs/C1/_c1_02.py`.
3. Start the program with a docstring that names the place of the figure, as above.
4. Run `bhb figs --volume C1`. It draws the figures that changed into `.cache/figs/C1/` for the build, and writes `figs/C1/<name>.svg` beside each program.
5. Look at the SVG. Compare it with a reference: the parts, their places, their sizes. Fix labels that overlap. A wrong figure is worse than no figure.
6. Run `bhb figs --volume C1 --lang vi` for the Vietnamese pictures (see below), then `bhb check --volume C1`.
7. Commit the program, its SVG, its sidecar and its `.vi.svg` together.

The text uses the figure with a figure block ([content-format.md](content-format.md), section 5): `::: figure fig:two-cells {fig=c1-01-two-cells width=0.5}`. The PDF and the web pages take the picture from the cache.

## The rules of a biology figure

**Size and scale**

- A picture of a real thing has a scale bar, or its caption says "Not to scale".
- Parts in one drawing have their true sizes beside each other. When a part is drawn too large, the caption says which one.
- A drawing in a tidy, empty cell says that it leaves out the crowd. Each volume on cells has at least one picture with the true crowding.

**Right forms**

- The DNA helix is right-handed, with a wide groove and a narrow one.
- Blood without much oxygen is dark red, not blue. If a figure uses blue for veins, the caption says that it is a sign and not the colour.
- A drawing says what it is a model of. No cell, body or flower is typical.
- The outline of a part comes from a structure, a micrograph or an anatomy reference. The program names it in a comment.
- People in pictures have different ages, sexes and skin colours. A sign of disease on the skin is shown on dark and on light skin.

**Colour**

- One accent. The part that the text speaks about is in the accent, the rust red A1381B of the site. The rest is in ink and grey.
- A figure with several series uses the series colours, `series1` to `series5`. The library does not allow the accent and the series colours in one figure.
- Colour is never the only sign. Give each part a shape, a pattern, a dash or a label too. Never set red against green with no other mark. Look at the figure in grey.
- DNA, RNA, protein, membrane, energy carriers, water and signals each get one colour family in all volumes (from bhb 0.3.0).
- The caption of a micrograph says which colours are real, which are stains, and which a computer added.

**Words**

- Labels are math, as `"r"` or `r"10\ \mathrm{nm}"`. A label with words uses `c.text`, and its Vietnamese form is in the sidecar.
- Take each word from the glossary, so that one part has one name in all volumes.
- A figure has few labels. Seven are enough for most readers.
- Each figure has alt text that says what the picture teaches: `@figure(..., alt="...")`.
- The caption says what to look at.

**Print**

- Sizes are in inches at print size: `FULL` (5.3), `WIDE` (4.25), `HALF` (2.6) and `MARGIN` (1.5) for the width, and at most 3.6 for the height.
- Labels are 9 point and tick numbers 8 point at print size (F007 checks this). Do not shrink a figure with `width=`. Draw it at its size.

## The canvas in short

| Call | What it draws |
| --- | --- |
| `c.segment(p, q)`, `c.polyline(pts)`, `c.path(pts, closed=True)` | Lines and outlines |
| `c.curve(pts)`, `c.function(f, x0, x1)` | A smooth line, in the accent |
| `c.circle(p, r)`, `ph.ellipse(c, p, a, b, angle)`, `c.rounded_rect(x0, y0, x1, y1, r)` | Cells, vesicles, proteins, rods |
| `c.polygon(pts, fill=...)`, `c.region(pts, k=...)` | Filled areas; `k` near 1 is pale |
| `c.arrow(p, q)`, `c.helper(p, q)` | Motion or cause; a dashed help line |
| `c.points(pts)`, `c.point(p, "A")` | Molecules, individuals, data |
| `c.label(p, "x", pos="above")`, `c.text(p, "nucleus")`, `c.brace(p, q, "L")` | Math, words, a brace with a label |
| `ph.dimension(c, p, q, "d")` | A double arrow for a length |
| `ph.battery`, `ph.resistor`, `ph.capacitor`, `ph.wire` | The electric circuit of a membrane |

The module `bhb.figlib.physics` keeps the name that it has in Physics 3.0. Biology uses its plots, its scale marks and its circuits.

## A mechanism strip

A strip is the main teaching picture of the handbook. It has three to eight panels. One thing changes from one panel to the next. What moves has an arrow, what changes is in the accent, and the rest is quiet. The caption or the text says what drives each step, how long it takes, and how many parts there are, when that is known.

This strip shows molecules that spread by chance:

```python
"""C1, Chapter 2, fig:spread-strip. Dye molecules spread by chance. A simulated picture, not to scale."""

import numpy as np

from bhb.figlib import FULL, figure


@figure("c1-02-spread-strip", size=(FULL, 1.7), panels=3,
        alt="Three boxes. Sixty molecules start in the left third, then spread, and at last fill the box evenly.")
def spread_strip(*panels):
    rng = np.random.default_rng(2148)              # a fixed seed: the picture is the same each time
    p = rng.uniform((0.1, 0.1), (1.0, 1.9), size=(60, 2))
    for number, (c, steps) in enumerate(zip(panels, (0, 60, 3000), strict=True), start=1):
        for _ in range(steps):
            p = p + rng.normal(0, 0.06, p.shape)
            p = np.abs(p)                          # the walls turn a molecule back
            p = np.where(p > (3, 2), 2 * np.array((3, 2)) - p, p)
        c.rounded_rect(0, 0, 3, 2, 0.1)
        c.points(p, color="accent")
        c.label((0, 2), str(number), pos="above")
        c.caption = ("start", "later", "at the end")[number - 1]
```

`bhb` 0.1.0 sets the letters (a), (b), (c) under the panels. The steps of a `mechanism` block have numbers, so the program writes the number in each panel. The strips of bhb 0.3.0 do this by themselves and check that the panels agree with the steps. On the site a strip can play slowly, and the reader can stop it, step it and turn it back. In print it is complete without the motion.

## A molecule

From bhb 0.3.0, a protein or a complex is drawn from its coordinates in the Protein Data Bank, and the caption gives the entry code. A small molecule is drawn from its line notation (SMILES), so that a program checks the structure. A generic shape stands for a protein only when its form does not matter, and the caption says so.

A program that draws a helix by itself tests its hand. Seen from the side, the front strands of a right-handed helix rise from the lower left to the upper right:

```python
"""M4, Chapter 1, fig:right-hand. The two strands of DNA from the side. Lengths in nanometres."""

import numpy as np

from bhb.figlib import MARGIN, figure

RADIUS, PITCH, SHIFT = 1.0, 3.4, np.radians(140)   # SHIFT makes one groove wide and one narrow


def strand(turn, shift=0.0):
    """x, the depth towards the viewer, and the height z of a right-handed strand."""
    t = 2 * np.pi * turn + shift
    return RADIUS * np.cos(t), -RADIUS * np.sin(t), PITCH * turn


@figure("m4-01-right-hand", size=(MARGIN, 3.0), alt="Two strands of DNA. The strands in front rise to the right.")
def right_hand(c):
    for shift, colour in ((0.0, "accent"), (SHIFT, "ink")):
        for a in np.arange(0, 2, 0.02):
            (x0, d0, z0), (x1, d1, z1) = strand(a, shift), strand(a + 0.02, shift)
            front = d0 + d1 > 0
            if front and abs(x0) < 0.9:
                assert x1 > x0 and z1 > z0         # the hand of the helix
            c.segment((x0, z0), (x1, z1), color=colour, width=2.2 if front else 0.7)
    c.segment((1.5, 0), (1.5, 1), width=2.0)
    c.label((1.5, 0.5), r"1\ \mathrm{nm}", pos="right")
```

## A tree

- The tips are at the right or at the top, and the lines between two nodes are times or changes. Say which one, and give the axis.
- A living species is never at a node.
- Turn some trees at their nodes, so that people are not always at the end.
- Give the support of each branch, or say that the source gives none.
- The program reads a tree file in the Newick form from `data/`. A tree typed in the program names its source.

```python
"""E3, Chapter 1, fig:great-apes. Times from Perelman and others 2011, in millions of years."""

from bhb.figlib import WIDE, figure

# a tip is a word; a node is (its time, one side, the other side)
TREE = (16.5, "orangutans", (8.3, (6.6, "people", (2.2, "chimpanzees", "bonobos")), "gorillas"))


@figure("e3-01-great-apes", size=(WIDE, 2.2), aspect="auto",
        alt="A tree with a time axis. Chimpanzees and bonobos are closest, then people, gorillas and orangutans.")
def great_apes(c):
    tips = []

    def draw(node):
        if isinstance(node, str):
            tips.append(node)
            y = -float(len(tips))
            c.text((0.2, y), node, pos="right")
            return 0.0, y
        time, *sides = node
        ends = [draw(s) for s in sides]
        for t, y in ends:
            assert t < time                        # a node is older than all that comes from it
            c.segment((-time, y), (-t, y))
        c.segment((-time, ends[0][1]), (-time, ends[1][1]))
        return time, sum(y for _, y in ends) / 2

    draw(TREE)
    c.segment((-16, -6), (0, -6), color="muted")
    for t in (15, 10, 5, 0):
        c.label((-t, -6), str(t), pos="below", color="muted")
    c.text((0.2, -6), "million years ago", pos="right", color="muted")
```

In this tree gorillas stand at the end and people do not. The relations are the same as in a tree with people at the end.

## A plot of data

- Show each value when there are fewer than about 100. A bar with no points never stands for a small sample.
- Show the uncertainty. The caption gives the number of samples, and says whether the bars are a standard deviation, a standard error or an interval.
- Say whether the points are different animals, cells of one animal, or repeats.
- Give each axis its quantity and its unit. An axis that does not start at zero, or that is logarithmic, says so.
- Read the numbers from `data/<code>/<name>/extract/`. Do not type them.

Use `aspect="auto"`, so that each axis has its own scale. `ph.plot_frame` draws the axes with units and ticks, `ph.errorbars` the points with their bars, `ph.linear_fit` a fit by weighted least squares, and `ph.fit_line` its line. `ph.Frame` puts a plot in a part of a drawing, so that a cell and its graph share one figure. The program below shows these calls.

## The output of a simulation

A simulation in `sims/<code>/<name>/` writes CSV or JSON files into its `out/` folder. `ph.read_table(path)` reads a CSV file with a header row into a map from the name of each column to its numbers. Lines that start with `#` are comments.

```python
"""C1, Chapter 2, fig:walk-spread. The spread of random walkers, simulated, beside the exact line."""

import os

from bhb.figlib import WIDE, figure
from bhb.figlib import physics as ph

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "sims", "C1", "walk", "out")


@figure("c1-02-walk-spread", size=(WIDE, 2.4), aspect="auto",
        alt="The mean square distance of simulated walkers grows in proportion to the time, on the exact line.")
def walk_spread(c):
    run = ph.read_table(os.path.join(OUT, "spread.csv"))
    ph.plot_frame(c, 0, 10, 0, 22, x="t", xunit="s", y=r"\langle x^2 \rangle", yunit=r"\mu m^2",
                  xticks=[0, 5, 10], yticks=[0, 10, 20])
    c.function(lambda t: 2 * t, 0, 10)
    ph.errorbars(c, run["t"], run["mean_square"], run["error"])
```

The caption of such a figure says "simulated". The cache follows the program and its helpers, not the data. After a new run, draw the figure again with `bhb figs --volume C1 --force`, and commit the output and the picture together.

## The labels in Vietnamese

A program keeps its English labels. The Vietnamese labels of `figs/<code>/<name>.py` are in `i18n/vi/figs/<code>/<name>.yaml`, a map from each English label to its translation. Take the terms from `i18n/vi/glossary.yaml`. The alt text is in the map too.

```yaml
# The labels of figs/E3/e3-01-great-apes.py in Vietnamese.
people: người
gorillas: khỉ đột
orangutans: đười ươi
million years ago: triệu năm trước
```

Write each label as `bhb check --lang vi` prints it in I006, with its math as it is. `bhb figs --volume E3 --lang vi` draws each figure that has a sidecar again and writes `<name>.vi.svg` beside the English picture. The decimal point of each number becomes a decimal comma by itself. So a figure with numbers and no words needs a sidecar too. A file with only a comment line is enough.
