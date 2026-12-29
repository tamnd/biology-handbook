---
title: Exercises
---

One star means a short problem, and three stars mean a small project.

::: exercise exr:g2-03-write-the-new-strand {level=1 kind=context}
A template reads 3'-CTAAGTGCCA-5'.

1. Write the new strand with its ends.
2. Which letter was added first, and which last?
3. The first four letters are a primer made of RNA. Write them.
:::

::: exercise exr:g2-03-bands-of-three-rounds {level=1 kind=computation}
Bacteria with heavy DNA divide three times in light food, all in step.

1. Give the shares of heavy, hybrid and light DNA after each division for the semiconservative model.
2. Do the same for the conservative model.
3. After which division do the two models differ most in the share of *light* DNA?
:::

::: exercise exr:g2-03-small-ring {level=1 kind=computation}
A virus has a ring of 48,000 pairs, copied from one origin with two forks at 950 pairs per second each.

1. How long does one round take?
2. How long would it take with one fork?
:::

::: exercise exr:g2-03-who-does-what {level=1 kind=context}
Name the enzyme or the part for each line: primase, helicase, ligase, polymerase I, polymerase III.

1. It parts the two old strands.
2. It writes a few letters of RNA.
3. It makes nearly all of the new DNA in *E. coli*.
4. It takes RNA out and puts DNA in.
5. It makes the last bond at a nick.
:::

::: exercise exr:g2-03-heat-the-hybrid {level=2 kind=data}
Three made-up samples were taken after one generation in light food. The numbers are the places of the bands in millimetres, before and after heat parted the strands.

| Sample | Before | After heat |
| --- | --- | --- |
| light DNA | 10 | 14 |
| heavy DNA | 16 | 20 |
| X | 13 | 14 and 20 |
| Y | 13 | 17 |
| Z | 10 and 16 | 14 and 20 |

1. Which model fits each of X, Y and Z?
2. Which two samples could you not tell apart without the heat?
3. Why do the bands of heated light and heated heavy DNA have to be in the table?
:::

::: exercise exr:g2-03-same-average {level=2 kind=derivation}
Weigh *all* the DNA of the flask together and ask which share of its strands' material is old.

1. Show that after $n$ rounds this share is $1/2^n$ in each of the three models.
2. What follows for an experiment that measures only the mean density of all DNA?
:::

::: exercise exr:g2-03-pulse-and-chase {level=2 kind=data}
Cells got a radioactive building block for ten seconds and then plain food. The counts are made up.

| Time after the pulse | Usual cells: short | Usual cells: long | Mutant: short | Mutant: long |
| --- | --- | --- | --- | --- |
| 0 | 900 | 100 | 920 | 80 |
| 2 minutes | 300 | 700 | 880 | 120 |
| 20 minutes | 50 | 950 | 800 | 200 |

1. Work out the share of label in short pieces for each entry.
2. What happens to the short pieces in the usual cells? Say why it cannot be new label.
3. Which enzyme may be weak in the mutant? Name a second enzyme that would give a similar table.
:::

::: exercise exr:g2-03-building-blocks {level=2 kind=computation}
1. How many triphosphates does *E. coli* use to copy its ring once?
2. How many is that per second, if the round takes 40 minutes?
3. How many pyrophosphates are set free, and into how many single phosphates are they cut?
:::

::: exercise exr:g2-03-strands-that-stop {level=2 kind=context}
A tube has the template 3'-ATGCCGTAGC-5', the primer 5'-TAC-3', a polymerase and all four triphosphates. A small share of the dCTP has no OH group at its 3' carbon.

1. Write the full new strand.
2. Which lengths of strand do you find at the end?
3. What do you learn about the template from these lengths, if you do not know its letters?
:::

::: exercise exr:g2-03-choose-a-primer {level=2 kind=context}
A single strand reads 5'-GGATCTTACGCATTGACCGA-3'. You want a polymerase to copy as much of it as possible, from a primer of eight letters.

1. Write the primer from 5' to 3'.
2. Which three letters go on first, and how many letters are added in all?
3. A partner orders 5'-AACTGGCT-3'. What went wrong?
:::

::: exercise exr:g2-03-mouse-cells {level=2 kind=data}
Mouse cells in a flask have 11.4 thousand million pairs of DNA and copy them in 564 minutes. A fork makes 2.46 thousand pairs per minute, and there is one origin every 161.7 thousand pairs [@chagin2016].

1. How many origins does a nucleus have?
2. How long would copying take if all started together?
3. How many forks must be at work at one time, on average?
:::

::: exercise exr:g2-03-overlapping-rounds {level=2 kind=estimation}
In *E. coli* a round of copying takes 40 minutes, and the cell divides 20 minutes after the round has ended. Rounds start once in each generation.

1. Draw time lines for cells that divide every 60, every 30 and every 20 minutes. Mark each round as a bar of 40 minutes.
2. For which of the three do bars overlap, and for how long?
3. Why must a gene near the origin be there in more copies than a gene opposite the origin, in a cell that grows fast?
:::

::: exercise exr:g2-03-between-the-generations {level=3 kind=derivation}
In a flask the cells do not divide in step, and the amount of DNA grows evenly as $2^t$, with $t$ in generations. Each stretch of DNA is copied once before any is copied twice.

1. Show that for $t$ from 0 to 1 the share of heavy DNA is $(2 - 2^t)/2^t$.
2. Find the share of hybrid DNA for the same time, and test it at $t = 0$ and $t = 1$.
3. Compare with the sample at 0.7 generations in @sec:heavy-dna-in-a-tube.
:::

::: exercise exr:g2-03-another-cell {level=3 kind=context}
You find a new single-celled being in a pond. You can feed it, stop it, break it open and sort its DNA by density or by length. Plan two experiments: one to learn which of the three models it follows, and one to learn whether it makes one strand in pieces. Write for each the predictions, the control, and one result that would make you doubt your method.
:::

::: exercise exr:g2-03-other-chemistry {level=3 kind=context}
Imagine cells with a second polymerase that adds letters at the 5' end. The triphosphate that pays for a bond sits on the strand.

1. Draw one step. Where does the pyrophosphate come from?
2. What would the ten-second pulse of the Okazakis have shown in such cells?
3. What happens to a strand after its last letter has been cut off as wrong? Suggest what the cell would need to go on.
:::
