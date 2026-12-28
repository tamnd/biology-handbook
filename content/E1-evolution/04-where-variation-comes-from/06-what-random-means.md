---
title: What random means
---

A person who hears that mutation is random may think of a fair die, with six faces that come up equally often. Look at real mutations, and that picture fails at once. Heewook Lee and others grew 59 lines of *Escherichia coli* for thousands of generations, in a way that let almost every mutation stay, whether it was good or bad for the cell. Then they read the whole DNA of each line. They found 233 places where one base pair had been exchanged for another [@lee2012].

There are six kinds of exchange. If the die were fair, each kind would have about $233/6 = 39$ cases. @fig:e1-04-spectrum shows what they found. The change from G:C to A:T has 82 cases, and two other kinds have 17 each. The die is loaded.

::: figure fig:e1-04-spectrum {fig=e1-04-spectrum width=0.95 alt="A bar chart of six kinds of base-pair change with the number of cases. From left to right: G:C to A:T 82, A:T to G:C 49, A:T to C:G 38, G:C to T:A 30, A:T to T:A 17, G:C to C:G 17. A dashed line at 39 marks the height that all bars would have if the kinds were equally frequent. The first bar stands far above the line and the last two far below it."}
The kinds of base-pair change among 233 mutations in 59 lines of *Escherichia coli* [@lee2012]. The dashed line shows six equal kinds. The first two bars are the exchanges of a purine for a purine and a pyrimidine for a pyrimidine; together they make 56 percent of the cases, though they are only two kinds of six.
:::

The reasons lie in chemistry and in repair. Some bases are damaged more easily than others, and some wrong pairs fit the copying enzyme better than others do. Some errors are found and mended more often. Each of these gives some mutations a larger chance.

::: definition def:e1-04-mutation-bias (Mutation bias) {lean="none: a definition of life science with no formal content"}
A **mutation bias** is a lasting difference in the rate of different mutations: between kinds of change, between places in the genome, or between the sexes of the parents. It depends on how DNA is copied, damaged and repaired, and not on what a mutation does for the organism.
:::

So what does the word *random* say? In biology it has a narrow meaning, and the meaning is about need. The chance that a mutation occurs does not depend on whether it would help its bearer in the conditions of the moment. A cell that meets the phage does not mutate towards resistance to that phage more than towards anything else. The word says nothing about equal chances, and it does not say that a mutation has no cause.

::: principle prin:e1-04-random (Mutation is random with respect to need) {scope="cells and viruses, with the special systems named in the text" evidence=ev:e1-04-fluctuation}
The chance that a mutation occurs does not depend on whether the mutation would be useful to its bearer in the present conditions. Mutations have causes, their rates differ from place to place and from kind to kind, and the conditions of life can raise or lower the total rate. What the conditions do not do is raise the rate of the useful mutations above the rate of the others.
:::

Hold the word to its meaning, and three things that sound like objections turn out to be none.

1. **Rates differ between places.** In children from Iceland, one part of chromosome 8 collects some kinds of new mutation up to 50 times as often as the rest of the genome [@jonsson2017]. That is a bias. Nothing suggests that a child *needs* changes there.
2. **Rates differ between parents.** The same study read the genomes of 1,548 children and their parents. A child has about 70 new mutations. Each further year of the father's age adds 1.51 of them, and each further year of the mother's age adds 0.37.
3. **Conditions change the total.** X-rays raise the rate of all mutations, as you saw in Volume G1. So does the loss of a repair system: a strain of *Escherichia coli* that cannot mend wrong pairs exchanges base pairs about 140 times as often as the wild type [@lee2012]. More tickets are bought, but nobody picks the numbers.

## How often

The rates themselves are small, and it helps to know their sizes. The table puts four of them side by side, each for one copying or one generation.

| Who | Per letter | Per whole genome | Source |
| --- | --- | --- | --- |
| *Escherichia coli*, per division | $2.2 \times 10^{-10}$ | 0.001 | [@lee2012] |
| Microbes with DNA, per copying | differs with genome size | about 1/300 | [@drake1998] |
| Viruses with RNA that burst their cell, per copying | differs with genome size | about 1 | [@drake1998] |
| People, per generation | $1.2 \times 10^{-8}$ | about 70 in a child | [@kong2012] and [@jonsson2017] |

The rate per letter in people looks fifty times that of the bacterium. But a human generation holds many rounds of copying in the cells that lead to eggs and sperm, and the bacterial number is for one round.

A rate that is tiny for one cell need not be tiny for a population. This is why a population can seem to find what it needs.

::: estimate est:e1-04-every-letter (Does a large population try every letter?)
A litre of thick bacterial culture holds about $10^{12}$ cells. To make them took about $10^{12}$ divisions. The chance that one particular letter changes in one division is $2.2 \times 10^{-10}$. So the number of times that this letter changed somewhere in the litre is about
$$ 10^{12} \times 2.2 \times 10^{-10} = 220. $$
The same holds for each of the millions of letters in the genome. In one litre, each letter has been changed, many times over, in some cell. If a change of one letter gives resistance, resistant cells are there. No foresight is needed when nearly everything within one step has been tried.
:::

## Is the question closed?

It was opened again in 1988. John Cairns and others studied cells that starve on a plate and do not divide. They argued that such cells might have ways to choose which mutations occur [@cairns1988]. The claim was taken seriously and tested. In one test, made in the same kind of starving cells, mutations of a second gene were counted, one that was no help at all in those conditions. Those useless mutations also piled up during the starvation [@foster1997]. The hard conditions had raised the rate for useful and useless changes alike. That is a change of the total, and not an aim.

There are also systems that do write useful changes into DNA. Many bacteria keep short pieces of phage DNA in their own genome, in the array called CRISPR, and use them to recognise that phage later. The daughters inherit the pieces. This is an inherited response to contact, and it helps. It is not mutation in the sense of this chapter: it is a special set of genes that cuts and stores, and that set of genes has its own history of mutation and selection. The strain of 1943 became resistant in the other way, by changes that were there before.

So the careful statement has an edge. For copying errors and damage to DNA, which are the source of almost all new variants, no test has shown an aim at the need. A few special systems, each made of known parts, add inherited changes in response to contact.

::: check chk:e1-04-loaded-die
A classmate says, "G:C to A:T changes are the most frequent, so mutation is not random." What is right in this sentence, and what is wrong?
:::

::: check chk:e1-04-stress-rate
A stress raises the mutation rate of a strain tenfold, and resistant mutants become ten times as frequent. What else would you count to decide whether the stress *aims* the mutations?
:::

::: check chk:e1-04-older-father
Use the numbers of the Iceland study. About how many more new mutations do you expect in a child when the father is 45 rather than 25, with a mother of the same age?
:::
