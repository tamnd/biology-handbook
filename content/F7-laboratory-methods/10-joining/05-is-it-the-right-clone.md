---
title: Is it the right clone?
---

A white colony has grown up in a tube of broth, and the rings have been taken out of the cells. They now lie as a clear drop at the bottom of a small tube. On the lid stands "HSP104, clone 3". The lid says what somebody hoped. There are four usual checks of what is in the drop, and each can be fooled in its own way.

::: compare cmp:f7-10-four-checks (Four checks, from weak to strong)
| | What is measured | What it can show | What it misses |
| --- | --- | --- | --- |
| 1 size | how far the ring runs in a gel after one cut | something of the right length is in | which piece, which way round, single letters |
| 2 cuts | the lengths of the pieces after a cut in the gene and in the ring | the map fits, and so does the direction | small changes between the cutting places |
| 3 copy | whether two primers, one in the ring and one in the gene, give a piece | this gene lies beside this place, this way round | changes between the primers; the far end of the gene |
| 4 sequence | the order of all letters | each letter and both joints | what else is in the tube; what the protein does |
:::

A gel sorts pieces of DNA by length, as Chapter 7, Gels, shows: the short ones move farther in the same time. The [[polymerase-chain-reaction|copying]] of the third check comes from Chapter 9.

## A puzzle: the size agrees and the gene is turned

@fig:f7-10-way-round shows the rings and what three gels say about them.

::: figure fig:f7-10-way-round {fig=f7-10-way-round width=1 alt="Left, two rings of 4,200 letters. In ring R the blue gene points with the clock and its cut B lies near its start, 500 letters from the other cut B. In ring T the gene points against the clock and the cuts B lie 1,300 letters apart. Right, three gels with a ladder and the lanes E, R and T. Cut A: E at 3,000, R and T both at 4,200. Cut B: E at 3,000, R at 3,700 and 500, T at 2,900 and 1,300. Copy: only R has a band, at 500."}
Two rings of one size, and three gels. E is the empty ring, R the ring with the gene the right way round, and T the one with the gene turned. A ladder of known pieces runs in the left lane of each gel. The orange arrows are the two primers; their length is not to scale. An example with made-up numbers.
:::

::: example ex:f7-10-the-turned-gene (Which lane tells the direction?)
*The rings.* The empty ring has 3,000 letter pairs and the gene 1,200. Enzyme A cuts the ring once, far from the gene. Enzyme B cuts the ring once, 300 letters before the place of the insert, and it cuts the gene once, 200 letters after its start.

*Cut A.* The empty ring gives one piece of 3,000. With the gene it gives $3000 + 1200 = 4200$, for both directions. So lanes R and T look the same. The size agrees, and it tells nothing about the direction.

*Cut B, the right way round.* From the cut in the ring to the cut in the gene there are $300 + 200 = 500$ letters. The other piece has $4200 - 500 = 3700$.

*Cut B, turned.* Now the start of the gene lies at the far end. The distance is $300 + 1200 - 200 = 1300$, and the other piece has $4200 - 1300 = 2900$.

*Copy.* One primer sits in the ring, 100 letters before the insert, and points at it. The other sits 400 letters inside the gene and points back to its start. The right way round they face each other and give $100 + 400 = 500$ letters. Turned, they point the same way, and no piece grows between them.

*Answer.* Cut B and the copy tell R from T. Cut A does not.
:::

The copy gives a band for R and nothing for T and E. But "nothing" also comes from a tube where the copying failed. So this gel needs a lane with a ring that is known to be right, and a lane with water in place of the ring. The first is the [[positive-control|positive control]], and the second is the [[blank]].

If both primers sit in the gene, you also get a band from loose DNA of the gene on the dish. With one primer outside, the band needs the joint. So when you read a paper, ask where the primers sit.

## Why the whole sequence is the last word

In a tube of the polymerase chain reaction a wrong letter in one molecule hides among millions of right ones. A clone descends from *one* of these molecules. If that one has a wrong letter, every ring of the clone has it. A clone makes a rare mistake pure.

::: example ex:f7-10-one-wrong-letter (How many clones are free of mistakes?)
*Question.* A gene of 1,200 letters was copied through 25 doublings before it was joined. Two enzymes were measured by Janice Cline and co-workers: Taq makes $8.0 \times 10^{-6}$ mistakes for each letter and doubling, and Pfu $1.3 \times 10^{-6}$ [@cline1996]. What share of the clones has no mistake?

*Step 1. Mistakes expected in one molecule.* For Taq: $1200 \times 25 \times 8.0 \times 10^{-6} = 0.24$. For Pfu: $1200 \times 25 \times 1.3 \times 10^{-6} = 0.039$.

*Step 2. The share with none.* Rare and independent mistakes follow the rule $e^{-m}$ for a mean of $m$. For Taq $e^{-0.24} = 0.79$, and for Pfu $e^{-0.039} = 0.96$.

*Answer.* With Taq about one clone in five carries a wrong letter somewhere. With Pfu it is about one in 26. Size, cuts and copy show none of them.
:::

So the ring must be [[dna-sequencing>|read]] letter by letter, at least over the whole insert and both joints. In the study of overlaps the copy check found 29 of 30 rings right, and the cuts 18 of 19. The rings that were read had no mistake [@huang2017clone].

Even the best check has an edge. It reads the DNA. It does not say that the protein is made, or that it works. That needs an experiment, such as the hot hour at the beginning of this chapter.

## A map on paper

::: lab lab:f7-10-a-paper-map (Which two cuts tell the direction?) {kind=home kit=kitchen adult=false hazard=0 minutes=50 days=1 replicates=5 control="the empty strip, and one ring whose direction your friend knows and tells you" people=none organisms=""}
*Question.* A gene sits in a ring in one of two directions. Which cutting places tell you which, and which never do?

*Your prediction.* An enzyme cuts once in the ring and once in the exact middle of the gene. Will it tell the direction?

*You need* squared paper, scissors, sticky tape, a ruler, two colours, a coin and a friend. One square stands for 100 letters.

1. Cut a strip of 30 squares for the ring and a strip of 10 squares for the gene. Draw an arrow along the gene. Count squares from the left end of the ring strip, and from the start of the gene.
2. Draw a line for each cutting place. On the ring: P after 20 squares, Q after 6 and R after 27. On the gene: Q after 5, R after 2, and S after 3 and after 7.
3. Out of your sight your friend tosses a coin and tapes the gene to the right end of the ring strip, forwards for heads and turned for tails. Then the two free ends are taped together, and you have a ring.
4. You say one letter: P, Q, R or S. Your friend counts the squares from each place with this letter to the next, around the ring, and tells you only these lengths. You write down "forwards", "turned" or "cannot tell".
5. Do this for each of the four letters. Then repeat the whole game five times, each time with a new toss.
6. The controls: the empty ring with each letter, and one ring whose direction you are told before.

| Letter | Pieces, forwards | Pieces, turned | Tells the direction? |
| --- | --- | --- | --- |
| P | | | |
| Q | | | |
| R | | | |
| S | | | |

*Look at the result.* For which letters were you right five times out of five? A guess would do that once in $2^5 = 32$ games. Write the rule in one sentence.

*What could be wrong?* Did you read the lengths, or did you see the arrow? Your friend can hide the ring behind a book. A gel is also less exact than your ruler: which two lengths of your table would lie too close together to tell apart?

::: safety
This lab is made of paper, and the scissors are its only danger. Keep them closed when nobody cuts, and hand them over with the handles first.
:::
:::

::: check chk:f7-10-both-primers-inside
A paper says: "The insert was confirmed by PCR with primers for the gene." Which doubt is left, and which one line in the methods would remove it?
:::
