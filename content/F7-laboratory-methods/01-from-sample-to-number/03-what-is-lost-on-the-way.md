---
title: What is lost on the way
---

Pour honey from one jar into another. A film stays on the glass. Pour it into a third jar, and another film stays there. Nobody spilled anything, and still the third jar holds less than the first. Proteins stick to walls too, and to filters, beads and rubble.

## Losses multiply

Each step hands on a part of what it got. This part has a name.

::: definition def:f7-01-recovery (Recovery of a step) {lean="none: the name of a measured share"}
The **recovery of a step** is the amount of a substance after the step divided by the amount before it. It is a number from 0 to 1, and it is often given in percent.
:::

A table of a purification calls the same share the *yield* (@def:m1-03-protein-purification).

::: example ex:f7-01-three-steps (Three good steps leave half)
A sample holds 100 units of a protein. It goes through three steps: the cells are opened, the rubble is spun down, and the proteins cross from the gel to the sheet. Each step has a recovery of 0.80.

After the first step $100 \times 0.80 = 80$ units are left. The second step takes its 20 percent from these 80, so $80 \times 0.80 = 64$ are left. After the third step it is $64 \times 0.80 = 51.2$. In one line:
$$ 0.80 \times 0.80 \times 0.80 = 0.512. $$

Three steps that each keep 80 percent leave 51 percent. *The common slip* is to add the losses, 20 and 20 and 20, and to say that 40 percent are left. But each step can only lose from what still arrives.
:::

With ten such steps $0.80^{10} = 0.107$ would be left, about a tenth. So a good method is often a short one.

## An equal loss does less harm

Half of the protein is gone, and the poster in the corridor says nothing of it. Is the graph wrong? Not for that reason. It compares two groups, and both have lost.

::: proposition prop:f7-01-equal-loss (An equal recovery drops out of the ratio)
Let two samples hold the amounts $a$ and $b$ of a substance, both above zero. Let each go through the same steps, and let each step have the same recovery for both samples, above zero. Then the ratio of the two amounts at the end is the same as at the start, $b/a$.
:::

::: proof
Take the first step, with the recovery $r$. It leaves $r\,a$ of the first sample and $r\,b$ of the second. Their ratio is $(r\,b)/(r\,a) = b/a$, for the same factor stands above and below. So the first step has not changed the ratio. The next step starts with two amounts in this ratio and leaves it unchanged for the same reason, and so does each step after it.
:::

::: example ex:f7-01-equal-and-unequal (The same loss, and one that is not the same)
*Example with made-up numbers.* Cool cells hold 100 units of X and warm cells 300. The true ratio is 3.0.

*Equal.* All three steps keep 0.80 in both. At the end there are $100 \times 0.512 = 51.2$ and $300 \times 0.512 = 153.6$ units. The ratio is $153.6/51.2 = 3.0$. Half of the protein is lost and the answer is right.

*Not equal.* The walls of the warm yeast are tougher, so the first step keeps only 0.60 of its protein. Now the warm sample ends with $300 \times 0.60 \times 0.80 \times 0.80 = 115.2$ units, and the ratio is
$$ 115.2/51.2 = 2.25. $$
The yeast is the same in both cases. Only the opening differs, and the message has shrunk from 3.0 to 2.25.

*Not equal, and no difference at all.* Let both kinds of cell hold 100 units, and let the recovery be 0.80 for one and 0.40 for the other. Then you see $80/40 = 2$. A difference appears where there is none.
:::

@fig:f7-01-losses draws the first two cases. In the last pair of columns of each panel, look how many times one goes into the other.

::: figure fig:f7-01-losses {fig=f7-01-losses width=1 alt="Pairs of columns at the start and after each of three steps. Panel a: the cool sample goes from 100 to 80, 64 and 51, the warm one from 300 to 240, 192 and 154. The ratio stays 3.0. Panel b: the cool sample is the same, the warm one goes from 300 to 180, 144 and 115, and the ratio falls to 2.25."}
Units of protein X at the start and after opening, spinning and crossing over. (a) Both samples lose the same share, and the ratio stays 3.0. (b) The warm cells open less well, and the ratio falls to 2.25. Example with made-up numbers.
:::

The graph from (b) looks as tidy as the one from (a). All three warm flasks were hard to open, so they agree with each other, and the bars give no warning.

## A loss that is a fixed amount

Some losses are no share. A plastic wall has a certain number of places where a protein can stick, and when they are full it takes no more. Say that a tube always swallows 20 units. Then the cool sample keeps $100 - 20 = 80$ and the warm one $300 - 20 = 280$, and the ratio is $280/80 = 3.5$. The weak sample suffers most.

With a tenth of the material, 10 and 30 units, the wall takes everything from the first tube. The result says "no protein in cool cells", and in truth too little was there to survive the tube. So laboratories often add much of a harmless protein, such as that of egg white, to a weak solution. It fills the sticky places first.

## Two ways to catch a loss

How can you know a recovery, if you see only the end?

*Add a known amount.* Add 50 units of pure protein X to a share of the sample at the start and leave another share as it is. If the first gives 26 units more at the end, then $26/50 = 0.52$ of what you added came through. The weak point: added protein never sat behind a wall, so it tells nothing about the opening of the cells.

*Carry a companion.* Pgk1 is in the same cells and goes the same way. If a drop is too small, both get less, and the ratio stays. But the companion helps only with losses that treat both proteins alike. If the crossing from gel to sheet is worse for long chains, X loses more than Pgk1, and dividing does not repair it.

A companion must also stay the same itself. Suppose warm cells make twice as much Pgk1 as cool ones. Then each ratio at 37 °C is halved, and a rise of 3 looks like 1.5.

What would a reader ask to see? The rubble. Heat may drive X into clumps that go down with it, and then X falls in the lane while the cell has as much as before. If the lane of what was thrown away has no band of X, this did not happen.

::: check chk:f7-01-which-loss-hurts
Here are two losses in the comparison of cool and warm yeast. (a) A quarter of every sample stays in the filter. (b) The cool samples waited an hour longer than the warm ones, and enzymes cut a quarter of X. Which one changes the ratio, and in which direction?
:::
