---
title: A million short reads
---

In a machine lies a plate of glass, no bigger than a hand. A light goes on for a moment, and the plate is covered with tiny coloured points, like a town at night seen from an aeroplane. A camera takes a picture. A liquid runs over the glass, and the light comes on again. The points stand where they stood. But many of them now have another colour.

Each point is a piece of DNA in the act of being read, one of millions. The step to this was to give up the gel. The reading now takes place *while* the chain grows, one letter at a time, and nothing is sorted by length. @fig:f7-11-rounds shows how.

## A stop that can be taken back

::: mechanism mech:f7-11-rounds (One letter, one picture)
1. *One piece.* A single strand of DNA is tied to the glass at one end.
2. *A cluster.* The piece is copied on the spot, again and again, until a small patch is full of equal strands. One strand gives too little light for the camera, and a patch gives enough.
3. *Add and look.* All four letters come in, each with its own colour and each with a stop. The enzyme puts one letter on each strand and can do no more. A picture shows the colour of each cluster.
4. *Clean.* The dye and the stop are taken away. The strand has its hook back, and the next round can begin.

::: figure fig:f7-11-rounds {fig=f7-11-rounds width=1 alt="Four panels on a plate of glass. 1: one blue strand stands on the glass. 2: many equal blue strands stand close together. 3: beside each a short orange strand has grown, and a coloured dot and a black bar sit at its end. 4: the dots and bars are gone. Below, five round pictures of the same three spots. Read from left to right, the first spot gives T G A C T, the second C A G T A, the third G G T C A."}
:::
:::

The stop letter of Sanger ended a chain for ever. This one ends it for one round. What the camera gets is a pile of pictures. Take one spot and go through the pile, and you have one read.

::: definition def:f7-11-short-read (Short-read sequencing) {lean="none: a term of laboratory practice"}
**Short-read sequencing** reads millions of short pieces of DNA side by side. Each piece becomes a cluster of equal copies, all copies grow by one letter in each round, and a picture after each round shows which letter it was.
:::

David Bentley and co-workers described the method in 2008 [@bentley2008]. Their clusters were about one micrometre wide, and their reads were short, 35 letters. But there were so many reads that each place in the genome was read more than 30 times on average.

*What is measured?* The colour of a spot in each picture. *What is assumed?* That all strands of the spot are equal, and that all of them have grown by the same number of letters.

## Out of step

The second assumption is where it begins to fail. Think of a thousand people who walk side by side to the beat of a drum. At each beat one or two miss a step, and one or two take a double step. After ten beats you see a line. After a hundred beats you see a crowd.

In a cluster a strand misses a round when no letter reaches it, and it runs ahead when a letter without a stop slips in. Martin Kircher and co-workers found rates in 2009: in each round about 0.5 percent of the strands fell behind, and about 0.4 percent ran ahead [@kircher2009]. For the chemistry before it, the rates were 0.8 and 0.6 percent.

::: example ex:f7-11-in-step (How many are still in step?)
The part that falls out of step in one round is $0.005 + 0.004 = 0.009$. So 0.991 of the strands stay in step in each round. After 36 rounds the part in step is
$$ 0.991^{36} = 0.722 $$
and after 100 rounds
$$ 0.991^{100} = 0.405 $$
So at letter 100 more than half of the strands show the light of a neighbour.
:::

The colour of the spot becomes a mixture. The computer takes the light of the neighbours off again by calculation, or else no read could have 151 letters. But the doubt that is left grows towards the end.

@fig:f7-11-out-of-step (b) shows it in the yeast reads of the opening. We laid 184,544 of them along the known genome of this yeast and counted the letters that disagree. At round 20 it is 0.5 in 1,000. At round 149 it is 2.1, about four times as many. So the last letters are the worse ones, and the crowd is the likely cause. Another study found the same rise and gave the same reason [@schirmer2015].

::: figure fig:f7-11-out-of-step {fig=f7-11-out-of-step width=1 alt="(a) Two falling curves of the share of copies in step, in percent, against the round. The older chemistry falls to 24 at round 100, the newer one to 40. (b) Wrong letters per 1,000 against the round for the yeast reads. The curve falls from 8 at round 1 to about 0.5 at round 20, then climbs slowly to 2 at round 149. At round 83 one point stands far above, at 11."}
Out of step. (a) The share of strands in step, calculated from the rates of 2009. (b) Wrong letters in each 1,000, round by round, counted in the first reads of the yeast file. Round 1 is bad too, and our count does not tell why.
:::

## One bad picture

One point in the figure does not fit. At round 83 there are 11 wrong letters in 1,000, ten times as many as in round 82 or 84. No crowd does that, for a crowd does not fall into step again.

::: example ex:f7-11-bad-field (Who is to blame for round 83?)
The camera takes the plate field by field, and the start of our file comes from 19 fields. In round 83 field 1208 has 1,857 wrong letters of 8,591. That is $1857/8591 = 0.216$, more than one letter in five. The other fields have $2031 - 1857 = 174$ wrong letters of $180131 - 8591 = 171540$, and
$$ 174/171540 = 0.00101 $$
as in the rounds before and after. In rounds 82 and 84 field 1208 has 9 and 16 wrong letters. So one picture was spoiled, of one field in one round. The file does not say by what.
:::

The machine wrote no N here. It wrote letters, and many were wrong. What gave the picture away was a *known sequence* to compare with. That is the positive control of this method.

Now you can also solve the riddle of the opening. The names of the six rows with an N at letter 123 carry their places on the glass: they lie side by side at the edge of one picture. In round 123 this edge was lost. A fault of the DNA would follow the DNA. This one followed the *place and the round*.

One more false letter belongs here. Some pieces are shorter than the read. When the piece ends, no light comes, and a machine with two colours reads "no light" as G. The read then ends with a long row of G that no yeast has [@chen2018c].

::: check chk:f7-11-half-step
A new chemistry halves both rates of Kircher: 0.25 percent fall behind and 0.2 percent run ahead. Which part is in step after 100 rounds? After how many rounds is it as bad as the old one was after 100?
:::

::: check chk:f7-11-mixed-cluster
Two different pieces of DNA landed so close together that they grew into one spot. What does the camera see in each round? How could a program notice it in the first 25 rounds and throw the spot away?
:::
