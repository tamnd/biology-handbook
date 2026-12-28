---
title: Copying the genome
---

The genome of *E. coli* is a single loop of double-stranded DNA, 4,639,221 base pairs long [@blattner1997]. Round that to 4.6 million. Before a cell divides it must copy this whole loop, so that each daughter gets a full set. Now you have a rate and a length, so you can time the job. This is the calculation that opened the chapter, and it is the one that does not close until you let the cell do something clever.

Start with one copying machine, one fork, running from one point on the loop and copying its way around. At the fork, the new strand grows at about 1000 nucleotides a second in a fast cell.

::: estimate est:f1-09-one-fork (How long for one fork to copy the *E. coli* genome?)
The loop is $N_\mathrm{g} = \qty{4.6e6}{nt}$ long along one strand [@blattner1997]. One fork copies it at about $v = \qty{1000}{nt/s}$ [@cooper1968]. The time for one fork to go the whole way round is the length divided by the rate:
$$ t_1 = \frac{N_\mathrm{g}}{v} = \frac{\qty{4.6e6}{nt}}{\qty{1000}{nt/s}} = \qty{4600}{s}. $$
That is about 77 minutes. Even at the slow end of growth, where the cell divides every few hours, this is longer than you might guess, and in a fast cell that divides every 20 minutes it is far too long. One fork by itself cannot keep up.
:::

So the cell does not use one fork. When a cell starts to copy its loop, it opens the DNA at a single fixed point, the origin, and sends out two forks in opposite directions. The two forks copy the two halves of the loop at the same time and meet on the far side. Each fork has only half the loop to cover, so the time is halved.

::: estimate est:f1-09-two-forks (How long with two forks from one origin?)
Two forks share the loop, so each copies half of it, $N_\mathrm{g}/2$, at the same rate $v = \qty{1000}{nt/s}$. The time is
$$ t_2 = \frac{N_\mathrm{g}}{2v} = \frac{\qty{4.6e6}{nt}}{2 \times \qty{1000}{nt/s}} = \qty{2300}{s}. $$
That is about 38 minutes, close to the 40 minutes Cooper and Helmstetter measured for one full round of copying in *E. coli* [@cooper1968]. Two forks from one origin, at the measured fork speed, give the measured copy time. The estimate and the experiment agree.
:::

Two forks bring the copy time down to about 40 minutes, and this is a hard number. It is set by the length of the loop and the speed of the fork, and the cell cannot easily change either. The fork runs about as fast as the chemistry allows, and the loop is as long as it is. So 40 minutes is a floor: one round of copying, however the cell arranges it, takes about 40 minutes. This is the number that makes the opening puzzle sharp. A cell in a rich broth divides every 20 minutes, yet a full copy of its DNA takes 40. How can each daughter get a complete loop?

The answer, which Cooper and Helmstetter found, is that the cell starts a new round of copying before the last round has finished. Picture the forks on the loop in @fig:f1-09-nested-forks. A round of copying begins at the origin and runs for 40 minutes. But after only 20 minutes, when the cell divides, a fresh round begins at the origin of each half-copied loop, even though the first round is still running on the outer part. At any moment the loop carries forks from more than one round at once, nested inside each other. The cell is always copying, and it starts a new copy every 20 minutes even though each copy takes 40 to finish.

::: figure fig:f1-09-nested-forks {fig=f1-09-nested-forks width=0.75 alt="Three circles in a row, each the loop of E. coli DNA, showing rounds of copying that overlap. The left circle has one pair of forks newly started at the origin at the top, and between them the copied DNA is drawn as two strands side by side. The middle circle, twenty minutes later, has that first pair of forks halfway round, and a new pair of forks newly started at each of the two new origins, one on each copy, so the loop now carries forks from two rounds nested inside each other. The right circle shows the first round meeting at the bottom as a second round continues. Arrows mark the direction each fork travels. The picture shows a cell starts a new round of copying before the last one finishes."}
Overlapping rounds of copying on the *E. coli* loop. Each round takes about 40 minutes, but a new round starts at the origin every division time, here 20 minutes, so the loop carries nested forks from more than one round at once. This is how a cell divides faster than it can copy its DNA from start to finish. After Cooper and Helmstetter [@cooper1968].
:::

This is a deep lesson about rates and floors, and it reaches past bacteria. A rate sets a floor under a time: you cannot copy the loop faster than the fork allows. But a floor under one round is not a floor under the division time, because the cell can overlap rounds. It pays for the trick by carrying more than one copy of the region near the origin, so a fast cell holds more DNA than a slow one even though the genome is the same. The cell cannot beat the speed of the fork, so it beats the clock a different way: it never stops copying. The next section takes the same idea to the whole cell, where the floor is set by the ribosomes.

::: check chk:f1-09-one-vs-two
One fork needs about 77 minutes to copy the *E. coli* loop. Why do two forks need only about 40, and not, say, the same 77 or a quarter of it?
:::

::: check chk:f1-09-overlap
A round of copying takes about 40 minutes, yet the cell divides every 20. In one or two sentences, say how the cell gives each daughter a full loop despite this.
:::
