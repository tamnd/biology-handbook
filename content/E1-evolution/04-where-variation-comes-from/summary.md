---
title: Summary
---

@fig:e1-04-summary shows the whole argument in two rows.

::: figure fig:e1-04-summary {fig=e1-04-summary width=1 alt="Two rows, each with three family trees of cells side by side, sixteen cells at the foot of each tree. The upper row is headed if contact made the change, and marked with a cross: all branches are open until the last line, where one or two filled cells stand at scattered places, with the counts 1, 2 and 1. The lower row is headed if the change came first, and marked with a tick: one tree has no filled cell, one has a single filled cell, and one has a whole filled branch in the accent colour, with the counts 0, 1 and 8."}
:::

Bacteria that survive a phage pass their resistance to their daughters. Two accounts fit that fact. On the contact account the phage causes the change, and on the growth account the change was there before and the phage removes all others (@sec:does-need-cause-the-change). One plate cannot decide between them, because the test for the change is also its suspected cause.

A set of cultures can decide. Rare, independent events give counts whose [variance-to-mean ratio]{.idx} is near 1 (@def:e1-04-variance-to-mean). If mutations come during growth, an early one leaves a large family, and a [jackpot culture]{.idx} appears now and then (@def:e1-04-jackpot, @mech:e1-04-jackpot). So the growth account predicts a ratio far above 1 for separate cultures, and a ratio near 1 for samples of one culture (@sec:two-predictions).

Luria and Delbrück counted both in 1943. Ten samples of one culture had a ratio of 1.1. Twenty separate cultures had a ratio of 66, with eleven zeros and one count of 107 (@ev:e1-04-fluctuation). The result rules out resistance that arises on contact only (@sec:the-counts-of-1943).

The cultures with no mutant hold a measurement. With a mean of $m$ mutations in a large culture, the share with none is $e^{-m}$ (@prop:e1-04-no-mutant). In one experiment 29 of 87 cultures had none, so $m$ was 1.10, and the rate was about 5 in a thousand million divisions.

A simulation of both accounts shows the two shapes (@sim:e1-04-luria-delbruck, @sec:cultures-with-none).

[Replica plating]{.idx} copies all colonies of a plate with velvet (@def:e1-04-replica-plating). The Lederbergs found that resistant colonies come up at matching places on several copies, and they raised a resistant strain whose ancestors had never met the phage (@ev:e1-04-replica, @sec:the-velvet-copy).

Mutation is [random]{.idx} with respect to need: its chance does not depend on its use (@prin:e1-04-random). It is not random in the sense of a fair die. There is [mutation bias]{.idx} between kinds, places and parents (@def:e1-04-mutation-bias), and the conditions can change the total rate (@sec:what-random-means).

Mutation is the first source of variants, and there are two more. Recombination makes new mixtures of alleles, and [transgressive segregation]{.idx} can put grandchildren outside the range of both parents (@def:e1-04-transgressive).

Gene flow brings alleles from other populations, as one immigrant wolf did in Scandinavia (@ev:e1-04-one-wolf, @sec:new-mixtures-and-new-arrivals).

The supply takes no account of the need at any level, from one letter of DNA to a population (@sec:variation-across-scales). One error in a letter can become a jackpot in a culture, and a stranger can change a population in one season. The need decides which variants stay (@sec:wrong-ideas-about-variation).

## New terms

| Term | Section |
| --- | --- |
| jackpot culture | @sec:two-predictions |
| variance-to-mean ratio | @sec:two-predictions |
| replica plating | @sec:the-velvet-copy |
| mutation bias | @sec:what-random-means |
| transgressive segregation | @sec:new-mixtures-and-new-arrivals |

## Recall

::: check chk:e1-04-recall
1. What does each of the two accounts say about the moment when a bacterium becomes resistant?
2. What is the variance-to-mean ratio, and why is it near 1 for rare independent events?
3. What makes a jackpot culture, and why are such cultures rare?
4. Which plates were the control in the experiment of 1943, and what did they show?
5. A culture has a mean of two mutations. What is the chance that it has no mutant?
6. How did the Lederbergs obtain a resistant strain that had never met the phage?
7. What does random mean when it is used of mutation? Name one thing that it does not mean.
8. (Chapter 2.) Which part of natural selection does this chapter explain, and which parts does it leave to others?
9. (Volume G1, Chapter 11.) How can one gene have a forward mutation rate that is larger than its reverse rate?
10. (Volume F4, Chapter 2.) What does a control group tell you that the treated group by itself cannot?
:::
