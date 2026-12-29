---
title: A search in a book of proteins
---

Somebody hums four notes, and a friend says the name of the song. The friend did not work out the tune. They know a thousand songs, and one of them fits.

Reading a peptide letter by letter works when the ladder has no holes, and most ladders have some. But we know the songs. The genes of yeast, of a hen and of a human have been read, and from a gene follows the sequence of its protein. So the question becomes smaller: which peptide *of the book* fits best?

## From a spectrum to a list of suspects

In 1994 Jimmy Eng, Ashley McCormack and John Yates wrote a program that asks this question in two rounds [@eng1994].

The first round uses the mass. The program cuts each protein of the book on paper and keeps the pieces that weigh the same as the picked ion, within a narrow window. In 1994 the window was one unit to each side.

The second round uses the fragments. For each suspect the program calculates where the b and y parts must lie, as you did by hand. Then it lays this pattern over the measured spectrum and gives a score for the agreement. The suspects are ranked, and the best one gets the spectrum.

Let us do it with the spectrum of the last section, and with a hard test. We hide the peptide of the hen among all the pieces that the proteins of yeast can give.

::: example ex:f7-14-eighty-four (One spectrum and 84 suspects)
*Round one.* The peptide weighs 1752.828. Yeast has 83 pieces between 1751.828 and 1753.828. With the right one from the hen there are 84 suspects.

*Round two.* A peptide of 16 letters breaks at 15 places and gives 15 b parts and 15 y parts. We count a hit when the spectrum has a peak within 0.02 of a calculated part.

| Hits | 0 | 1 | 2 | 3 | 4 to 24 | 25 |
| --- | --- | --- | --- | --- | --- | --- |
| Suspects | 20 | 35 | 25 | 3 | 0 | 1 |

*The result.* The suspect with 25 hits of 30 is NTDGSTDYGILQINSR. The best of the wrong ones have three. The twin with the same atoms, NEANTNYNLLSATNSK, has two.

*What to keep.* A wrong suspect gets some hits by chance. What counts is the gap between the first and the rest.
:::

@fig:f7-14-search shows three of the 84. Lay a ruler down from the tall peaks, and you see what the program sees.

::: figure fig:f7-14-search {fig=f7-14-search width=1 alt="Above, the measured spectrum. Below it three rows of lines at the calculated places of the fragments. A line is dark and tall when the spectrum has a peak there, and short and pale when it has none. NTDGSTDYGILQINSR has 25 dark lines of 30, NEANTNYNLLSATNSK 2 of 30, and ASYDMSDTLYSYLPK 3 of 28."}
Three suspects under one spectrum. A tall blue line is a calculated part with a measured peak at its place. The first suspect is from the hen, and the two others are from yeast.
:::

Our count of hits is the simplest score. The program of 1994 used a finer one, and the idea is the same.

::: evidence ev:f7-14-search-1994 (Can a program name a peptide from a book?)
*Question.* Does the best suspect in a book of sequences give the right name to a spectrum?

*Method.* The three chemists cut *all* proteins of the bacterium *Escherichia coli* and of baker's yeast, and let the program search the sequences that were known at the time [@eng1994].

*Control.* The second suspect of each search. When the two best ones score almost alike, the spectrum gets no name.

*Result.* Spectra found sequences in proteins of the two organisms. The rule for the gap was a difference of more than 0.1, when the best score is 1.

*Rules out.* That all proteins of a cell together are too many for this way of naming.

*Open.* How often the first suspect is wrong in a long list.
:::

::: check chk:f7-14-always-a-best
You search the spectrum of @fig:f7-14-spectrum in the yeast book, without the protein of the hen. What will the program report, and why can it not report "no such peptide" by itself?
:::

## From peptides back to a protein

The program names peptides. You wanted a protein. When NTDGSTDYGILQINSR and GTDVQAWIR are both in the list, lysozyme was in the tube.

Many papers count a protein as found with two peptides that occur in no other protein of the book. A peptide that two proteins share is evidence for "one of them, or both".

## What the search does not see

The list is long, and it is tempting to read it as a list of *everything*. Three kinds of proteins are missing from it.

*The rare ones.* The machine picks peaks, and it begins with the tall ones. In a yeast cell some proteins have fewer than 50 copies and others more than a million [@ghaemmaghami2003]. A piece of a rare one is a small peak, and its turn may never come. In one good run of 1.3 hours a group weighed 80,460 picked ions of yeast a second time and named 3,977 proteins [@hebert2014]. That is about two thirds of the 6,067 in the book.

*Those whose peptides do not fly.* Some pieces are too short to name anything, and some are so long or so oily that they stay on the column. A protein can be common and still have few pieces that suit the machine.

*Those that share all their peptides.* Yeast has two genes for the histone H2A, a protein around which DNA is wound. The two proteins differ only in the order of two letters: one has ATK where the other has TAK, and these weigh the same. By our count, with pieces of 7 to 30 letters, 216 yeast proteins have no piece of their own.

So "not in the list" does not mean "not in the cell".

::: check chk:f7-14-not-in-the-list
A protein X is found in yeast at 37 °C and is missing in the list at 25 °C. The authors write that X is made only in the warmth. What else can it be, and what do you ask to see?
:::

## How much of it? Protein X once more

We follow protein X, Hsp104, through this volume. Yeast cells go from 25 °C to 37 °C, and there is more of it. The biology is real: without this protein, yeast warmed gently does not gain its tolerance to heat [@sanchez1990]. The numbers here are made up.

A peak has a height, and more molecules give a higher peak. But a height says something only when it is compared with the *same* peptide in another sample. Two different peptides fly differently, even when a cell has the same number of both. @fig:f7-14-hsp104 has three pieces that occur in Hsp104 and in no other yeast protein.

::: figure fig:f7-14-hsp104 {fig=f7-14-hsp104 width=1 alt="Height of the peak divided by Pgk1, on an axis from 5 to 200 where equal steps mean equal factors. Each of three peptides of Hsp104 has three open circles for 25 degrees and three filled ones for 37 degrees. The three arrows between the means have nearly the same length."}
Three peptides of Hsp104 in three cultures at each temperature, with made-up numbers. The bar is the mean. The heights are divided by those of Pgk1, a protein that stays the same.
:::

::: example ex:f7-14-three-witnesses (Three peptides, one answer, with made-up numbers)
The table has the heights of @fig:f7-14-hsp104.

| Peptide | 25 °C, three cultures | 37 °C, three cultures | Means | Ratio |
| --- | --- | --- | --- | --- |
| ILDSALVTAAQLAK | 60, 48, 72 | 165, 206, 175 | 60.0 and 182.0 | 3.03 |
| VIGATTNNEYR | 24, 19, 29 | 66, 84, 72 | 24.0 and 74.0 | 3.08 |
| EASLQEELEPLR | 9, 7, 11 | 23, 29, 24 | 9.0 and 25.3 | 2.81 |

*Down a column.* The first peptide is about seven times as high as the third. Yet each molecule of Hsp104 gives one of each, if every cut is made. So these numbers show how well the pieces fly, and not how many there are.

*Along a row.* Here the peptide is the same, and the difference is the cell. The three ratios are 3.03, 3.08 and 2.81, and their mean is about 3.0.

*What to keep.* Compare a peptide with itself. Three peptides with one answer are worth more than one.
:::

The blot in Chapter 13 gives a rise to 3.0 times as well, with another method and other errors. If one of the three peptides had stayed flat, you would ask two questions. Does another protein share this piece? Did the cell add a group to it, so that it now stands at another mass?

Three peptides of one culture are not three cultures. The spread that counts is the one between the cultures (Volume F4).
