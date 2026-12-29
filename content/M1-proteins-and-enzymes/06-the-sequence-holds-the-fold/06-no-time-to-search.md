---
title: No time to search
---

In 1969 Cyrus Levinthal told a meeting in Illinois how to fold a protein "graciously". He began with a count. Take a chain of 150 amino acids. Each link can turn about its bonds, and each turn can stand in several ways. He came to something like $10^{300}$ shapes. And yet, he said, proteins fold in seconds, and in that time a chain cannot try more than about $10^{8}$ of them [@levinthal1969]. **How does it find the one?**

::: estimate est:m1-06-blind-search (How long would a blind search take?)
*Question.* A chain tries all its shapes, one after the other. How long does this take?

*Known.* Ribonuclease has 124 links, so 123 joints. Give each joint only 3 positions. Let the chain try $10^{13}$ shapes in a second. That is about as fast as atoms swing to and fro, so nothing can be faster.

*Shapes.* $3^{123} = 5 \times 10^{58}$.

*Time.* $5 \times 10^{58}/10^{13} = 5 \times 10^{45}$ seconds. A year has $3.2 \times 10^{7}$ seconds, so this is about $10^{38}$ years.

*Compare.* The universe is about $1.4 \times 10^{10}$ years old.

*Answer.* The search would take more than $10^{27}$ times the age of the universe.
:::

People call this Levinthal's paradox. He meant it as a sign that there *is* no blind search. The chain must be led, and in the same talk he guessed how. Links that are near each other along the chain find contacts quickly, and these contacts lead to the next ones.

## A hundred dials

A lock has 100 dials with 3 settings each. It opens when all dials are right. If it tells you nothing until then, you have to go through up to $3^{100}$ settings, a number with 48 digits.

Now take a worn lock. Each dial clicks when it stands right. You turn the first dial until it clicks, then the second, and so on. After 300 turns at the most the lock is open. The number of settings is the same as before, but now a *part* of the solution can be felt.

A chain feels such parts. When three oily side chains meet, the chain has a slightly lower free energy than before, and it will stay so a little longer. Robert Zwanzig and co-workers worked out in 1992 that a small bias is enough. If each wrong step costs only a few times the heat energy $RT$, the search shrinks from the age of the universe to a time that fits life [@zwanzig1992].

## Downhill with bumps

This gives another picture of the search. @fig:m1-06-funnel shows two landscapes of energy.

::: figure fig:m1-06-funnel {fig=m1-06-funnel width=1 alt="Two landscapes with energy upwards. Left, a plain with one hole: a flat line with a single narrow shaft that goes far down. A ball on the plain has arrows to both sides, and a folded chain stands beside the shaft. Right, a slope with bumps: a wide funnel with uneven walls. An open chain lies above its rim, a half-folded chain in the middle and a compact chain at the bottom. An arrow points down along the wall."}
Two ideas of the search. Left: only the finished shape is better than the others, so a chain would have to find the hole by luck. Right: each good contact brings the chain a little further down. Sideways stands the variety of shapes, wide at the top and narrow at the bottom. A drawing of an idea, not of measured energies.
:::

On the left only the finished shape is good, and all others are equally bad. A chain on this plain searches blindly. On the right each good contact helps. Many ways lead down, and different chains of the same protein may take different ones. The small bumps are wrong contacts that have to open again.

So proteins fold fast because their random shaking leads them downhill in energy [@dill2012]. For a given sequence it is still hard to say beforehand which steps come in which order.

How fast is folding, then? A piece of 35 links from the protein villin of the chicken, improved by hand, folds in 0.7 millionths of a second at \qty{27}{°C} [@kubelka2006]. That is close to the shortest time that theory allows for a chain of this length [@kubelka2004]. Larger proteins need milliseconds to minutes.

## Why it took ribonuclease 20 hours

If small proteins fold in less than a second, why did Anfinsen's tube need so long? Because of the bridges. You can stop the closing of bridges at any time with acid, separate the chains, and look where each bridge sits. The first ones close here and there, and many are wrong. The slowest step is the trade of wrong bridges for right ones [@araiiwaoka2021]. A wrong weak contact is a small bump on the way down. A wrong covalent bond is a pit with steep walls.

In the cell an enzyme helps, protein disulfide isomerase, and the hours become minutes [@mullane2020]. It sits in the [[endoplasmic-reticulum>|endoplasmic reticulum]], where the cell closes the bridges of proteins that will be sent outside. It opens and closes the bridges of whatever protein, and the sequence decides which ones stay.

## Help in the crowd

A cell is nearly as crowded as egg white, and proteins are made there one link after another by the [[ribosome>]]. So why do they not clump? Many do need help. *Chaperones* are proteins that catch other proteins while their oily parts still lie open, and give them time or a closed room in which to fold [@hartl2011]. Like the isomerase, they keep a chain from going wrong, and they carry no plan of its shape. Sometimes it goes wrong all the same. Clumps of misfolded protein are found in the brain in Alzheimer's and in Parkinson's disease, and what part they play is a matter of research. Volumes C7 and M6 come back to this.

## Can a computer read the fold?

If the sequence holds the fold, someone should be able to read it. The program AlphaFold, described in 2021, learned from known structures and from families of related sequences, and it works out the shape of many proteins about as exactly as an experiment does [@jumper2021]. That answers the question about the *result*. How a chain gets there, how firm the fold is, and what chains without a single shape do are still partly open. Volume M10 tells you how to use such a predicted structure and when to doubt it.

::: check chk:m1-06-two-positions
Do the estimate again with 2 positions for each joint and 100 joints. How many years does the blind search take at $10^{13}$ shapes in a second? (Use $2^{10} \approx 10^{3}$.)
:::

::: check chk:m1-06-isomerase
A classmate says: "Protein disulfide isomerase is the template that Anfinsen looked for." What do you answer?
:::
