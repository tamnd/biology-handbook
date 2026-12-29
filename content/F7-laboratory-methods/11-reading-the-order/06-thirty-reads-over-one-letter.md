---
title: Thirty reads over one letter
---

Thirty people stand round a car accident and are asked for the colour of the first car. Twenty-nine say blue, one says green. No witness is perfect. The *group* is much better than each of its members, as long as they did not agree beforehand on what to say.

A machine that is wrong once in 100 letters would put more than 100,000 false letters into the genome of yeast. Nobody could use that. So each place is read many times, by reads that come from different pieces of DNA. They are laid over each other, and the majority decides, as in @fig:f7-11-depth (a).

## How many reads over each letter?

::: definition def:f7-11-depth (Read depth) {lean="none: a term of laboratory practice"}
The **read depth** at a letter is the number of reads that lie over it. The mean read depth of a genome is the number of all letters read, divided by the number of letters in the genome.
:::

With the sign $c$ for the mean depth, the yeast file of the opening has $8878335$ pairs of reads, each with two ends of $151$ letters. That makes $2681257170$ letters. The genome has $12157105$, so
$$ c = 2681257170/12157105 = 220.6 $$
Each letter was read about 220 times on average.

::: figure fig:f7-11-depth {fig=f7-11-depth width=1 alt="(a) Thirty grey bars, the reads, lie at different places under each other. All of them cross one marked column. In the column stand 29 dots and one cross. (b) The share with no read, in percent, against the depth from 0 to 5. A falling line goes through 37 at depth 1 and 14 at depth 2. Nine dots for the yeast reads fall more slowly and end at 22 at depth 2.1."}
What depth does. (a) Thirty reads over one letter, their starts drawn by lot; one read (the cross) disagrees. (b) The part of the genome with no read. Line: the rule. Dots: the first yeast reads of the file, up to depth 2.1.
:::

## When does the majority fail?

Say that each read is wrong at a place with the chance 0.01, each by its own chance. The majority fails when at least half of the reads are wrong. To be on the safe side, let all wrong reads say the *same* wrong letter. That is the worst case.

One way for $k$ of $n$ reads to be wrong, these $k$ and not the others, has the chance $0.01^k \times 0.99^{n-k}$. Multiply this by the number of ways to choose $k$ reads of $n$. This is the binomial rule, the same as for the number of sixes in $n$ throws of a die.

::: example ex:f7-11-majority (Three reads, then thirty)
*Three reads.* The majority fails when two or three are wrong. There are 3 ways to choose two reads, and one way to take all three:
$$ 3 \times 0.01^2 \times 0.99 + 0.01^3 = 0.000298 $$
That is 3 in 10,000. For a genome of 12,157,105 letters it still makes about 3,600 false ones.

*Five reads.* Three or more must be wrong. The chance is 0.00000985, and that makes about 120 false letters in the genome.

*Thirty reads.* At least 15 must be wrong. There are 155,117,520 ways to choose 15 of 30, so the largest term is
$$ 155117520 \times 0.01^{15} \times 0.99^{15} = 1.33 \times 10^{-22} $$
The rest adds little.
:::

So the answer to the first question of Predict is: less than once in a whole genome, by far. The [[replication]] of Volume F4 does its work here at each letter.

That number, $10^{-22}$, should make you suspicious. No measurement in biology is that good. The arithmetic is right, so the fault must be in what we put in: *each by its own chance*.

## The letters with no read

Thirty reads on average does not mean thirty at each place. The pieces fall like drops of rain on a pavement. Some stones get many, some get none.

You know the rule for this from Chapter 9, Copying. There molecules fell into tiny wells, and at a mean of $c$ molecules the part $e^{-c}$ of the wells stayed empty. Put letters in place of wells and reads in place of molecules. Eric Lander and Michael Waterman worked it out for pieces of a genome in 1988 [@lander1988].

::: example ex:f7-11-no-read (How much is missing?)
At depth 1 there are as many letters read as the genome has. Still the part with no read is $e^{-1} = 0.368$, more than a third. That answers the second question of Predict.

At depth 10 the part is $e^{-10} = 0.0000454$. Of 12,157,105 letters that is
$$ 0.0000454 \times 12157105 = 552 $$
letters. At depth 30 it is less than one letter in the whole genome.
:::

Is the rule right for true reads? @fig:f7-11-depth (b) shows a test. We added the yeast reads step by step and counted the letters with no read. At depth 1.16 the rule says 31 percent, and we found 40. At depth 2.09 it says 12 percent, and we found 22. The points lie above the line at each step.

So the rule is the *best* case. It holds if each place has the same chance to be read. In truth some stretches are caught less well, for example those with many or with few pairs of G and C [@ross2013]. This is why one plans with more depth than the rule asks for, and marks each place with few reads as "not read".

## What depth does not repair

Now back to the witnesses. Thirty witnesses do not help if all of them looked through the same green window.

*The same error in each read.* Take a run of twelve equal letters and pore reads (@ex:f7-11-read-the-run-curve). Of 82 reads over such runs, 29 gave twelve letters, 39 gave fewer and 14 gave more. Take 100 reads over one such run. About 48 will say "shorter" and about 35 will say "twelve". If most of the "shorter" ones agree on eleven, more reads do not make the vote better. It gets *more certain of the wrong answer*.

*A place where reads do not fit.* A genome has stretches that stand in it twice or many times, letter for letter. A short read from such a stretch fits at each of the copies, and nobody can tell where it belongs [@treangen2012]. In our count, 184,544 of 228,578 short reads found one sure place. What helps is a read that is longer than the copy, so that it reaches the different letters on both sides.

*A fault before the reading.* If the DNA was copied first, and the first copy got a wrong letter, then all its offspring carry it. This is the [[pseudoreplication]] of Volume F4: thirty reads of one copied molecule are one witness who speaks thirty times.

Against such faults another *kind* of method helps, one that fails in another place. Short reads are good at runs, and long reads are good at copies. That is why the two are often used on the same DNA.

*What does a reader ask to see?* The way of reading with its year. The depth with its lowest places, and not the mean only. The share of reads that found no place, and the errors in a known DNA. How whole genomes are put together from such reads is the subject of Volume G3.

::: check chk:f7-11-five-five
At one place ten reads lie over a letter. Five say A and five say C. The error of each read is 0.01. Can this be chance? Name two other causes.
:::

::: check chk:f7-11-depth-two
What share of the genome has no read at depth 2, by the rule? The dots in @fig:f7-11-depth (b) lie higher. Name one reason.
:::
