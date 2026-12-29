---
title: Cells in single file
---

A glass tube with a tiny hole in its wall stands in a beaker of salt water. There is one electrode inside the tube and one outside. A current flows, and all of it must pass the hole. Now the water is sucked through, and it carries cells. Each time a cell slips through the hole, the current dips. Count the dips and you have counted the cells.

Wallace Coulter filed a patent for this in August 1949, and it was granted in October 1953 [@coulter1953]. Before that a person counted cells in a small chamber under a microscope, one by one.

## Why the current falls

Salt water carries current with its ions. The skin of a living cell lets hardly any ions through. So a cell in the hole is a bit of the way that is blocked, and the current must go round it. A cell with twice the volume blocks about twice as much. The dip is a measurement of volume, as long as the cell is small compared with the hole.

::: estimate est:f7-15-one-in-the-hole (How much of the hole does a yeast cell fill?)
Say that the hole is \qty{100}{\micro m} wide and \qty{75}{\micro m} long. Its volume is
$$ \pi \times 50^2 \times 75 = 589000 $$
cubic micrometres. A yeast cell as a ball \qty{5}{\micro m} wide has about 65 cubic micrometres. That is one part in 9,000. The current falls by about a hundredth of a percent, for less than a thousandth of a second, and the machine has to see it. For yeast a narrower hole is better: the same cell then fills a larger part of it.
:::

The dip answers one question well, as @fig:f7-15-hole-and-drop (a) shows. It does not say whether the thing in the hole was a cell, a bubble or a grain of dust, and two cells that stick together count as one large cell.

::: figure fig:f7-15-hole-and-drop {fig=f7-15-hole-and-drop width=1 alt="Two drawings. (a) Salt water on both sides of a wall with one small hole. Cells pass the hole one after another, and a current flows through it. Below, the current falls for a moment with each cell, and it falls about twice as far for the one large cell. (b) A jet breaks into drops. A drop with a green cell gets a charge and is pulled sideways between two plates into its own tube. The other drops fall straight down."}
Two inventions. (a) Coulter: each cell in the hole makes the current fall, and a larger cell makes it fall farther. (b) Fulwyler: a jet breaks into drops, and the drop that holds the wanted cell is pulled aside. Drawings, not to scale.
:::

In 1965 Mack Fulwyler added something new [@fulwyler1965]. After the measurement the jet of water broke into small drops. A drop that held a cell of the wanted volume got an electric charge, and a field between two plates pulled it aside. Now you could keep the cells you had chosen. In the same year Louis Kamentsky and co-workers used light in place of current, and measured more than 500 cells in a second [@kamentsky1965]. In 1969 a group round Leonard Herzenberg sorted cells of the mouse and the hamster by their glow [@hulett1969; @herzenberg2002].

## From the stream to a dot

Machines of today seldom use a narrow hole, which cells would block. They use a stream inside a stream, as in @fig:f7-15-single-file.

::: mechanism mech:f7-15-single-file (From a crowd of cells to one dot)
1. **Line up.** The cells enter the middle of a wider stream of clean liquid. The channel narrows, all of it flows faster, and the middle is drawn out until it is hardly wider than a cell. The clean liquid keeps the cells away from the wall.
2. **Pass the light.** One cell after another crosses a laser beam. It bends some light forward by a small angle. It throws some light sideways. And dyes or glowing proteins in it give light of their own colour.
3. **Make a pulse.** The light rises and falls while the cell crosses. The machine keeps the height of the pulse, its width in time and its area. Two cells that stick together make a pulse that is no higher and about twice as wide.
4. **Become a dot.** Each passage is one line in a table, with a number for each detector. Two of the numbers put a dot into a plot. After ten thousand passages the plot shows clouds.

::: figure fig:f7-15-single-file {fig=f7-15-single-file width=1 alt="Four panels. 1: a wide stream of clean liquid narrows and presses the cells in its middle into single file. 2: a beam hits one cell; one detector sits forward, one at the side. 3: one cell gives a pulse, a stuck pair gives a pulse of the same height and about twice the width. 4: the cell is one green dot in a plot of forward light and green light."}
One cell on its way from the stream to a dot. A drawing: the cell is far too large for its stream.
:::
:::

::: definition def:f7-15-flow-cytometry (Flow cytometry) {lean="none: the name of a laboratory method"}
**Flow cytometry** measures cells one after another while a liquid carries them past a beam of light. Each particle that passes gives one set of numbers: the light that it scatters forward and to the side, and the light of each colour that it gives itself, its [[fluorescence]].
:::

A machine of this kind measures about 10,000 cells in a second [@mckinnon2018]. That is 10,000 cells, and still one culture, so for [[replication]] it counts as one. We come back to that in @sec:when-to-look-instead.

Notice the word *particle*. The table has a line for each thing that made a pulse: a cell, two cells, half a cell, a grain of dust. We call such a line an *event*. An event is what was measured. "Cell" is already a claim.

## Is forward light the size?

You will read it in many legends: forward light means size, side light means what is inside. One group tested it in the straight way. They sorted cells by light and then measured the volume of the sorted cells, in a hole of the type that Coulter made.

::: evidence ev:f7-15-is-it-size (Does forward light tell the volume of a cell?)
*Question.* Do cells that scatter more light forward have a larger volume?

*Method.* Amit Tzur and co-workers took cells of lines that grow in the laboratory. From each line they sorted the tenth of the cells with the least forward light and the tenth with the most. Then they measured the volumes in both parts, and did the same with side light [@tzur2011].

*Control.* The volume was measured by the current, a way that does not depend on light.

*Result.* On average more light meant more volume. But the two parts overlapped. In one line from the mouse, L1210, the overlap was 33 percent for forward light and 16 percent for side light. In another, FL5.12, it was 60 and 22 percent.

*Rules out.* The rule "forward light is size" for these cells. Side light was the better guide in both lines.

*Open.* Other cells and other machines. The authors write that the order of beads of known size can change from one machine to another.
:::

Why is forward light no ruler? How far light bends depends on the size of a thing, on how much it differs from water, on its shape, and on the angle that the detector sees. A dead cell has lost much of what was in it. It bends less light than a living cell of the same width.

So a plot of forward and side light tells clouds apart well, and measures volume poorly.

## Two at a time

Sometimes two cells cross the beam together by chance. How often?

::: estimate est:f7-15-pairs-by-chance (Pairs that do not stick)
Say that a cell needs 5 millionths of a second to cross the beam, and that 10,000 cells come in a second. The beam is then busy for
$$ 10000 \times 5 \times 10^{-6} = 0.05 $$
of the time. About 5 percent of the cells arrive while another is still there. With 1,000 cells in a second it is 0.5 percent. So running slowly makes fewer false pairs. Pairs that stick together stay pairs at any speed.
:::

Pairs do harm in a quiet way. A dark cell and a green cell in the beam together make one event, and it is green. Step 3 of @mech:f7-15-single-file shows the way out: the height and the width of the pulse, taken together, tell a pair from one large cell. The next section uses it.

::: check chk:f7-15-six-and-five
Two yeast cells are balls, \qty{5}{\micro m} and \qty{6}{\micro m} wide. How much larger is the dip in the current for the second one? Would you notice the difference in width by eye?
:::

::: check chk:f7-15-event-or-cell
A legend says "10,000 cells were measured". What does the machine know, and what did the authors add?
:::
