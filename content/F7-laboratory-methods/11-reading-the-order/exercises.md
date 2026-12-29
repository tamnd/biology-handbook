---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Made-up numbers are marked as such.

::: exercise exr:f7-11-gel-by-hand {level=1 kind=data}
From the bottom to the top, the bands of a gel lie in the lanes G, A, A, T, T, C.

1. Write the new strand in the direction 5' to 3'.
2. Write the template strand in the direction 5' to 3'.
3. How many bands does lane T have, and which chain in lane T is the shorter one?
:::

::: exercise exr:f7-11-draw-the-lanes {level=1 kind=context}
Draw the gel with four lanes for a new strand that reads T, T, A, G, C, A, T. Put the shortest chain at the bottom. Then draw next to it the gel for the case that half of the templates have a C in place of the G.
:::

::: exercise exr:f7-11-stop-lottery {level=2 kind=computation}
In a made-up tube the enzyme takes a stop letter at each T with the chance 0.02.

1. Which part of the chains is still growing after 50 letters T?
2. Which part ends at the first T, and which part at the 50th T?
3. The band of the 50th T should be at least half as strong as the band of the first. Which chance of stopping is the largest that does this?
:::

::: exercise exr:f7-11-pile-of-pictures {level=1 kind=data}
Four pictures of three spots, one after the other. Spot 1: green, orange, orange, blue. Spot 2: violet, green, blue, green. Spot 3: orange, orange, orange, orange. Green is A, blue is C, violet is G and orange is T, as in @fig:f7-11-rounds.

1. Write the three reads.
2. In a fifth picture spot 3 shines orange and blue at once, half and half. Give two causes.
3. Which further picture would help you to decide between them?
:::

::: exercise exr:f7-11-halfway {level=2 kind=derivation}
In each round the part $q$ of the strands gets out of step.

1. Show that the part in step after $n$ rounds is $(1-q)^n$. What do you assume about the rounds?
2. Find the round in which half of the strands are out of step, for $q = 0.014$ and for $q = 0.009$.
3. Show that for small $q$ this round is about $0.69/q$.
:::

::: exercise exr:f7-11-one-bad-field {level=2 kind=data}
Take the numbers of @ex:f7-11-bad-field.

1. What would the rate of wrong letters in round 83 be if all of the 19 fields were like field 1208?
2. By what factor does the one field lift the rate of the whole round?
3. A program looks only at the mean of each round. How many bad fields of 19 must there be before the rate of the round passes 5 in 100? Would you trust this program?
:::

::: exercise exr:f7-11-group-of-letters {level=2 kind=derivation}
A new pore has a narrow place that holds $m$ letters.

1. How many levels are there for $m = 3$, 5 and 9?
2. In a run of $r$ equal letters with $r \ge m$, for how many levels in a row does the current stay the same?
3. A longer narrow place makes more levels, which lie closer together. What does it make better? Which two wishes for a pore are at odds here?
:::

::: exercise exr:f7-11-circle-time {level=2 kind=estimation}
An enzyme copies three letters each second (a made-up number of the right order). The piece of DNA has 13,500 letters.

1. How long do ten passes take, in hours?
2. The dye and the light wear the enzyme out after 30 hours. How many passes does a piece of 30,000 letters get?
3. What must a planner choose between?
:::

::: exercise exr:f7-11-five-reads {level=2 kind=computation}
The error of a read is 0.1 at each place, as in early pore reads. All wrong reads name the same wrong letter.

1. How often does the majority fail with 3 reads?
2. With 5 reads it fails in 0.00856 of the places. How many places is that in the 12,157,105 letters of yeast?
3. With 9 reads it is 0.00089. Is it true that more depth can make up for worse reads? What must hold for the errors?
:::

::: exercise exr:f7-11-plan-with-e {level=2 kind=computation}
The genome of yeast has 12,157,105 letters. A short read has 150.

1. How many reads give the depth 8?
2. How many letters get no read at depth 8, by the rule?
3. From which depth on do you expect fewer than one letter with no read?
4. Give two reasons why the true number is larger.
:::

::: exercise exr:f7-11-why-e {level=3 kind=derivation}
A genome has $G$ letters, and $N$ reads of $L$ letters fall on it by lot. Leave the ends of the chromosomes aside.

1. What is the chance that one read does *not* lie over a given letter?
2. What is the chance that none of the $N$ reads does?
3. Show that this comes close to $e^{-c}$ with $c = NL/G$ when $G$ is much larger than $L$.
4. Which step fails for a stretch that stands twice in the genome?
:::

::: exercise exr:f7-11-run-vote {level=2 kind=data}
Use the numbers for runs of ten letters: 155 right, 27 too short, 8 too long.

1. Which length has the majority if many reads lie over one such run?
2. Do the same for twelve letters: 29 right, 39 too short, 14 too long.
3. Between which lengths does depth stop to help and begin to mislead? Which other assumption have you made about all runs of one length?
:::

::: exercise exr:f7-11-find-the-doubt {level=1 kind=context}
Name for each finding the cause that you would test first, and how.

1. All reads of a file end with a long row of G.
2. In one round, one corner of the plate has five times as many errors.
3. A letter differs from the known genome in 14 of 30 reads.
4. In a run of 14 A nearly each pore read gives another length.
:::

::: exercise exr:f7-11-order-of-tests {level=3 kind=data}
Open `rounds.csv` of the data set `yeast-two-reads`. Its column `score_under_30` counts the letters of which the machine was less sure.

1. Draw the part of wrong letters and the part of unsure letters against the round.
2. In which rounds do the two agree, and in which do they not?
3. Did the machine know that round 83 was bad? What follows for a program that throws out unsure letters?
:::

::: exercise exr:f7-11-methods-section {level=3 kind=context}
Find an open article that reads the DNA of a yeast, a plant or a harmless bacterium. Look into its methods and note: the way of reading and the machine, the length of the reads, the mean depth, the share of reads that found no place, and a control with known DNA. Which of the five are missing? Write one sentence on what you therefore do not know.
:::
