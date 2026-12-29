---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Where a problem gives made-up numbers, it says so. Use $D = \qty{6.7e-10}{m^2/s}$ for glucose, and \qty{2.0e-9}{m^2/s} for oxygen.

::: exercise exr:b1-04-pond-sugar {level=1 kind=computation}
A made-up pond holds \qty{1.0e-3}{mol/m^3} of glucose, 500 times as much as the open sea. A round cell has the radius \qty{1.0}{\micro m}.

1. How many molecules can reach it in each second?
2. It holds carbon like 125 cells of *Pelagibacter*, so it needs $125 \times 5.0 \times 10^7$ molecules. How long does it take to catch them?
3. Real cells of this size need at least twenty minutes, and mostly longer, to double. What do you conclude about the food in this pond?
:::

::: exercise exr:b1-04-share-of-receptors {level=1 kind=computation}
A round cell has the radius \qty{500}{nm}. Each receptor is a patch with a radius of \qty{1}{nm}.

1. What share of the largest catch does it get with 500, with 5,000 and with 50,000 receptors?
2. What share of the surface do 5,000 receptors cover?
3. The cell has room for 50,000 receptors in all. It needs ten kinds of food. Is it better to have 50,000 of one kind, or 5,000 of each?
:::

::: exercise exr:b1-04-coli-as-a-bus {level=1 kind=estimation}
Draw *E. coli*, \qty{3.9}{\micro m} long, as large as a bus of \qty{12}{m}. How long are then, at the same scale, a *Pelagibacter* cell of \qty{0.85}{\micro m}, a ribosome of \qty{20}{nm}, a fruit fly of \qty{2.5}{mm} and a *Thiomargarita magnifica* of \qty{9.7}{mm}? Name a thing or a distance of that size for each.
:::

::: exercise exr:b1-04-whose-record {level=1 kind=context}
Say for each sentence which record is meant, the smallest cell, the shortest genome of a guest, the shortest genome that grows in a laboratory, or the longest cell. Then name the holder from this chapter.

1. "It has 112,091 base pairs and lives in a leafhopper."
2. "It passed through a filter with holes of \qty{0.2}{\micro m}."
3. "People took out all pieces that it could do without."
4. "You can lift it with tweezers."
:::

::: exercise exr:b1-04-sentence-with-a-wish {level=1 kind=context}
Rewrite each sentence so that it says what happens, without a wish or a plan.

1. "The hungry *Caulobacter* makes a long stalk because it wants more phosphate."
2. "*Pelagibacter* threw out its useless genes to save food."
3. "The heterocyst sacrifices itself for the thread."
:::

::: exercise exr:b1-04-computer-walks {level=2 kind=data}
A computer lets 200 molecules wander in endless still water. They start at different distances from the centre of a cell with the radius \qty{2}{\micro m}. The numbers are made up, but they are of the kind that such a program gives.

| Start, distance from the centre | \qty{4}{\micro m} | \qty{8}{\micro m} | \qty{16}{\micro m} |
| --- | --- | --- | --- |
| Molecules that hit the cell at some time | 96 | 52 | 27 |

1. Calculate the share that hits, for each start.
2. Find a simple rule with the radius $R$ and the start $r$ that comes close to all three.
3. Predict the number of hits for a start at \qty{4}{\micro m} and a cell of \qty{1}{\micro m} radius.
:::

::: exercise exr:b1-04-width-from-a-layer {level=2 kind=derivation}
A long thread is a cylinder of the radius $R$. A living layer of thickness $d$ lies all round, and the vacuole fills the rest. The vacuole takes the share $v$ of the volume.

1. Show that $R = d/(1 - \sqrt{v})$.
2. For *Thiomargarita magnifica*, $d = \qty{3.34}{\micro m}$ and $v = 0.732$. Calculate the width of the thread.
3. A review gives \qty{50}{\micro m} for the width [@ionescu2023]. The layer was measured with an uncertainty of about \qty{1.5}{\micro m}. Do the two values fit together?
:::

::: exercise exr:b1-04-colony-of-one {level=2 kind=estimation}
Treat *Thiomargarita magnifica* as a cylinder, \qty{9.7}{mm} long and \qty{50}{\micro m} wide, with 27 percent living cytoplasm.

1. How large is the living volume in cubic micrometres?
2. How many *E. coli* cells of \qty{4.4}{\micro m^3} have the same living volume?
3. How much living volume does each of 500,000 copies of the genome serve? Compare with the 8 to 10 cubic micrometres of the review.
:::

::: exercise exr:b1-04-shrunk-cells {level=2 kind=data}
Fixed and dried cells of *Pelagibacter* gave a volume of \qty{0.01}{\micro m^3}, and frozen ones \qty{0.037}{\micro m^3}.

1. If shrinking is the whole reason, and a cell shrinks by the same factor in all directions, what is this factor for the length?
2. A frozen cell is \qty{900}{nm} long. How long would it be after fixing and drying?
3. You read in an old paper that a bacterium is \qty{0.6}{\micro m} long "in the electron microscope". What would you like to know before you use the number?
:::

::: exercise exr:b1-04-genes-on-a-line {level=2 kind=data}
The table has the genome length and the number of genes for proteins.

| Bacterium | Million base pairs | Genes |
| --- | --- | --- |
| *Nasuia* | 0.112 | 137 |
| JCVI-syn3.0, all genes | 0.531 | 473 |
| *Pelagibacter* | 1.309 | 1,354 |
| *E. coli* | 4.639 | 4,288 |

1. Calculate the genes for each million base pairs.
2. A new bacterium has 2.9 million base pairs. How many genes do you expect, and in what range?
3. *Thiomargarita magnifica* has about 12 million base pairs, and the news said that it has "three times more genes than most bacteria". What do you expect from the table? Take *E. coli* for "most bacteria".
:::

::: exercise exr:b1-04-glow-comes-back {level=2 kind=data}
A laser darkens one cell of a chain. The table shows the difference in glow between the dark cell and its neighbours, in percent of the difference at the start. The numbers are made up.

| Time in seconds | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| Chain A | 100 | 75 | 56 | 42 | 32 | 24 |
| Chain B | 100 | 100 | 99 | 100 | 99 | 100 |

1. By which factor does the difference of chain A fall in each second?
2. After which time is it about half?
3. One chain is a normal *Anabaena* and one lacks a gene for the doors. Which is which?
4. Why must the researchers check that the laser does not kill the cell?
:::

::: exercise exr:b1-04-mat-in-the-dark {level=2 kind=estimation}
In the evening the top \qty{2}{mm} of a mat hold \qty{0.50}{mol/m^3} of oxygen. In the dark nothing makes oxygen. The cells of the layer use \qty{5.0e-4}{mol/(m^3 s)}. This last number is made up.

1. How long does the store last, if no new oxygen comes from above?
2. How long does oxygen need on average to diffuse \qty{2}{mm}?
3. Compare the two times. What does the comparison say about the oxygen at the bottom of this layer at midnight?
:::

::: exercise exr:b1-04-headline {level=2 kind=context}
A newspaper prints this. "Giant bacterium breaks the laws of nature! The monster is 5,000 times larger than normal bacteria. With its organelles, it is the missing step between bacteria and us."

Find three statements that go further than the evidence of this chapter. Write a short text for the paper that is right and still makes people curious.
:::

::: exercise exr:b1-04-thickest-layer {level=3 kind=derivation}
A flat living layer has the thickness $L$. Oxygen of the concentration $c$ touches it on one side only, and the other side is closed. Each unit of volume uses the amount $m$ in each second.

1. Show that oxygen reaches the closed side as long as $L \le \sqrt{2Dc/m}$.
2. Calculate the largest $L$ for $c = \qty{0.23}{mol/m^3}$ and the oxygen use of the cancer cells of Volume C1, $m = \qty{0.037}{mol/(m^3 s)}$.
3. How many times thicker is this than the living layer of *Thiomargarita magnifica*? Does this show that lack of oxygen does not limit the giant's layer?
:::

::: exercise exr:b1-04-race-of-the-stalks {level=3 kind=context}
Design an experiment that tests whether long stalks help *Caulobacter vibrioides*, a harmless water bacterium, to leave more offspring when phosphate is short. A recognised laboratory would do it, and you write the plan on one page.

1. Name the question and the two kinds of cells that you compare. What must be the same in both?
2. What do you count, and when?
3. Name two controls. One of them should show that the difference has to do with phosphate.
4. Which result would speak against the idea that the stalk is an arm for food?
:::
