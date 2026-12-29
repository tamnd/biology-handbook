---
title: A profile of repeats
---

AATG AATG AATG AATG AATG AATG. In the DNA of the T24 cells stand these six words, one behind the other, on a chromosome 11. In your own DNA there is the same spot. Perhaps you have six of the words there too, or seven, or nine.

## A word that is said again

The human genome is full of short words of two to six letters that are repeated a few times. They are called short tandem repeats, or STR for short. *Tandem* means one behind the other, like two riders on one bicycle. When a cell copies such a stretch, the new strand can slip by one word, and then a child has seven where the parent had six. Over thousands of generations this has made many forms of each stretch, its [[allele>|alleles]].

So here is a mark with many forms. In 1991 Edwards and co-workers described such places as marks of a person [@edwards1991]. The place in our example is called TH01.

You have two copies of chromosome 11, one from each parent. So at TH01 you have two numbers. When they are the same, only one number is written down.

::: definition def:f7-03-str-profile (STR profile) {lean="none: a term of laboratory work"}
The **STR profile** of a person or of a cell line is the list of the numbers of repeats at a fixed set of places in the DNA. Each place has one or two numbers.
:::

## How do you count what you cannot see?

The method turns the number of words into a length, and it measures the length. @fig:f7-03-repeat-strip shows the steps.

::: mechanism mech:f7-03-count-repeats (From repeats to a number)
1. **Find the place.** On both sides of the repeats stand letters that are the same in nearly all people. They mark the start and the end.
2. **Copy the piece.** An enzyme copies the DNA between the two marks, again and again, until there are millions of copies. The two copies of the chromosome give two kinds of pieces. (Chapter 9, Copying.)
3. **Sort by length.** The pieces move through a gel in an electric field. Short ones move farther in the same time, and a coloured mark on each piece gives a signal when it passes the light. (Chapter 7, Gels.)
4. **Compare with a ladder.** Beside the sample run pieces with a known number of repeats. A peak at the same length as the step 6 has six repeats.

::: figure fig:f7-03-repeat-strip {fig=f7-03-repeat-strip width=1 alt="Four panels. 1: two strands, one from each parent, with six and nine small boxes between equal ends. 2: many copies of a short and a long piece. 3: a gel lane, with the short pieces lower than the long ones. 4: a trace with two peaks above the steps 6 and 9 of a ladder."}
:::
:::

::: example ex:f7-03-length-to-number (Letters into repeats)
At a place with a word of four letters, the two fixed ends have 159 letters together. (This is an example with made-up numbers.) A sample gives two pieces, of 183 and 198 letters. Take away the ends: $183 - 159 = 24$ and $198 - 159 = 39$ letters. Divide by four: $24/4 = 6$, and $39/4 = 9.75$.

Nine and three quarters? There is an allele at TH01 in which one word has lost a letter, so it has nine full words and three letters more. It is written 9.3, and this is no decimal number.
:::

## Two profiles side by side

@fig:f7-03-profile-match shows the published profiles of four lines in Cellosaurus [@cellosaurus2026].

::: figure fig:f7-03-profile-match {fig=f7-03-profile-match width=1 alt="A table with four rows: T24 bladder, ECV304 blood vessel, JCA-1 prostate, PC-3 prostate. Nine columns are places in the DNA. Numbers that a row shares with T24 stand on dark ground: nearly all for ECV304 and JCA-1, four for PC-3. At the right stands the match with T24."}
Profiles of four lines at nine places. Dark: a number that T24 has too. The names say bladder, blood vessel, prostate and prostate. Data from Cellosaurus.
:::

Read down one column first. At D18S51 the first three rows have 16 and 18, and PC-3 has 14 and 15. Then read along the row of JCA-1. It was sold as a line from the prostate, like PC-3. Its numbers follow T24, place after place. To say how well two profiles agree, count the numbers that they share:
$$ \text{match} = \frac{2 \times \text{shared numbers}}{\text{numbers in profile 1} + \text{numbers in profile 2}}. $$
Two equal profiles give 1, or 100 percent.

::: example ex:f7-03-match-ecv (T24 and ECV304, number by number)
Cellosaurus has both lines at 13 places. The profile of T24 has 19 numbers, that of ECV304 has 17, and all 17 are in T24 too. The match is $2 \times 17/(19 + 17) = 34/36 = 0.94$, or 94 percent. ECV304 has no number that T24 lacks. It has *lost* two.
:::

A tumour line loses pieces of chromosomes over the years, and a number goes with each piece. So two bottles of one line seldom give 100 percent. How much may they differ? Masters and co-workers compared 253 lines at six places in 2001, and set the limit at 80 percent [@masters2001]. A later study with 2,279 profiles found related lines at 80 percent or more and unrelated ones below 50 [@capesdavis2013]. Between them, from 50 to 79, lie a few unclear cases. For these you read more places.

Two strangers do not have a match of zero, for they share some numbers by chance. In our data the closest strangers, A-549 and MCF-7, have a match of 55 percent, and the most distant pair has 16. A match of 40 percent is no sign that two lines are cousins. It is noise.

## Can two people have one profile?

A match of 94 percent agrees with the claim that both bottles hold cells of one person. The rival explanation is chance. Take a simple rule, in round numbers: at one place, two people without common family have the same pair of numbers about once in ten. (From three places together, Edwards and co-workers found one in 500, about one in eight for each place [@edwards1991].) If the places are independent, the chances multiply.

::: example ex:f7-03-chance-agreement (Eight places, thirteen places)
With one in ten at each place, the chance that two strangers agree at eight places is $0.1^{8}$, one in a hundred million. At 13 places it is $0.1^{13}$, one in ten trillion.

There are about eight billion people. For one pair of bottles, chance is no rival at 13 places.
:::

The rule fails where its two assumptions fail. Identical twins have one profile, and brothers and sisters share many numbers. And places are less independent inside a small group of people who marry among themselves.

What does the profile leave open? It names the person and not the tissue, and it does not say what the cells have become. It speaks of human cells only: cells of a mouse give, as a rule, no peak.

A guest that makes up one cell in a thousand gives peaks a thousand times lower than the others, and they drown in the noise. So one test on one day is not enough. A laboratory tests when a line arrives, when it is frozen, and at the end of the work.

A sample with *three or four* numbers at many places is a warning of its own. One person has two copies of each chromosome, so there should be one or two. A tumour can have a third number here and there. Three or four at most places mean two people in one bottle.

## A family tree with one wrong label

With many lines, a drawing helps. Join the two profiles with the best match first, then join the next best, and go on until all hang together. Robert Sokal and Charles Michener described this in 1958 for the grouping of living things [@sokal1958]. @fig:f7-03-line-tree shows it for eight lines.

::: figure fig:f7-03-line-tree {fig=f7-03-line-tree width=1 alt="A tree on its side with eight tips and a scale for the match from 20 to 100 percent. T24 bladder and ECV304 blood vessel join at 94 percent. All other joints lie between 28 and 55 percent, in a grey zone with the words chance level."}
Eight lines, joined by the match of their profiles. The grey zone is where strangers meet by chance.
:::

::: tree tree:f7-03-lines (Eight cell lines by their profiles) {data=false-lines fig=fig:f7-03-line-tree}
Source: profiles of eight lines at up to 13 places, from Cellosaurus [@cellosaurus2026]. Method: average linkage on the distance, 100 minus the match in percent [@sokal1958]. No support values were calculated. Only the joint of T24 and ECV304 says something about descent.
:::

Look for the label that does not fit. All other lines stand on long branches, each one a person. ECV304 hangs on the same twig as T24, and its label says "blood vessel".

Do not read more. PC-3 stands beside K-562, and no family tie is behind this. A tree program draws a joint for strangers as neatly as for twins. That is why the grey zone is in the figure.

## Do it yourself: one bottle and four suspects

::: lab lab:f7-03-match-a-bottle (Which line is in the bottle?) {kind=data data=false-lines minutes=45 alt="A sheet of paper with a table. One row for the bottle JCA-1 and four rows for the suspects T24, PC-3, A-549 and MCF-7, with circles around the numbers that agree."}
You need paper and the table below, with published profiles from Cellosaurus [@cellosaurus2026]. No sample, no cells and no apparatus are needed.

| Place | Bottle JCA-1 | T24 | PC-3 | A-549 | MCF-7 |
| --- | --- | --- | --- | --- | --- |
| D3S1358 | 16 | 16 | 16 | 16 | 16 |
| D5S818 | 10, 12 | 10, 12 | 13 | 11 | 11, 12 |
| D7S820 | 10, 11 | 10, 11 | 8, 11 | 8, 11 | 8, 9 |
| D8S1179 | 14 | 14 | 13 | 13, 14 | 10, 14 |
| D13S317 | 12 | 12 | 11 | 11 | 11 |
| D18S51 | 16, 18 | 16, 18 | 14, 15 | 14, 17 | 14 |
| D21S11 | 29 | 29 | 29, 31.2 | 29 | 30 |
| FGA | 22 | 17, 22 | 24 | 23 | 23, 25 |
| vWA | 17 | 17 | 17 | 14 | 14, 15 |

*Question.* The label says: prostate, from a man of 67. Which of the four suspects is in the bottle?

*Your prediction.* Look at the table for ten seconds. Write down one name, and guess its match in percent.

1. Count the numbers in the profile of the bottle. Count them for each suspect.
2. Circle in each column of a suspect the numbers that the bottle has at the same place. Count the circles.
3. Calculate the four matches with the formula.
4. Which suspects lie above 80 percent? Which lie in the range of strangers?
5. A tenth place, amelogenin, differs between the X and the Y chromosome. The bottle shows only X. So does PC-3, whose donor was a man. What can you conclude from the missing Y, and what not?
6. *A control.* Calculate the match of PC-3 with A-549 in the same way. What is this number good for?

The full profiles are in the file `profiles.csv` of the data set.
:::

::: check chk:f7-03-lab-numbers
Write down your four matches from @lab:f7-03-match-a-bottle. Which sentence may you now write about the bottle, and which one would say too much?
:::
