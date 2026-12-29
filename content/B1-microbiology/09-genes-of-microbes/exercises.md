---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Where a problem gives made-up numbers, it says so.

::: exercise exr:b1-09-name-the-way {level=1 kind=context}
Name the way of transfer, or say that it is none. Give the observation that decided it.

1. A gene passes from strain to strain in the clear fluid of a culture. An enzyme that cuts DNA ends it.
2. A gene passes only when the cells are together in one tube. A filter that stops cells ends it.
3. A gene passes a filter for cells. An enzyme that cuts DNA does not end it.
4. A cell divides, and both daughters have the gene.
:::

::: exercise exr:b1-09-time-to-copy {level=1 kind=computation}
Two copying machines start at the origin of *E. coli* K-12 and run in opposite directions, each at about 1,000 letters a second.

1. How many base pairs does each machine copy?
2. How long does the copying of the whole circle take, in minutes?
3. A fast cell divides every 20 minutes. What must be true of the copying in such a cell?
:::

::: exercise exr:b1-09-read-the-curve {level=1 kind=data}
A made-up genome has 3 million base pairs. Its running total of G minus C falls from 0 to minus 6,000 at 1.2 million. Then it climbs to 5,000 at 2.6 million, and falls to 0 at the end.

1. Where does the copying start, if this genome behaves like that of *E. coli*?
2. Where would you expect the opposite point if it lay exactly half a circle away? How far is it from the turn in the curve?
:::

::: exercise exr:b1-09-griffith-table {level=1 kind=context}
Make a table of the four groups of mice: living smooth cells, living rough cells, killed smooth cells, and killed smooth with living rough cells. Write for each whether the mice fell ill and what it rules out. What could you no longer say if the third group were missing?
:::

::: exercise exr:b1-09-when-did-it-happen {level=2 kind=derivation}
A culture starts from one cell and doubles at each step. No cell dies. At the end the whole culture is plated on phage. A mutant arises $g$ doublings before the end.

1. How many resistant cells are there at the end, if this is the only mutation? Show it with $g = 0, 1, 2$.
2. Two cultures give 1 and 64 colonies. How many doublings before the end did each mutation come?
3. In the last step twice as many cells divide as in the step before. Use this to explain why small counts are common and large counts are rare.
:::

::: exercise exr:b1-09-plan-a-cross {level=2 kind=computation}
In a made-up species a lost ability comes back by mutation in one of $10^6$ cells. A cross gives one whole cell in $10^8$. You plate $10^9$ cells.

1. How many colonies does the cross give?
2. How many colonies does mutation give if each strain has one loss? How many if each strain has two losses?
3. Which design lets you see the cross?
:::

::: exercise exr:b1-09-two-genes-in-one-phage {level=2 kind=computation}
A phage head holds 93,601 base pairs. Two genes of 1,000 base pairs each lie in a genome of 4,641,652 base pairs. From the first letter of the first to the last letter of the second there are $L$ base pairs.

1. Show that the chance that one wrong parcel holds both is $(93601 - L + 1)/4641652$, for $L$ not larger than the head.
2. Calculate the chance for $L = 3000$, for $L = 50000$ and for $L = 90000$.
3. How can you use such counts to find the distance between two genes?
:::

::: exercise exr:b1-09-predict-the-tube {level=2 kind=context}
Predict for each U-tube whether new cells appear, and give the reason. These are experiments on paper.

1. Two strains of *E. coli*, one a donor with the F plasmid. The filter stops cells.
2. The same strains, with a crack in the filter.
3. Two strains of *Bacillus subtilis* that take up DNA. The filter stops cells, and some cells burst.
4. As in 3, with an enzyme in the fluid that cuts DNA.
5. The two strains of *Salmonella* of Zinder, with a finer filter that stops phages as well.
:::

::: exercise exr:b1-09-four-by-hand {level=2 kind=data}
Four made-up genomes have these genes. Genome 1: a, b, c, d, e, f. Genome 2: a, b, c, d, g. Genome 3: a, b, c, h, i, j. Genome 4: a, b, d, e, k.

1. Count pangenome and core after one, two, three and four genomes, in this order.
2. Draw both numbers against the number of genomes.
3. Do it again in the order 4, 3, 2, 1. What stays the same, and what changes?
:::

::: exercise exr:b1-09-odd-letters {level=2 kind=data}
Of the 465 windows of the genome of K-12, 28 touch a named prophage. Of the 18 windows with less than 45 percent of G and C, 4 do.

1. How many of the 18 would you expect to touch a prophage if odd letters had nothing to do with prophages?
2. A classmate writes: "Low G and C shows that a stretch came from a virus." Correct the sentence with the counts.
3. Give one other reason why a window can have few G and C.
:::

::: exercise exr:b1-09-judge-the-headline {level=2 kind=context}
A newspaper writes: "Scientists found a gene of a sea bacterium in the guts of Japanese people. So sushi changes human genes."

1. Which part of the sentence agrees with the study?
2. Which cells have the gene? Is a human gene changed?
3. Name two other differences between volunteers from two continents that the study has to think of.
:::

::: exercise exr:b1-09-guess-the-gap {level=2 kind=computation}
Use the table of the four genes *azi*, *ton*, *lac* and *gal*, and the speed of 46,400 base pairs for each minute.

1. The gene *trpA* starts at position 1,316,416. How many minutes after *gal* should it arrive in the same cross?
2. A made-up cross gives 40 minutes between *gal* and a gene X. Where on the circle is X?
3. Name two reasons why measured minutes do not agree exactly with your numbers.
:::

::: exercise exr:b1-09-design-the-three-tests {level=3 kind=context}
You are given two harmless strains and the news that a mixture of them gives cells with traits of both. Design on paper a series of tests that shows whether the cause is mutation, transformation, transduction or conjugation.

1. List your tests. For each write the result that each of the four explanations predicts, in one table.
2. Add the controls.
3. Which result would show that two ways are at work together? Say what you would do next.
:::

::: exercise exr:b1-09-open-pangenome {level=3 kind=estimation}
Marie Touchon and co-workers found 17,838 genes in 20 genomes and later 75,890 in 1,294.

1. Suppose that the pangenome grows as $P = k n^{a}$ with the number $n$ of genomes. Find $a$ and $k$ from the two counts.
2. What does the formula give for one genome? Compare with 4,721.
3. What does it give for 10,000 genomes? Why should you not trust this number to three digits?
4. The two studies used different rules for "the same gene". In which direction can that move your $a$?
:::

::: exercise exr:b1-09-beads {level=3 kind=data}
Play the test of Luria and Delbrück with a die. A culture starts with one normal cell and doubles five times, to 32 cells. At each doubling, roll one die for each normal cell that divides, and let a six mean that one of its two daughters is a mutant. All daughters of a mutant are mutants.

1. Do it for ten cultures and write down the number of mutants in each.
2. Put all 320 cells together, draw ten samples of 32 at random with slips of paper, and count the mutants in each sample.
3. Calculate mean and variance for both series.
4. The chance of one in six is far too large for a real mutation. What does this change?
:::
