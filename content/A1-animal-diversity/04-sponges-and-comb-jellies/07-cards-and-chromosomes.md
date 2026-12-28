---
title: Cards and chromosomes
---

Take out a pack of cards. It is the best tool for the strangest evidence in this chapter: not what a gene says, but which other genes are its neighbours.

An animal has its genes on chromosomes, some thousands of them in a row. Inside one chromosome, pieces turn round and genes change places. That happens often over millions of years. A move to *another* chromosome is rarer. So the genes of one chromosome form a group that stays together, while the order in the group is lost. In a scallop, a jellyfish and a lancelet you can still find such groups, more than 500 million years old [@simakov2022].

## A game with two piles

@fig:a1-04-mixing shows what can happen to two groups.

::: mechanism mech:a1-04-fusion (Fusion with mixing)
1. *Two chromosomes.* One carries a group of dark genes and the other a group of light genes.
2. *They join.* The ends of the two stick together. Now there is one long chromosome, dark on one side and light on the other. If it breaks at the seam, everything is as before.
3. *They mix.* Pieces turn round and change places, thousands of times. Dark and light genes now stand in one mixed row.
4. *It breaks.* Wherever the mixed row breaks, both parts hold dark and light genes. The old groups do not come back.

::: figure fig:a1-04-mixing {fig=a1-04-mixing width=1 alt="Four panels with chromosomes drawn as rows of twelve genes. Panel a, two chromosomes: one with six dark round genes and one with six light square genes. Panel b, they join: one row with six dark genes and then six light ones, with a mark at the seam. Panel c, they mix: one row in which dark and light genes alternate without order. Panel d, it breaks: the mixed row is cut into two parts of six genes, and each part holds three dark and three light genes."}
Two groups of six genes, made up. From (b) a way leads back to (a). From (c) or (d) none does.
:::
:::

How sure is the last step? You can count it.

::: example ex:a1-04-count-orders (How often would a shuffle sort the cards?)
Take 3 dark and 3 light cards and shuffle them. In how many orders do all dark cards lie on one side?

*All patterns.* You choose 3 of 6 places for the dark cards: $\binom{6}{3} = 20$ patterns, all equally likely.

*Sorted patterns.* Dark first or light first: 2. The chance is $2/20 = 0.1$.

*Ten and ten.* $\binom{20}{10} = 184756$ patterns, of which 2 are sorted. The chance is $2/184756 = 0.0000108$, about one in 92,000.

Real groups have more than ten genes, and a real chromosome must also break at the one right place. So mixing is a door that closes behind you.
:::

That was the second question of "Predict". Now do it yourself.

::: lab lab:a1-04-gene-cards (Who left first? A game with 20 cards) {kind=home kit=kitchen hazard=1 minutes=45 days=1 replicates=3 people=none organisms="none" control="two piles that are joined but not shuffled before the cut"}
*Question.* Can a mixed pile fall apart into the two old groups?

*Your prediction.* Write down in how many of ten cuts one half will hold cards of one colour only, with shuffling and without.

::: safety
The cards are safe. Small paper cards are not for children under three years, who may put them in the mouth. Use blunt scissors if you cut your own cards.
:::

*You need.* Ten red and ten black playing cards, or 20 pieces of paper in two colours, and a pencil.

*Steps.*

1. Put the ten red cards on the ten black ones. This is fusion without mixing. Cut the pile in the middle. Note how many red cards are in the upper half. This is the control.
2. Join the piles again and shuffle seven times. This is fusion with mixing.
3. Cut in the middle and note the number of red cards in the upper half. Put the pile together, shuffle and cut again, ten times in all.
4. Do the whole series three times.
5. Now play a tree. Write on four sheets: outsider, animal P, animal Q, animal R. Give outsider and P two sorted piles each. Give Q and R one mixed pile each.
6. Draw the tree of the four animals that needs one event of mixing. Then draw one in which P and Q are sister groups, and count its events.

| Pile | Red cards in the upper half, ten cuts | Halves of one colour |
| --- | --- | --- |
| joined, not shuffled | 10 each time | all |
| shuffled | | |

*From counts to an answer.* The shuffled halves hold mostly 4, 5 or 6 red cards. A count of 0 or 10 is not impossible. It is so rare that you will not see it. In step 6 the mixed pile is a new trait that Q and R share. The sorted piles of P are the old state and say nothing about its kin.

*What could be wrong.* A lazy shuffle leaves blocks of one colour, and then a cut can look sorted. A real chromosome also mixes more in some parts than in others.

*Cleaning.* Put the cards back in the pack.

*Next.* Use 3 red and 3 black cards. Now sorted halves turn up in about one of ten cuts. What does this say about evidence from small groups of genes?
:::

## The groups of real animals

Darrin Schultz and his co-workers played this game with genomes.

::: evidence ev:a1-04-linkages (Old neighbours in the genomes)
*Question.* Do sponges or comb jellies share new, mixed chromosomes with the other animals?

*Method.* The team [@schultz2023] compared the genomes of two comb jellies, *Bolinopsis microptera* and *Hormiphora californensis*, and of three single-celled relatives of the animals, chromosome by chromosome. They looked for groups of genes that lie together in the relatives and in animals. They found 31 such groups with 291 genes in all.

*Control.* The single-celled relatives show the old state. The groups were also compared with those that turn up when genes are shuffled in the computer.

*Result.* In seven cases two groups that are separate in the relatives and in both comb jellies lie together in sponges, jellyfish and animals with mirror halves. In sponges four of the seven are also mixed. So the comb jellies show the old state, and sponges share the new one with the rest.

*Rules out.* If the count is right, a tree with sponges first needs the same fusions twice, or a mixed row that sorts itself again.

*Open.* How sure the groups are. They are small, with 5 to 29 genes each, and hundreds of millions of years have blurred them.
:::

Read the result as in the lab. The separate groups of the comb jellies are an old trait and show no kinship. The mixed groups are a new trait that several groups share, and they join the sponges to everyone else.

## The answer to the answer

Is the question closed? In 2025 Richard Copley looked at the control [@copley2025]. To judge whether a group is more than chance, the team had shuffled the genes of all species, as if all were equally distant from each other. But animals are nearer to one another than to a single cell. When Copley shuffled only the single-celled relatives, chance made larger groups. By this stricter count some of the seven cases lose their support. He does not say that sponges came first. He says that the evidence for comb jellies is weaker than it looked.

In February 2026 Anja Spang and Davide Pisani took stock. Chromosome fusions had looked like a silver bullet, they wrote, but every new kind of data has so far been read in both ways. "The discussion around this topic is far from closed" [@spang2026].

::: case case:a1-04-retraction (The paper that its authors took back)
In November 2025 Jacob Steenwyk and Nicole King published a new method in the journal *Science*. It gave strong support for sponges as the first branch [@steenwyk2025].

The data and the programs were open, and Casey Dunn and his colleagues checked them. There were errors, and the authors told the journal. The data held more sponges than comb jellies, and this tipped the scale on which the genes were weighed. One step of the program also did not do what it should. On 5 February 2026 the paper was withdrawn, at the request of both authors, who thanked those who had found the mistakes [@thorp2026].

So this paper counts for neither side. But look at what worked. Strangers could check the work, and the authors said in public that they had been wrong. It took less than three months.
:::

::: compare cmp:a1-04-evidence (The state of the question at the end of 2026)
| | Sponges first | Comb jellies first |
| --- | --- | --- |
| Body form | collar cells; no nerves, no muscles | none; it goes against the old story |
| Letters of genes | models that allow for differences between places | most models and most data sets |
| Weak point | needs special models and near outgroups | long lines can pull together |
| Gene neighbours | no support yet | seven shared fusions, four of them mixed |
| Weak point | needs double fusions | small groups; the test of chance is in doubt |
:::

Many biologists now lean to comb jellies first, and others do not. This book draws a fork.

## What would follow

The tree matters because of what lies on it. @fig:a1-04-nerves puts nerves on both trees.

::: figure fig:a1-04-nerves {fig=a1-04-nerves width=1 alt="The two trees of the chapter with marks for nerves. A full bar means that nerves appear, an open bar that they are lost. In tree a, with sponges first, one full bar stands behind the fork of the sponges, on the line to all others, and one open bar on the line of the placozoans: two changes. In tree b, with comb jellies first, one full bar stands on the line of the comb jellies and one on the line to jellyfish and animals with mirror halves: two changes. Tips with nerves have a full circle: comb jellies, jellyfish and corals, animals with mirror halves."}
Nerves on both trees, each with the fewest changes. A full bar is a gain and an open bar a loss; a full circle at a tip means that the animals have nerves. (a) One gain and one loss. (b) Two gains. Other ways are possible, as the text says.
:::

*If sponges are first,* the ancestor of all other animals could have been the first with nerves. The placozoans then lost them. Or nerves arose twice, which also makes two changes.

*If comb jellies are first,* there are two ways. Nerves arose twice, once in the comb jellies and once in the line to jellyfish and you: two changes. Or the ancestor of all animals had nerves, and sponges and placozoans lost them: one gain and two losses, three changes. The same holds for muscles.

The count favours two gains on tree (b) by one step. But is a loss as hard as a gain? A sponge that sits and filters may do well without nerves, and losses are common in evolution. So the count does not settle it. The fused net of @ev:a1-04-fused-net fits a separate origin. So does the genome of a sea gooseberry: many genes that nerves of other animals use are missing in it, or work elsewhere [@moroz2014]. The striped muscles of jellyfish also lack some proteins of ours, which points to a separate origin of that kind of muscle [@steinmetz2012]. Yet many genes that work in nerves are found in sponges too, and even in single cells. The parts are old, whatever the tree. How often they were put together is open.

::: check chk:a1-04-which-pile
In a new worm, groups A and B lie on two chromosomes. In a new sponge they lie on one, all A genes at one end and all B genes at the other. What can you say about each of them, and which of the two states is stronger evidence?
:::

::: check chk:a1-04-both-ways
Your friend says: "If comb jellies are first, then nerves must have arisen twice." Which step is missing in the reasoning?
:::

One fork has kept many people busy for years. The next section puts the chapter together by size, from one hair to a whole sea.
