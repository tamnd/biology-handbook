---
title: Exercises
---

One star means a short problem, and three stars mean a small project. The masses of the amino acids are in the table of @sec:peptides-from-one-cut.

::: exercise exr:f7-14-cut-pgk1 {level=1 kind=computation}
The protein Pgk1 of yeast has this stretch near its front: SLSSKLSVQDLDLKDKRVFIRVDFNVPLDGK [@uniprotpgk1yeast].

1. Cut it as trypsin does. How many pieces are there?
2. Calculate the mass of VFIR.
3. Which pieces are too short to name a protein?
:::

::: exercise exr:f7-14-count-the-heads {level=1 kind=computation}
Four groups of peaks begin at the first value, and the next peak follows. Give the charge and the mass of each.

1. 659.86 and 660.19
2. 659.86 and 660.36
3. 659.86 and 660.86
4. 659.86 and 660.11
:::

::: exercise exr:f7-14-dust-in-the-list {level=1 kind=context}
A paper on yeast lists ten proteins that hold on to Hsp104. Two of them are human keratins and one is trypsin from the pig. The authors write that these are "surprising partners".

1. Where do the three come from?
2. Which control would have shown it?
3. Is the search to blame?
:::

::: exercise exr:f7-14-a-row-of-charges {level=2 kind=derivation}
A whole protein flies with many protons and makes a row of peaks, each with one proton more than its right neighbour.

1. Two neighbours stand at $a$ (with $z$ protons) and at $b$ (with $z + 1$ protons), and $p$ is the mass of a proton. Write the mass $M$ in two ways, and derive $z = (b - p)/(a - b)$.
2. A row has neighbours at 1431.5 and 1301.5. What are the charge and the mass?
3. Which protein of this chapter could it be?
:::

::: exercise exr:f7-14-read-another-ladder {level=2 kind=data}
In the open file an ion with two protons was picked at 714.8292 in minute 15.7. These are its y fragments.

| y$_1$ | y$_2$ | y$_3$ | y$_4$ | y$_5$ | y$_6$ | y$_7$ | y$_8$ | y$_9$ | y$_{10}$ | y$_{11}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 175.12 | 289.16 | 390.21 | 461.25 | 589.31 | 690.35 | 804.40 | 951.47 | 1065.51 | 1152.54 | 1281.58 |

1. What is the mass of the peptide?
2. Read ten letters from the steps, and the last one from y$_1$.
3. The front letter is not in the ladder. Find it from the mass of the whole peptide.
4. Find the peptide in @fig:f7-14-cut.
:::

::: exercise exr:f7-14-two-halves-one-whole {level=2 kind=derivation}
A peptide of mass $M$ has $n$ amino acids.

1. Show that $b_k + y_{n-k} = M + 2p$, where $p$ is the mass of a proton.
2. A spectrum of a peptide with $M = 1044.535$ has peaks at 373.172, 501.231, 545.320 and 673.378. Which of them belong together?
:::

::: exercise exr:f7-14-two-near-neighbours {level=2 kind=computation}
Two of the three pieces of Hsp104 have almost the same mass: EASLQEELEPLR with 1412.7147 and ILDSALVTAAQLAK with 1412.8239.

1. Where does each stand with two protons?
2. How many parts per million lie between the two masses? Can a machine with an error of 5 ppm tell them apart?
3. A machine of the year 1994 had a window of one unit to each side. What had to tell them apart then?
4. The two pieces leave the column in different minutes. Why does that help?
:::

::: exercise exr:f7-14-chance-hits {level=2 kind=estimation}
The spectrum of @fig:f7-14-spectrum has 271 peaks between about 100 and 1,700. A calculated part counts as a hit within 0.02 to each side.

1. Suppose that the peaks are spread evenly. What share of the axis is covered by the windows around them?
2. How many hits of 30 do you expect for a wrong peptide?
3. The 83 wrong ones in @ex:f7-14-eighty-four had 1.1 hits on average. Why is that more?
:::

::: exercise exr:f7-14-another-list {level=2 kind=data}
A run gives this list, an example with made-up numbers.

| Line at | Real half | Reversed half |
| --- | --- | --- |
| 10 | 9,000 | 2,100 |
| 20 | 6,400 | 320 |
| 25 | 5,900 | 90 |
| 30 | 5,500 | 44 |
| 40 | 4,100 | 5 |

1. Calculate the estimated share of wrong names for each line.
2. Which line do you take for "at most 1 percent"?
3. About how many true names are lost between the lines at 25 and at 30?
4. A colleague searched only the real half and reports 9,000 names. What do you ask?
:::

::: exercise exr:f7-14-from-names-to-proteins {level=2 kind=estimation}
A list has 3,600 names of peptides at 1 percent. The true names fall on 500 proteins. Each wrong name falls on a protein at random among the 6,067 of yeast.

1. How many names are wrong?
2. About how many proteins stand in the list only because of a wrong name?
3. What share of the proteins is that?
4. What happens to this share when a protein needs two different peptides?
:::

::: exercise exr:f7-14-near-twins {level=2 kind=context}
The two histones H2A of yeast differ in this place: SAKATKASQEL in one and SAKTAKASQEL in the other.

1. Cut both. Which pieces differ?
2. Why can the first weighing not tell the two pieces apart?
3. Calculate y$_2$ of each. Can the second weighing tell them apart?
:::

::: exercise exr:f7-14-a-figure-to-judge {level=2 kind=context}
A paper shows a chart with two bars: 37 °C is three times as high as 25 °C. The legend says: "Protein Q, measured by mass spectrometry, one peptide, three injections of the same digest, FDR 1 percent."

1. What was measured?
2. What do the three injections tell, and what do they not tell?
3. Name the control that is there and two that are missing.
4. What does the 1 percent say about the name of this one peptide?
:::

::: exercise exr:f7-14-an-uneven-coin {level=3 kind=derivation}
A group saves time with a reversed half that has only a third as many sequences as the real half.

1. Let each wrong match fall on the reversed half with the chance $q$ and on the real half with the chance $1 - q$. Go through the proof of @prop:f7-14-decoys-count-the-wrong again. What is the expected number of wrong names in the real half when $d$ matches fall on the reversed one?
2. What is $q$ here, and by what factor must $d$ be multiplied?
3. What is the price of the smaller half? Think of the scatter of a small count.
:::

::: exercise exr:f7-14-the-next-old-bone {level=3 kind=context}
You are asked to judge a plan: a group is going to look for collagen in a bone that is 50 million years old. Write one page. Name the claim, two rivals for it, and for each rival the sample or the comparison that would show it. Say which results would make you believe the claim, and which would not. Say also what the group should publish with the paper.
:::

::: exercise exr:f7-14-score-it-yourself {level=3 kind=data}
Use `spectra.csv` and `candidates.csv` of the data set `tryptic-peptides`. Write a program that calculates the b and y parts of a peptide and counts the hits within 0.02 in scan 10226.

1. Check your program with the 25 hits of NTDGSTDYGILQINSR.
2. Make the reversed peptide of each of the 84 suspects, with the last letter in place. How are their hits distributed?
3. Compare the distribution with that of the real yeast pieces. Does the assumption of the coin look fair here?
:::
