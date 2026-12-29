---
title: Exercises
---

All data in the exercises are made up, unless a source stands beside them.

::: exercise exr:f7-09-six-rounds {level=1 kind=computation}
You start with one double-stranded piece, and each strand is copied in each round.

1. How many pieces are there after 6 rounds?
2. How many of them have the right length in both strands?
3. After which round are more than nine tenths of the pieces right?
:::

::: exercise exr:f7-09-twenty-five {level=1 kind=computation}
A tube starts with 40 molecules. Use $p = 0.9$.

1. How many are there in the mean after 25 rounds?
2. How many would there be with $p = 1$?
:::

::: exercise exr:f7-09-address-in-yeast {level=1 kind=estimation}
The genome of baker's yeast has 12 million base pairs. Take the letters as drawn by lot.

1. How many places are there on both strands where a word can begin?
2. In how many places would a given word of 12 letters stand by chance?
3. And a word of 18 letters?
:::

::: exercise exr:f7-09-slope {level=2 kind=data}
A tenfold dilution series gives these quantification cycles.

| Molecules at the start | $C_q$ |
| --- | --- |
| 1,000,000 | 16.1 |
| 100,000 | 19.6 |
| 10,000 | 23.1 |
| 1,000 | 26.6 |

1. What is the slope for each factor of ten?
2. How large is $p$?
3. An unknown tube shows 21.0. How many molecules did it hold?
4. Another one shows 33.0. What do you write in the table?
:::

::: exercise exr:f7-09-correct-the-load {level=2 kind=data}
Leaves of a plant were kept in light or in darkness. Three plants were used for each.

| | Light | Darkness |
| --- | --- | --- |
| $C_q$ of a message, means | 22.4 | 25.9 |
| $C_q$ of a message that stays, means | 18.2 | 18.7 |

1. By how many cycles do the two reference values differ, and what does this say about the RNA?
2. Correct for it. How many times more of the message is there in the light, at $p = 1$?
3. What else would you ask to see?
:::

::: exercise exr:f7-09-derive-slope {level=2 kind=derivation}
All tubes of a run cross the threshold when they hold $T$ molecules.

1. Show that a tube with $N$ molecules at the start crosses it at $C_q = \log_{10}(T/N)/\log_{10}(1+p)$.
2. Show that $C_q$ falls on a straight line when it is drawn against $\log_{10} N$, and find the slope.
3. Someone sets the threshold twice as high. What happens to the slope, and what to the $C_q$ of each tube?
:::

::: exercise exr:f7-09-dark-tubes {level=2 kind=computation}
In a digital PCR 4,000 of 20,000 droplets stay dark.

1. What is the mean number of molecules in a droplet?
2. How many molecules were there in all droplets?
3. How many droplets were bright, and by which factor is their number too small?
:::

::: exercise exr:f7-09-all-bright {level=2 kind=estimation}
Suppose that a sample brings 12 molecules to each droplet in the mean, and that there are 20,000 droplets.

1. How many dark droplets do you expect?
2. What can you say about the sample after the run?
3. How strongly would you thin it, so that about a third stays dark?
:::

::: exercise exr:f7-09-sixteenth {level=2 kind=derivation}
You play the cards of @lab:f7-09-cards-and-die from one card, with $p = 0.5$.

1. What are the chances that after two rounds there are 1, 2, 3 or 4 cards?
2. Calculate the mean from these chances and compare it with the proposition.
:::

::: exercise exr:f7-09-read-a-gel {level=2 kind=context}
A gel has these lanes: ladder; no leaf, whole way: no band; water at the copying: a band at 550 base pairs. Known spinach and the teas 1, 2 and 3: a band at 550 each.

1. What does the lane of water say?
2. The blank from the whole way has no band. How can that be, if the bottle is dirty?
3. Which lanes can you use?
:::

::: exercise exr:f7-09-frog-tubes {level=2 kind=estimation}
In a pond with few bullfrogs, 2 of 9 tubes gave copies [@ficetola2008]. Take the chance that one tube gives copies as 2/9.

1. How likely is it that a single tube gives nothing, although the frogs are there?
2. How likely is it that nine tubes all give nothing?
3. What follows for a report that says "one sample, no bullfrogs"?
:::

::: exercise exr:f7-09-slips-in-a-clone {level=2 kind=computation}
You copy a gene of 1,500 letters through 25 doublings.

1. How many slips are in one copy in the mean with Taq, at $1.5 \times 10^{-4}$ for each letter and doubling [@potapov2017]?
2. And with an enzyme that slips $5.3 \times 10^{-7}$ times?
3. Take the slips as falling by lot. Which share of the copies has none, in both cases? Use the rule of the empty wells.
:::

::: exercise exr:f7-09-judge-the-news {level=2 kind=context}
A newspaper writes: "Scientists found DNA of an animal in rock 60 million years old. The sequence is in no data bank, so it cannot be dirt."

1. Which case of this chapter does this repeat?
2. Why is the second sentence no good reason?
3. Name three things that you would look for in the paper.
:::

::: exercise exr:f7-09-find-the-controls {level=3 kind=context}
Take an open paper on plants, yeast or animals in the wild that uses PCR.

1. Say what was copied and what the copies are meant to show.
2. Make a list of the blanks and of the known samples. Which of them went the whole way?
3. Name one doubt that no control of the paper removes, and the control that would.
:::

::: exercise exr:f7-09-two-in-one {level=3 kind=derivation}
In a digital PCR with $m$ molecules for each droplet, a droplet holds none with the share $e^{-m}$ and exactly one with the share $m e^{-m}$.

1. Explain the second formula: start from $N$ molecules and $w$ wells.
2. Which share of the *bright* droplets holds more than one molecule, for $m = 0.1$ and for $m = 1$?
3. Suppose that you break the droplets open and work with single molecules. Which $m$ would you advise, and what does it cost?
:::
