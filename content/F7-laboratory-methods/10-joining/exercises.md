---
title: Exercises
---

One star means a short problem, and three stars mean a small project.

::: exercise exr:f7-10-a-thousandth-of-a-microgram {level=1 kind=computation}
You have \qty{1}{ng} of a ring of 4,000 letter pairs. A letter pair weighs \qty{650}{g/mol}.

1. How many rings are there?
2. One ring in 10,000 starts a colony. How many colonies do you expect in all?
3. Why would you spread only a small part of the cells on a dish?
:::

::: exercise exr:f7-10-two-lengths {level=1 kind=computation}
A ring of 5,000 letter pairs takes in a gene of 900. An enzyme cuts the ring once, 400 letters before the insert, and the gene once, 250 letters after its start. Which pieces do you get if the gene lies the right way round, and which if it is turned?
:::

::: exercise exr:f7-10-table-of-1973 {level=2 kind=data}
In 1973 two rings were used, one with a mark against tetracycline and one with a mark against kanamycin. The table gives colonies for each microgram of DNA [@cohen1973; @cohenboyer1980].

| DNA | tetracycline | kanamycin | both |
| --- | --- | --- | --- |
| uncut rings | 200,000 | 100,000 | 200 |
| cut | 10,000 | 1,100 | 70 |
| cut and joined with ligase | 12,000 | 1,300 | 570 |

1. For each row, divide the number for "both" by the number for tetracycline.
2. In the first row nothing was joined. How can a colony stand on the dish with both?
3. Which row is the control for the ligase? What does the ligase change?
:::

::: exercise exr:f7-10-how-many-to-pick {level=2 kind=derivation}
A share $p$ of the white colonies on a dish is right.

1. Show that you need $n = \ln 0.05/\ln(1 - p)$ colonies, rounded up, for a chance of 95 percent to have at least one right one.
2. Calculate $n$ for $p = 0.9$, 0.5 and 0.2.
3. Which assumption about the colonies did you make?
:::

::: exercise exr:f7-10-a-word-in-the-gene {level=2 kind=estimation}
The gene *HSP104* has 2,727 letter pairs. The words of the usual cutting enzymes read the same on both strands, so each place counts once.

1. How often do you expect a certain word of six letters in the gene?
2. What is the chance that it does not stand there at all? Use $e^{-m}$ for a mean of $m$.
3. Do the same for a word of eight letters. Why do people like enzymes with long words?
:::

::: exercise exr:f7-10-mistakes-in-a-long-gene {level=2 kind=computation}
The gene *HSP104*, with 2,727 letter pairs, was copied through 20 doublings.

1. Which share of the clones has no mistake with Taq ($8.0 \times 10^{-6}$ for each letter and doubling), and which with Pfu ($1.3 \times 10^{-6}$)?
2. You read three clones made with Taq. How likely is it that all three have a mistake?
3. Not every wrong letter changes the protein. In which direction does this move your answer, if you only care about the protein?
:::

::: exercise exr:f7-10-a-glowing-leaf {level=2 kind=context}
A figure shows a leaf of a changed plant under blue light. The veins glow green, and the rest is dark. The legend says: "The gene is expressed in the veins (reporter with green fluorescent protein). Control: a leaf photographed in white light."

1. What was measured?
2. What does the control that is shown tell you?
3. Which two controls are missing, and which rival explanation does each of them test?
:::

::: exercise exr:f7-10-blot-of-a-fusion {level=2 kind=data}
Cells make a fusion of a 45 kDa protein with the green barrel of 27 kDa. A blot is made with an antibody against the barrel. An example with made-up numbers:

| Lane | Band at 72 kDa | Band at 27 kDa |
| --- | --- | --- |
| cells with no fusion | 0 | 0 |
| fusion, young culture | 95 | 5 |
| fusion, old culture | 40 | 60 |

1. Which share of the light may come from loose barrels in each culture, if both forms glow alike?
2. In the old culture the light is spread through the cell. What can you say about the place of the protein?
3. What is the first lane for?
:::

::: exercise exr:f7-10-a-shelf-of-pieces {level=3 kind=derivation}
Before anybody could copy a gene with primers, people cut the whole DNA of yeast into pieces, joined them into carriers, and searched the colonies. Take pieces of 10,000 letter pairs and a genome of 12,068,000.

1. What is the chance $f$ that one colony holds a certain place of the genome?
2. Show that $N = \ln(1 - P)/\ln(1 - f)$ colonies hold the place at least once with the chance $P$.
3. Calculate $N$ for $P = 0.99$. How many genomes is that, laid end to end?
:::

::: exercise exr:f7-10-design-the-check {level=3 kind=context}
A gene of 1,500 letter pairs is joined into a ring of 4,000 with one enzyme, so both directions occur. The only other enzyme you have cuts the ring nowhere and the gene once, 100 letters from its middle. Design a check of the direction on paper. Say which molecules you expect for each direction, for the empty ring and for a tube where the reaction failed, and which controls you need.
:::

::: exercise exr:f7-10-spot-or-artefact {level=3 kind=context}
A protein of yeast with a green label at its back end forms one spot in each cell. One person says that the protein gathers there. Another says that the labels stick to each other.

1. Plan three experiments. For each, write down what each of the two people expects.
2. Which of the three separates them best?
3. Which result would show that both are partly right?
:::

::: exercise exr:f7-10-read-a-green-figure {level=3 kind=data}
Find an open paper with a picture of a glowing protein in yeast, in the worm or in a plant. Write one page: Is it a reporter or a fusion? How was the ring checked? Is the same cell or animal without the green gene shown, with the same exposure? Does the fusion do the work of the protein? Is there a second way of seeing the place? What would you ask the authors, politely?
:::
