---
title: Measure it in a root tip
---

You cannot watch a human cell divide at home, but you can catch plant cells in the act. A root grows at its very tip, where a block of cells divides again and again. Stain a tip, squash it flat, and you see cells frozen at every stage of mitosis at once, because each cell is caught wherever it happened to be. @fig:root-tip-photo shows what to expect. The onion, *Allium cepa*, is the classic choice: its chromosomes are large and few, and a bulb grows roots in a few days on a jar of water.

::: figure fig:root-tip-photo {fig=c1-13-root-tip-photo width=0.75 alt="A squashed onion root tip under a light microscope, stained so chromosomes are dark. Most cells are small boxes with a dark round nucleus, in interphase. Scattered among them are cells caught in mitosis: one with a tight row of chromosomes across the middle, one with two separating groups, one with loose paired rods."}
A squashed onion root tip. Most cells show only a round nucleus: they are in interphase. A few, marked, are caught in mitosis. Count them, and you can measure the cell cycle. The image comes from an open library and not from our own kit.
:::

## From a count to a time

The link between the count and the cycle is simple. If a steadily dividing block of cells is caught at one instant, the share of cells in any phase equals that phase's share of the whole cycle.

::: proposition prop:mitotic-index (The share in a phase gives its share of the cycle)
In a large population of cells that divide steadily, where each cell born is matched by one that divides, the fraction of cells caught in a phase equals the length of that phase divided by the length of the whole cycle.
:::

::: proof
Take a snapshot of $N$ cells. A cell spends a time $t$ of its cycle $T$ in the phase. Over one full cycle each cell passes through the phase once, so it is in the phase for the fraction $t/T$ of its life. Because the cells are caught at random moments of their cycles, and no moment is favoured when the number of cells holds steady, the fraction found in the phase in the snapshot is the same $t/T$. So the measured fraction $f = t/T$, and the cycle is $T = t/f$. A population that is growing has more young cells than old ones, so a phase near the end of the cycle is a little under-counted; the data lab corrects for this.
:::

The fraction of cells caught in mitosis is called the mitotic index. By the proposition, if you measure the mitotic index $f$ and you know how long mitosis lasts, $t_M$, you can find the whole cycle: $T = t_M / f$. The lab measures $f$. For $t_M$ we lean on a measured value for a plant root.

::: lab lab:onion-root (The mitotic index of an onion root) {kind=home kit=extras number=13 hazard=1 minutes=120 days=4 organisms="allium-cepa" people=none adult=true replicates=5 control="a count from a part of the root above the tip, where few cells divide"}
*Question.* What fraction of the cells in an onion root tip are caught in mitosis? Use it to estimate the length of the cell cycle.

*Your prediction.* Write down the fraction you expect: one in five, one in twenty, or one in a hundred? And write a guess for the length of the cycle in hours.

::: safety
An adult handles the stain and the acid. The stain used to show chromosomes is often a dye in dilute acid: it marks skin and clothes, so wear gloves and old clothes, and keep it off your skin and eyes. Do not heat it over an open flame near your face. Cover glasses break: pick up pieces with card. Do not eat the onion after it has touched the stain. Wash your hands after.
:::

*You need.* Kit 1 with a microscope or a phone clip lens, slides and covers, plus from a supplier: a root stain in dilute acid, and gloves. From the kitchen: an onion, a jar, tooth picks, a knife.

*Steps.*

1. Rest an onion on a jar of water so its base just touches, and leave it in a warm dark place for three or four days, until roots a few centimetres long hang down.
2. Cut the last few millimetres from five roots, the pale tips where the cells divide. Take one piece from higher up a root as the control.
3. An adult warms each tip in a drop of stain for a few minutes, so the chromosomes take up the dye.
4. Lay a tip on a slide in a fresh drop of stain, cover it, and press straight down hard with your thumb through a fold of paper, to spread the cells into one layer. Do not twist.
5. Photograph a field where the cells lie single and flat. Take several fields from each of the five tips.
6. In each field, count every cell, and count how many are in mitosis, by the rules of @sec:the-stages-of-mitosis: paired loose rods, a single row, two moving groups, or two new groups. A round nucleus with no rods is interphase and does not count.

*Analysis.* For each tip, add the mitotic cells over all its fields and divide by all the cells counted: that is the tip's mitotic index $f$. Take the mean of the five tips and its standard error. Then estimate the cycle from $T = t_M / f$, taking $t_M$ about \qty{2}{h} for a plant root at room temperature. Compare the control, from higher up the root, where $f$ should be far smaller.

*What could be wrong.* A thick squash hides cells and makes $f$ too low. If you count only the nice clear mitotic cells but all the interphase ones, $f$ is too high. Count a whole field or none of it. The value of $t_M$ is borrowed, so the cycle you get is an estimate, good to a factor of about two.

*Cleaning.* Stained slides and the stained onion go in the bin, the gloves too. Wash the bench where the stain touched it.

*Next.* Grow one onion warm and one cool. Does the warm root have a higher mitotic index? What would that say about the length of the cycle?
:::

## What a result looks like

The table shows one simulated result for five tips, and @fig:lab-mitotic-index draws it.

| Simulated | Tip 1 | Tip 2 | Tip 3 | Tip 4 | Tip 5 | Mean | Standard error |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Cells counted | 210 | 188 | 243 | 201 | 225 | | |
| In mitosis | 23 | 17 | 29 | 19 | 26 | | |
| Mitotic index | 0.110 | 0.090 | 0.119 | 0.095 | 0.116 | 0.106 | 0.006 |

::: figure fig:lab-mitotic-index {fig=c1-13-lab-mitotic-index width=0.8 alt="Left: a bar for each of five tips showing a mitotic index between 0.09 and 0.12, with the mean marked by a line at 0.106 and its error. A single low bar at 0.01 stands apart, labelled control, from higher up the root. Right: the formula T equals t sub M over f, with t sub M of 2 hours and f of 0.106 giving about 19 hours."}
Simulated mitotic index of five onion root tips, with the control from higher up the root. On the right, the estimate of the cycle: with a mitosis of about \qty{2}{h} and a mitotic index of 0.106, the cycle comes out near \qty{19}{h}.
:::

With a mitotic index of 0.106 and a mitosis of about \qty{2}{h}, the cycle comes out at $T = 2/0.106 \approx \qty{19}{h}$. Is this believable for a plant root? It is. The cell cycle of the pea root tip, measured with labelled nucleotides and with a drug that traps cells in mitosis, is about \qty{17}{} to \qty{20}{h} at room temperature [@vanthof1965]. The onion and the pea are not the same plant, but their root cells divide on the same timescale, so a home count of a few hundred cells lands in the right range. That is the point of the lab: a simple count, plus one borrowed number, gives the length of a cycle you can never watch all the way round.

::: check chk:index-and-cycle
In a second root the mitotic index is 0.05, half of the first. Taking the same mitosis of \qty{2}{h}, what is the cycle? Is this root dividing faster or slower than the first?
:::
