---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Where a problem gives made-up numbers, it says so.

::: exercise exr:b1-10-weak-and-strong-signs {level=1 kind=context}
A microbe has the following signs. For each say whether it is a weak or a strong sign of kinship, and why.

1. It is a ball.
2. Its membrane has ether lipids with branched tails.
3. It lives in hot water.
4. Its 16S gene is 99 percent like that of a known species.
:::

::: exercise exr:b1-10-pieces-by-hand {level=1 kind=computation}
Two made-up strands of 25 letters:

- A: AACUUGCCAAUGUACCAGAAUUCCG
- B: UACCAGCAAUGGAAUUCCGACAUUG

1. Cut each after each G. Which pieces have six letters or more?
2. Which of these does the other strand have too?
3. Calculate $S_{AB}$.
:::

::: exercise exr:b1-10-chloroplast-counts {level=1 kind=computation}
In the data set, *Synechocystis* has pieces with 551 letters, and the chloroplast of the thale cress 521. They share pieces with 178 letters.

1. Calculate $S_{AB}$.
2. The chloroplast and the nucleus of the same plant have $S_{AB} = 0.06$. What do the two numbers say together?
:::

::: exercise exr:b1-10-name-clinic {level=1 kind=context}
Something is wrong in each sentence. Say what.

1. "I read the genome of a cell from mud and gave it a valid name under the older code."
2. "The phylum Bacillus has many makers of spores."
3. "Our type strain lies in the freezer of our own laboratory, and we send it to nobody."
4. "Since 2021 the Firmicutes are extinct."
:::

::: exercise exr:b1-10-which-domain {level=1 kind=context}
Which domain is it most likely, and which sign tells you?

1. No nucleus, protein tiles on an ether membrane, makes methane.
2. No nucleus, a wall that lysozyme cuts.
3. A nucleus and a wall of cellulose.
4. A genome from sea mud with a gene for actin and a 16S gene close to that of *Promethearchaeum*.
:::

::: exercise exr:b1-10-table-of-1977 {level=2 kind=data}
Six rows of the table of 1977, with $S_{AB}$ [@woese1977]. The two methane makers are the rod from the sludge and *Methanosarcina barkeri*.

| | Yeast | Duckweed | *E. coli* | *Bacillus* | Rod | *M. barkeri* |
| --- | --- | --- | --- | --- | --- | --- |
| Yeast | 1 | 0.29 | 0.05 | 0.08 | 0.11 | 0.08 |
| Duckweed | 0.29 | 1 | 0.10 | 0.06 | 0.10 | 0.07 |
| *E. coli* | 0.05 | 0.10 | 1 | 0.25 | 0.11 | 0.12 |
| *Bacillus* | 0.08 | 0.06 | 0.25 | 1 | 0.11 | 0.12 |
| Rod | 0.11 | 0.10 | 0.11 | 0.11 | 1 | 0.30 |
| *M. barkeri* | 0.08 | 0.07 | 0.12 | 0.12 | 0.30 | 1 |

1. Find the mean of the values between the methane makers and the two bacteria, and between the methane makers and the two eukaryotes.
2. What would you expect if the methane makers were odd bacteria?
3. Yeast and *E. coli* share 0.05 here and 0.035 in our data set. Give a reason why the two need not agree.
:::

::: exercise exr:b1-10-hidden-again {level=2 kind=computation}
Human and yeast differ at 186 of 1,152 places, human and the rod from the sludge at 480.

1. Calculate $p$ and $d$ for both pairs.
2. By how much is each count of differences too small, in percent of $d$?
3. What does the formula do when $p$ comes near 0.75, and what does that mean?
:::

::: exercise exr:b1-10-a-quarter-by-chance {level=2 kind=derivation}
Two strands are pure chance, and each letter has the same share, a quarter.

1. Show that they agree at a quarter of their places on average.
2. In another pair of strands the shares are 0.4 for A, 0.1 for C, 0.1 for G and 0.4 for U. How often do they agree now?
3. Two microbes, not close kin, both have much G and C. What can go wrong in a tree?
:::

::: exercise exr:b1-10-which-letters-speak {level=2 kind=data}
Among the 1,152 columns there are some in which each domain has one letter in all its four strands, and two domains agree against the third:

| Two that agree | Against | Columns |
| --- | --- | --- |
| archaea and eukaryotes | bacteria | 45 |
| bacteria and archaea | eukaryotes | 68 |
| bacteria and eukaryotes | archaea | 20 |

1. A friend says: "68 is the largest number, so bacteria and archaea are the nearest kin." On which line of the tree could these 68 changes have happened?
2. Why does the length of that line matter?
3. The archaea have the smallest number. What does that say about their line?
:::

::: exercise exr:b1-10-reads-for-the-rare {level=2 kind=estimation}
A kind of cell makes up one in 10,000 of the DNA in a sample. Its genome has 2 million letters. You want to cover each place 10 times.

1. How many letters of the sample must you read in all?
2. How many times as much is that as the 1.045 billion letters of the study of 2004?
3. How many letters of this genome will still be missed, on average?
:::

::: exercise exr:b1-10-names-to-come {level=2 kind=estimation}
There are 23,008 named species, and one estimate says that this is less than 0.2 percent of all.

1. How many species of bacteria and archaea would there be at least?
2. People name 1,000 species a year (a made-up round number). How long would the rest take?
3. Which of the two numbers is the weak one, and what follows from it for your answer?
:::

::: exercise exr:b1-10-guest-in-the-heap {level=2 kind=context}
A heap of pieces from sea mud is said to be the genome of an archaeon. One of its pieces holds a gene that was known only from eukaryotes. Plan three checks that show whether the gene belongs to the archaeon or came from a neighbour. Say what you expect in both cases.
:::

::: exercise exr:b1-10-four-tips {level=3 kind=derivation}
In a tree with four tips A, B, C and D and one inner line, A and B on one side, add up the distances in pairs: $d_{AB} + d_{CD}$, $d_{AC} + d_{BD}$, and $d_{AD} + d_{BC}$.

1. Show that the first sum is the smallest and that the two others are equal. By how much do they differ from the first?
2. Use the rule on *E. coli* (E), the hay bacillus (H), the rod (R) and human (M). The distances $d$ are: EH 0.209, ER 0.454, EM 0.740, HR 0.413, HM 0.706, RM 0.608. Which pairs stand together, and how long is the inner line?
3. Does the result say where the root is?
:::

::: exercise exr:b1-10-pull-of-long-lines {level=3 kind=derivation}
Four tips have the true tree (A with B, C with D). A and C have changed so much that their letters are pure chance. B and D still have the old letter at each place, except on the short inner line, where 2 percent of the places changed.

1. At which share of the places do A and C agree with each other and differ from the old letter?
2. A simple method counts the places at which two tips share one letter and the two others share another one. It takes the pairing with the most such places. Which pairing wins here?
3. Does it help to read ten times as many letters? What helps?
:::

::: exercise exr:b1-10-headline {level=3 kind=context}
A newspaper prints: "Scientists prove: humans are archaea."

1. Which finding could stand behind it? Name two studies of this chapter.
2. Write the case against it in three sentences, as its best defender would.
3. Write a headline and two sentences of your own that are true and that people will still want to read.
:::
