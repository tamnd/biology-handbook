---
title: How big is a protein?
---

Make everything a million times larger. The amylase from your mouth is now a pea, 5 millimetres across. A red blood cell is a disc wider than a room, about 7.5 metres. The hair on your plate is a tower lying on its side, 70 metres thick. And you would be 1,750 kilometres tall, about half as tall as the Moon is wide.

How small is a protein, and how do we know? You can get its width from its mass with three short steps, and the steps work for nearly every compact protein.

## From the chain to the width

*Step one: from the length of the chain to the mass.* The twenty residues have different masses, from 57 for glycine to 186 for tryptophan. In a long chain they average out. For the hair keratin, haemoglobin and amylase the mean lies between 107 and 114. Take 110 grams in a mole for each residue.

*Step two: from the mass to the volume.* Folded proteins are packed tightly, with little empty space inside. One gram of protein takes up about \qty{0.73}{cm^3} of the space in water, and this value changes little from protein to protein [@erickson2009].

*Step three: from the volume to the width.* Pretend that the protein is a ball. Then its width follows from the volume.

::: model mod:m1-01-smooth-ball (A protein as a smooth ball) {lean="none: a formula for the volume of a ball with a measured density, a model of a thing"}
Assume that a protein is a ball without water inside, and that each gram takes up \qty{0.73}{cm^3}. One mole has the mass $M$, so one molecule has the volume
$$ V = \frac{\qty{0.73}{cm^3/g} \times M}{N_\mathrm{A}}. $$
For a molar mass of \qty{10000}{g/mol} this is \qty{12.1}{nm^3}. A ball with this volume has the width
$$ d = \left( \frac{6V}{\pi} \right)^{1/3}. $$
This is the smallest width that a protein of this mass can have. A protein that is long, flat, or full of clefts reaches further in some direction.
:::

::: example ex:m1-01-width-of-amylase (How wide is amylase?)
The chain has 496 residues. The mass is about
$$ 496 \times 110 = 54560, $$
so take \qty{55000}{g/mol}. (The exact sum over the sequence is 55,909.) The volume is
$$ V = \qty{12.1}{nm^3} \times \frac{55000}{10000} = \qty{66.6}{nm^3}. $$
The width of the ball is
$$ d = \left( \frac{6 \times \qty{66.6}{nm^3}}{3.1416} \right)^{1/3} = \left( \qty{127.2}{nm^3} \right)^{1/3} = \qty{5.0}{nm}. $$

Compare this with the structure. In the coordinates of the crystal (1MFV) the molecule measures about 8 by 5 by 5 nanometres, side chains included. So the ball is a good first answer, and the true molecule reaches further in one direction.
:::

Look at the last step again. The width grows with the cube root of the volume. A chain that is eight times as long gives a ball with eight times the volume, and $8^{1/3} = 2$. The ball is only twice as wide. This answers your second prediction. So many proteins look alike in size: a chain of 100 residues gives a ball of about \qty{2.9}{nm}, and one of 800 gives a ball of about \qty{5.9}{nm}.

## A gallery at one scale

@fig:m1-01-size-gallery shows seven proteins and one ribosome at one scale. Insulin is one of the small ones. Collagen is a rod, and only a short piece of it fits into the figure. The ribosome is the machine that joins amino acids into chains. It is made of RNA and protein together, and it stands here for comparison.

::: figure fig:m1-01-size-gallery {fig=m1-01-size-gallery width=1 alt="Outlines at one scale above a bar of 10 nanometres. From left to right in the upper row: insulin, lysozyme, haemoglobin, amylase, an antibody in the form of a Y, and a short piece of a collagen rod. In the lower row a rubisco complex and a bacterial ribosome, which is by far the largest. Under each stands its name and its number of residues, and under the ribosome the words RNA and protein."}
Seven proteins and a ribosome at one scale. The outlines are drawn from coordinates in the Protein Data Bank. The number under each name counts all residues of all chains in the drawing.
:::

The gallery holds an exception to our rule. A rod or a net does not follow the ball. The collagen rod of a tendon is 1.5 nanometres thick and 300 nanometres long [@nelson2021]. So first ask whether a protein is compact, and then use the ball.

## How long are chains?

Is amylase a long chain or a short one? The database UniProt keeps a list with one protein for each human gene that makes one: 20,414 of them in the release that we used [@uniprot2025]. @fig:m1-01-length-histogram sorts them by length and does the same for the bacterium *Escherichia coli*.

::: figure fig:m1-01-length-histogram {fig=m1-01-length-histogram width=1 alt="Two bar charts, one above the other, with the same horizontal axis: the number of residues in the chain from 0 to 2000 in steps of 100. Upper chart, human, 20,414 proteins: the bars rise to a peak of 3354 at 300 to 399 residues and fall slowly, with a tail beyond 2000. A line marks the median at 415. Lower chart, E. coli, 4403 proteins: the peak of 975 is at 200 to 299, few chains pass 1000, and the median is 271."}
How long are the chains? Each bar counts the proteins in a step of 100 residues. (a) Human, 20,414 proteins. (b) The bacterium *E. coli*, 4,403 proteins. The upright line is the median. Not shown: 467 human chains and one of *E. coli* with 2,000 residues or more. Data from UniProt [@uniprot2025].
:::

The middle of such a list is the median: half of the chains are shorter, and half are longer. The human median is 415 residues, and that of *E. coli* is 271. So amylase, with 496, is a little longer than the middle, and each chain of haemoglobin is short.

The difference is not special to these two species. A comparison of 2,326 species found a middle length of 270 residues in bacteria and 353 in eukaryotes, the group with animals, plants and fungi [@nevers2023]. Why is still being studied.

The tail of the human list is long. At its end stands titin, a protein of muscle, with 34,350 residues. That is 83 times the median. A mean would be pulled up by such giants, to 559 here. This is why we take the median.

## How far would the chain reach?

A folded chain hides its length. In the coordinates of amylase, one alpha carbon lies \qty{0.38}{nm} from the next. The chain runs in a zigzag, so a stretched chain gains a little less with each residue, about \qty{0.36}{nm}. The 496 residues of amylase would reach
$$ 496 \times \qty{0.36}{nm} = \qty{179}{nm}. $$
This chain sits in a ball of 5 nanometres. You can feel the proportion with a piece of dough.

::: lab lab:m1-01-dough-chain (A chain and its ball) {kind=home kit=kitchen hazard=1 minutes=60 days=1 replicates=3 people=none organisms="none" control="the middle ball, whose width and length you calculate from the small one before you measure them"}
*Question.* How do the width of the ball and the length of the chain grow when a protein has more residues?

*Your prediction.* The large ball has ten times the dough of the small one. How many times as wide will it be? How many times as long will it be when you roll it out into a chain?

::: safety
Raw flour can carry germs, so nobody eats the dough, and pets do not get it. Wash your hands, the ruler and the table afterwards. Wheat flour is not for a person with an allergy to it. Take rice flour or modelling clay.
:::

*You need.* Kit 0, the kitchen: 120 grams of flour, 20 grams of salt, about 65 millilitres of water, a kitchen scale, a ruler and a sheet of baking paper.

*Steps.*

1. Knead flour, salt and water into a firm smooth dough. Add flour if it sticks.
2. Weigh three pieces: \qty{8}{g} for insulin (51 residues), \qty{23}{g} for a beta chain of haemoglobin (146), and \qty{78}{g} for amylase (496). The scale of this model is 0.16 grams for one residue.
3. Roll each piece into a ball. Lay the ball between two books and measure the gap. Turn it, measure three times in all, and take the mean.
4. From the width of the small ball, calculate the width of the two others with the cube root. Write it down before you measure them.
5. Roll each ball into a chain as thick as your little finger, about \qty{1}{cm}, and as even as you can. Measure its length.
6. Make all three into balls again and repeat steps 3 and 5 twice.

| Piece | Mass | Width of the ball | Length of the chain |
| --- | --- | --- | --- |
| insulin | \qty{8}{g} | | |
| beta chain | \qty{23}{g} | | |
| amylase | \qty{78}{g} | | |

*From counts to an answer.* Divide each number of the large piece by that of the small piece. The mass gives $78/8 = 9.75$. If the ball rule holds, the width gives about $9.75^{1/3} = 2.1$, and the length about 9.75.

*What could be wrong.* A soft ball sags and gets too wide. A chain that is thicker at one place is too short. The kitchen scale may be wrong by a gram, which matters for the small piece and hardly for the large one.

*The waste.* The dough goes into the food waste or the bin, and not down the sink, where it would stick.

We have not tried this at a table. With a dough of 1.2 grams in each cubic centimetre, the balls should be 2.3, 3.3 and 5.0 centimetres wide. The chains should be about 8, 24 and 83 centimetres long.
:::

::: check chk:m1-01-width-of-lysozyme
Lysozyme from hen's egg has 129 residues. Estimate its mass and the width of its ball.
:::

::: check chk:m1-01-median-or-mean
A list holds five chains of 100, 200, 300, 400 and 34,000 residues. Give the median and the mean. Which of the two tells you more about a usual chain?
:::
