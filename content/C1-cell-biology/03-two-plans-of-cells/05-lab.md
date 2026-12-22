---
title: See it and sort it
---

There are two pieces of work here. In the first you look for a nucleus in cells that you can get at home, and you meet the size gap between the two plans with your own eyes. In the second you build the genome ruler of @sec:sizes-and-genomes from the data set, and you test one claim of the chapter. Nobody has done the first with our kit yet, so the figure shown is our own drawing of how the cells look under a light microscope, and its caption says so.

## Find the nucleus

A eukaryote has a nucleus, and a stain can make it show. A prokaryote has none, and in any case a bacterium is too small to see with a home lens. So one slide can show you a plan, and a second can show you the size gap.

::: lab lab:find-the-nucleus (A nucleus in your cheek and in yeast) {kind=home kit=extras number=1 hazard=1 minutes=60 days=1 replicates=3 people=self organisms="homo-sapiens, saccharomyces-cerevisiae" control="a slide with no stain, to see that the nucleus shows only with the stain"}
*Question.* Can you find the nucleus in a cheek cell and in a yeast cell? How wide is each, and how do they compare with the size of a bacterium?

*Your prediction.* Write down whether you expect to see a nucleus in each, and a width in micrometres for each cell.

::: safety
An adult helps with the hot water for the yeast. Use cells from your own cheek only, never those of another person. Use a new, clean cotton bud, and rub gently: it must not hurt. Do not use blood, spit or urine. Do not look for signs of illness in what you see: this lab cannot find any. The stain can mark skin and clothes. Put the bud and the cheek slide into a bag, close it, and put it in the bin. Wash your hands before and after.
:::

*You need.* Kit 1: a phone with a clip lens or a folding microscope, slides, thin covers or clear tape, a dropper, and the printed scale with a line at each millimetre. From the kitchen: a packet of dried baker's yeast, warm water with a little sugar, a clean cotton bud, and a weak stain. A drop of weak iodine, or blue food colour, will do.

*Steps.*

1. Lay the printed scale under the lens and take a photograph. Do not change the zoom after this.
2. Stir a little dried yeast into warm, sugary water and wait ten minutes, until it froths. Put a drop on a slide, add the smallest drop of stain, wait two minutes, and cover. Look for round and oval cells, some with a smaller bud growing from them. The stain gathers in the nucleus as a darker spot. Measure the width of ten cells.
3. Rub the inside of your cheek gently with the bud. Roll it in a drop of water on a slide, add the smallest drop of stain, wait two minutes, and cover. The cells are large, flat and pale, with one darker nucleus each. Measure the longest width of ten cells.
4. For the control, make a second cheek slide with no stain. Can you still find the nucleus?
5. Now try to find a bacterium. You will not, at this zoom. Note how wide the smallest thing is that you *can* see, and compare it with the \qty{2}{\micro m} of a bacterium.

*From picture to micrometres.* Use the photograph of the scale, as in Chapter 2: count the pixels of one millimetre, and that gives the width of one pixel.

*Analysis.* Take the mean width of the yeast cells and of the cheek cells. Both are eukaryotes, so both should show a nucleus. The bacterium should be out of reach: a home lens shows down to a few micrometres, and a bacterium is at or below that.

*What could be wrong.* Too much stain hides everything in one dark blur. A fold in a cheek cell can look like a nucleus: the real one is round and single. Yeast cells clump, so measure single ones.

*Cleaning.* The cheek slide goes into the bin in its closed bag. Wash the yeast slide with soap. Pour the leftover yeast down the sink with plenty of water.

*Next.* Keep the yeast slide warm and watch one budding cell for an hour. You are watching a eukaryote divide.
:::

::: figure fig:yeast-photo {fig=c1-03-yeast-photo width=0.7 alt="A drawing of baker's yeast as it looks under a light microscope: round and oval cells, several with a smaller bud attached, and a darker spot in many of them where a stain has gathered."}
Baker's yeast, *Saccharomyces cerevisiae*, drawn as it looks under a light microscope after staining. Find a cell with a bud: it is dividing. The darker spot is where the stain gathers. This is our own drawing, not a photograph from our kit.
:::

A normal cheek cell is about 60 to \qty{80}{\micro m} wide: in 25 healthy people who do not smoke the mean was \qty{71}{\micro m} [@choudhary2024]. A yeast cell is about \qty{5}{\micro m} wide. So your cheek cell is about as wide as fourteen yeast cells, and a yeast cell is about as wide as two or three bacteria. Lay those out in your mind: the step from a bacterium to a cheek cell is the step across this chapter.

## Build the ruler and test a claim

The data set `cell-plans` holds the eight living things of @sec:sizes-and-genomes, with the domain, the plan, the nucleus, the genome size and, where it is known, the number of protein genes, each with its paper.

::: lab lab:cell-plans (Sort the cells and weigh the claim) {kind=data data=cell-plans minutes=45}
*Question.* Does genome size line up with the two plans? And is it true that a longer genome does not mean a more complex living thing?

*Your prediction.* Before you open the table, say which you think has the longer genome: a bacterium or a human. Then say which has more genes.

*Work.*

1. Draw a ruler with powers of ten from one hundred thousand to one trillion base pairs. Put each of the eight on it by its `genome_bp`. Mark the prokaryotes with one sign and the eukaryotes with another.
2. Find the smallest genome and the largest, and divide the one into the other. Over how many powers of ten does life spread here?
3. For the rows that give a gene count, divide the genome size by the gene count. How many base pairs are there for each gene in *E. coli*, and how many in a human? Why are the two so different?
4. Now test the claim of @prin:genome-not-complexity. Sort the eight by genome size. Does the order match any fair measure of how complex the living thing is? Name the row that breaks the match by the widest margin.

*What could be wrong.* The eight are not a fair sample of life: they were chosen because their genomes were read early or are famous. A gene count depends on how the counting was done, so two annotations of one genome differ. The fork fern's size was found from the amount of DNA in a nucleus, not by reading every letter.

*Next.* Add the giant bacterium *Thiomargarita magnifica* of Chapter 2, with a genome of about 12 million base pairs. Where does it fall on the ruler, and does it change the gap between the plans?
:::

::: check chk:ruler-gap
On the ruler of `cell-plans`, do the three prokaryotes fall close together or far apart? Name the eukaryote that falls closest to them.
:::

::: check chk:bp-per-gene
In *E. coli* there are about a thousand base pairs for each protein gene. In a human there are about 150,000. Which of the two spends most of its DNA on something other than protein genes?
:::
