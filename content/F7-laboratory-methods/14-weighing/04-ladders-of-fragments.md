---
title: Ladders of fragments
---

A string of beads lies in a closed box, and you may weigh the box and nothing more. You learn little. Now somebody breaks the string at one place, and you weigh both parts. Another string of the same kind breaks at the next place, and you weigh again. After many strings you can say which bead sits where.

The machine does the same. It weighs *twice*, and between the two weighings it breaks the peptide, as in @fig:f7-14-two-weighings.

## Two weighings and a crash

::: mechanism mech:f7-14-two-weighings (Weigh, pick, break, weigh)
1. *Weigh all.* Many peptides fly in, and the machine takes a chart of them.
2. *Pick one.* It chooses one peak. Electric fields let ions of this ratio pass, and the others hit a wall.
3. *Break it.* The picked peptides fly into a little gas. They hit its molecules, get shaken, and most of them break once, at one of the bonds between two amino acids.
4. *Weigh the parts.* The machine takes a second chart, and this one holds only parts of the picked peptide.

::: figure fig:f7-14-two-weighings {fig=f7-14-two-weighings width=1 alt="Four panels. 1: short chains of beads fly in. 2: one kind passes a gap in a wall. 3: dots of gas break it into parts. 4: a chart of the parts. Below, GTDVQAWIR as nine beads, broken between V and Q, with the names b4 for the front and y5 for the end."}
Above, the two weighings. Below, one broken peptide and the names of its two parts. The chart in panel 4 is the measured one of this peptide.
:::
:::

::: definition def:f7-14-tandem (Tandem mass spectrum) {lean="none: a term of laboratory work"}
A **tandem mass spectrum** is the chart of the fragments of ions that were picked by their mass-to-charge ratio and then broken. It belongs to one picked ratio, and as a rule to one peptide.
:::

The *front* of a peptide is the end with the free amino group, and we write it on the left. A part that holds the front is called b, and a part that holds the end is called y. A number counts the amino acids in it. So b$_4$ is the first four, and y$_5$ is the last five. The names go back to a proposal of 1984 [@roepstorff1984].

Only a part with a charge is seen. When the peptide had two protons, often one goes with each part, and both can be seen.

Their masses follow from the table in @sec:peptides-from-one-cut. A y part is a small peptide with both ends whole, so add the residues, one water and one proton. A b part has lost the water at its broken end, so add the residues and one proton.

::: example ex:f7-14-b-and-y (Two parts of GTDVQAWIR)
*The part y$_5$ is QAWIR.* Residues: $128.06 + 71.04 + 186.08 + 113.08 + 156.10 = 654.36$. With water and a proton: $654.36 + 18.01 + 1.01 = 673.38$. The open file has its tallest peak at 673.378.

*The part b$_4$ is GTDV.* Residues: $57.02 + 101.05 + 115.03 + 99.07 = 372.17$. With a proton: $372.17 + 1.01 = 373.18$. The file has a peak at 373.172. The last digit differs because we rounded the residues.

*What to keep.* The y part has the water, and the b part has not.
:::

::: check chk:f7-14-y-one
Calculate y$_1$ of a peptide that ends with R, and of one that ends with K. Why are these two peaks useful in each spectrum of a peptide from trypsin?
:::

## Read four letters

@fig:f7-14-spectrum is a real tandem mass spectrum from the open file, of the ions picked at 877.42 in minute 23.4 [@pridepxd037983]. It has 271 peaks, and fourteen of them make a ladder.

::: figure fig:f7-14-spectrum {fig=f7-14-spectrum width=1 alt="Height from 0 to 100 against m/z from 100 to 1600. Fourteen blue peaks are named y1 to y14, from 175 to 1539, and y8 at 900.5 is the tallest. Small red peaks are b fragments. Grey peaks have no name. Above, a step joins each y peak to the next, with the letters S, N, I, Q, L, I, G, four question marks, G and D."}
A measured spectrum of one peptide of hen lysozyme, scan 10226 of the open file. The height is given in percent of the tallest peak. Blue: parts with the end of the peptide. Red: parts with its front. The four steps with a question mark are for you.
:::

From y$_1$ to y$_2$ one amino acid is added. So the *step* between them is the mass of one residue, and the table gives its letter. Water and proton are in both parts and drop out.

Take the first step: $262.15 - 175.12 = 87.03$, which is S. The next one is $376.19 - 262.15 = 114.04$, which is N. And y$_1$ at 175.12 is an R, as you calculated in the check. So the peptide ends with N, S, R. We read *from the end to the front*.

Now it is your turn. Here are the five peaks around the question marks.

| Peak | y$_8$ | y$_9$ | y$_{10}$ | y$_{11}$ | y$_{12}$ |
| --- | --- | --- | --- | --- | --- |
| $m/z$ | 900.53 | 1063.59 | 1178.62 | 1279.67 | 1366.70 |

::: check chk:f7-14-four-letters
Calculate the four steps and find each letter in the table of @sec:peptides-from-one-cut. Then write the four letters in the order in which they stand in the peptide, front first.
:::

You have read a piece of a protein. The whole ladder has 13 steps. The machine for the [[edman-degradation>]] of 1967 read about as many letters in a day (Volume M1).

## Where the ladder has holes

Look again at the figure. The peak y$_{15}$ is missing. So the first two letters, N and T, come only as a pair: the red b$_2$ at 216.10 is their sum with a proton. Which of them stands first, this spectrum does not say.

The steps of 113.08 are printed as I, L and I. The machine cannot know that. Leucine and isoleucine weigh the same, and the letters in the figure come from the sequence of lysozyme. An honest reading has "I or L" there.

The height of a peak tells how easily the chain breaks at this place and which part keeps the proton. It tells nothing about a letter.

::: pitfall pit:f7-14-letters-from-noise (A ladder in the grass)
A spectrum with 271 peaks holds many pairs that lie 87.03 apart by chance. If you may pick any small peak, you can read almost any short word. A good ladder has tall peaks and no gaps, and the b parts tell the same from the other side.
:::

## Your turn with the open file

::: lab lab:f7-14-peptides-of-one-protein (Which piece of lysozyme is it?) {kind=data data=tryptic-peptides minutes=45 alt="A sheet with the sequence of lysozyme cut into pieces, a list of seven measured peaks beside a list of eight calculated ones, and pencil lines between those that agree."}
You need paper, a calculator and the cut sequence of @fig:f7-14-cut. The peaks are real, from the file of @fig:f7-14-spectrum.

*Question.* An ion with two protons was picked at $m/z$ 523.2750. Which piece of lysozyme is it?

*Your prediction.* How many of the 18 pieces will fit the mass within 0.05? Write down a number.

| Tall peaks of the second weighing | 175.12 | 288.20 | 474.28 | 545.32 | 673.38 | 772.45 | 887.47 |
| --- | --- | --- | --- | --- | --- | --- | --- |

1. Calculate the mass $M$ from $m/z$ and the charge.
2. A piece has about one letter for each 110 units. Calculate the mass of the two or three pieces of the right length.
3. Take the piece that fits and calculate its parts y$_1$ to y$_8$ from the table of masses. How many are in the list?
4. Read the letters from the steps. Which letter stays open between two?
5. *A control.* Turn the piece round, but leave its last letter in place: IWAQVDTGR. It has the same mass. Calculate its parts y$_1$ to y$_8$. How many are in the list now?

The full lists are in `spectra.csv` and `peptides.csv` of the data set.
:::

::: check chk:f7-14-lab-numbers
How many of the eight y parts did the piece have in the list, and how many had the piece that you turned round? Which peak belongs to both, and why?
:::

Step 5 is the seed of the test in @sec:the-book-read-backwards.
