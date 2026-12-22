---
title: The limits of the rule
---

A rule is useful only when you know where it stops. In @sec:what-diffusion-can-feed a human cell could be 27 times as wide before it ran short of oxygen. So the limit is real, but most of your cells live far below it. The rule says how large a cell can be. It does not say how large a cell is.

What else holds a cell at its size? We ask two questions, one about elephants and one about yeast.

## Does food supply set the size in an elephant?

Compare how fast the two animals live. At rest, each gram of a mouse turns over about \qty{0.0151}{W}, and each gram of an Asian elephant about \qty{0.00064}{W} [@tacutu2018]. The elephant lives on a slow fire.

::: example ex:slow-fire (What the food rule predicts for an elephant)
The mouse uses more for each gram than the elephant by the factor
$$ k = \frac{\qty{0.0151}{W}}{\qty{0.00064}{W}} = \qty{24}{}. $$
By @thm:largest-fed-cell the largest radius goes as $1/\sqrt{m}$. If the use $m$ is $24$ times smaller, the radius can be $\sqrt{24} \approx 4.9$ times larger. So if food supply set the size, elephant cells could be almost five times as wide as those of a mouse.
:::

They are not. By @ev:cell-size-mammals most of them have the same size. So in these cells something else sets the size, long before food does. A model that fails a test like this is not useless. It has told us where to look next.

## What goes wrong in a cell that is too large?

The best test is to take one kind of cell and make it too large. Yeast allows it, because some yeast strains stop dividing when they are warm, but do not stop growing.

::: evidence ev:large-yeast (Does size itself harm a cell?)
*Question.* Does a cell work badly because it is large, or because of the time that it spent without dividing?

*Method.* A strain of budding yeast (*Saccharomyces cerevisiae*) has a protein for division that fails at \qty{37}{°C}. In the warm the cells stopped dividing and went on growing. In six hours their volume went from about 65 to about \qty{600}{\micro m^3}. Then the researchers cooled the cells, so that they could divide again, and watched.

*Control.* Other cells of the same strain were stopped for the same time, but kept small. They got little sugar, or a low dose of a drug that slows the making of proteins.

*Result.* The large cells were slow to start dividing again. The small ones, stopped for as long, were almost normal. From hour 1 to hour 6 the volume of the cell, without its vacuole, grew 8 times. The dissolved protein and the RNA grew only 3.6 times, so the cytoplasm became thinner. Cells with two sets of chromosomes stayed healthy to about twice the size [@neurohr2019].

*Rules out.* The time without division is not the main cause of the harm, because the small cells spent the same time.

*Open.* The result points to the DNA: one set of genes can feed only so much cytoplasm. It does not test diffusion or the surface. One paper on yeast and a few kinds of cells from mammals does not speak for all cells.
:::

@fig:neurohr shows the design and the result side by side.

::: figure fig:neurohr {fig=c1-02-neurohr width=1 alt="On the left, two rows of yeast cells over six hours at 37 degrees. In the upper row the cells swell to nine times the volume, in the lower row they stay small. On the right, a bar chart of growth from hour 1 to hour 6: volume without the vacuole 7.9 times, all protein 5.5 times, dissolved protein and RNA 3.6 times."}
Left: both rows are stopped for the same time, and only the upper one grows. Right: how much each thing grew in the large cells. The bars should have one height if the cell only became larger. They do not, so the cell became more dilute.
:::

So there is a third rule beside those of shape and time. A cell has one or two copies of most genes, and each copy can be read only so fast. When the volume grows and the DNA does not, the cell runs short of new parts. Look at the giants again with this in mind. *Caulerpa* has many nuclei. *Thiomargarita magnifica* has hundreds of thousands of copies of its genome. A long muscle cell has hundreds of nuclei.

## Large cells that wait

An egg cell is the other kind of exception. A human egg is about \qty{120}{\micro m} wide, and a frog egg more than a millimetre [@milo2015]. By our numbers a protein needs almost two hours from the centre of a frog egg to its skin. But an egg is a store. Most of its volume is food for later, it takes in little, and it has months to fill up. When the frog egg starts to live fast, it divides, twelve times, and becomes small cells.

Nerve cells and fat cells break the rule of the elephant in a milder way: they do grow with the animal. A nerve cell in a large brain has farther to reach. A fat cell is a drop of fat with a thin living coat.

And the bacterium with the tweezers? Even its living part, without the vacuole, is far larger than the size that earlier calculations had given as the limit for bacteria [@volland2022]. The calculations were not wrong about diffusion. They took a bacterium to be a full bag with one set of machines in it. The cell is built in another way.

## Cells watch their size

Cells of one kind in one place are close to one size. A cell that is born small grows for longer, or grows faster, before it divides, and a cell that is born large divides sooner. So size is controlled, and the control sits in growth and division. How an animal cell measures its own size is still an open question [@liu2022]. You meet this control again under [[cell-size-control>]] in Volume C5.

So why are cells small? Here is the honest answer in three sentences. A cell that is large, round, full and still would be short of skin, and its insides would be too slow. Cells with other shapes, with streams, with motors or with many nuclei can go beyond that size. Most cells stay far below the limit, at a size that growth, division and the DNA set.

::: check chk:rule-or-cause
A textbook says: "Cells are small because diffusion is slow." Rewrite the sentence so that it claims only what this chapter has shown.
:::

::: check chk:why-control
In @ev:large-yeast, why was it not enough to compare the large cells with cells that had never been stopped?
:::
