---
title: Blue, white and green colonies
---

A glass dish with yellow jelly stood in the warm overnight. In the evening it was empty to the eye. In the morning it is dotted with round spots, each as large as a lentil or smaller, some white and some blue. Each spot is a *colony*: many millions of bacteria that descend from one cell which happened to land there. If that cell carried a joined ring, all of its offspring carry the same ring.

This is the step that sorts. In the tube of @sec:how-the-pieces-are-made-to-fit lay a mixture of right and wrong rings. A cell that takes up a ring usually takes one, and the jelly keeps its offspring in one place. So one colony stands for one molecule.

## How few cells take up a ring

Bacteria do not take rings up with ease. Their envelope has to be made leaky for a moment. The uptake of free DNA is called [[bacterial-transformation>|transformation]]. Few cells succeed, and people state the success as a number: colonies for each microgram of ring.

::: example ex:f7-10-colonies-per-microgram (One ring in half a million)
*Question.* In the experiment of 1973 one microgram of an uncut ring gave about 200,000 colonies that could grow with the antibiotic [@cohen1973; @cohenboyer1980]. What share of the rings started a colony?

*Step 1. The mass of a ring.* The ring had a mass of about $5.8 \times 10^{6}$ grams for each mole.

*Step 2. Rings in a microgram.* $\qty{1e-6}{g}/(\qty{5.8e6}{g/mol}) \times \const{N_A} = 1.04 \times 10^{11}$, about a hundred billion.

*Step 3. The share.* $(1.04 \times 10^{11})/200\,000 = 520\,000$.

*Answer.* About one ring in 520,000 started a colony.
:::

Bacteria that are sold for this work today do much better. A usual rating is a billion colonies for each microgram of a small ring of 2,686 letter pairs. A microgram of it holds $3.4 \times 10^{11}$ rings, so about one ring in 345 starts a colony. Huang and co-workers got more than ten times fewer colonies than the rating of their cells says [@huang2017clone]. So each laboratory measures its own number with a known ring, on the same day.

Why does the number matter to you as a reader? It tells what "no colonies" means. If a known ring gave thousands on that day, the cells were good and the joining failed. If the known ring gave nothing as well, you have learned nothing about the joining. The known ring is the [[positive-control|positive control]].

## Four dishes that belong together

Courses in many schools and community laboratories do this with a harmless strain of *Escherichia coli* and a ring with the gene of green fluorescent protein. This is Lab 50 of our list. It belongs in a course with a teacher, a permitted room and the manual of the kit, and not in a kitchen. Here we need its idea: four dishes that make sense only together.

| Dish | Cells got the ring? | Antibiotic in the jelly? | What you expect | What it tells |
| --- | --- | --- | --- | --- |
| 1 | no | no | a closed layer of cells | the cells are alive |
| 2 | no | yes | nothing | the antibiotic works, and no cell had the mark before |
| 3 | yes | no | a closed layer of cells | the treatment did not kill them all |
| 4 | yes | yes | single colonies | these cells took the ring up |

Take dish 2 away, and dish 4 loses its meaning. The colonies could be cells that grow because the antibiotic is old and weak. Take dish 1 away, and an empty dish 4 could mean dead cells. And where is the light? The ring in such kits usually has a switch that needs a certain sugar. With the sugar in the jelly the colonies shine green under blue light, and without it they stay pale. So the same ring gives a green dish and a pale one. The difference shows that a gene which is present need not be at work.

Changed bacteria are ruled by law, even harmless ones. In the United Kingdom each such use must first be assessed for risk to people, with advice from someone competent. The authority must be told of the rooms before their first use. The work is sorted into four classes, and the lowest is for no risk or a negligible one. It goes on in rooms with one of four levels of containment [@hsegmolaw]. Other countries have their own rules, and Chapter 4, Safe and correct, compares two of them.

## What blue and white mean

The mark removes the cells with no ring. It does not tell an empty ring from one with an insert, for both carry the mark. A second gene in the ring helps here.

It makes a part of an enzyme called *beta-galactosidase*. The bacteria used for this work make the rest of the enzyme and lack that part. With the part from the ring the enzyme is whole. It then cuts a colourless substance in the jelly, and a blue dye forms. Now the place for the insert lies inside this small gene. An empty ring gives the part, and the colony turns blue. A piece that is joined in breaks the gene, and the colony stays white [@achatz2024]. @fig:f7-10-colonies shows both.

::: figure fig:f7-10-colonies {fig=f7-10-colonies width=1 alt="Left, a round dish with sixteen white and nine blue colonies. Right, four cards. Blue colony: the colour gene in the ring is whole. White colony, right: a blue gene cuts the colour gene in two. White colony, turned: the blue gene is in, but it points the other way. White colony, wrong piece: a short orange scrap cuts the colour gene."}
What the colour tells. Blue means that the colour gene is whole. White means that it is broken, and nothing more: three rings that differ look the same on the dish. A drawing with made-up numbers of colonies.
:::

But white does not mean right. White reports that the colour gene is broken. The piece you wanted breaks it. So does the same piece the wrong way round, and so does a scrap. Even a few lost letters at the opened place can break it. Blue can mislead as well: a short insert may leave the part working. The first look at the colour is often not enough to sort out the false ones [@zhang2016white].

The control for the colour is the opened ring that is closed again with no gene added. It shows how many white colonies arise by accident. If the dish with the gene has 300 white ones and the control has 200, most of the 300 are probably useless.

So you pick several white colonies and check each. How many? If half of them are right, five picks miss them all with a chance of $0.5^5 = 0.031$. The exercises let you find the number for other shares.

## What green means

Some rings carry the gene of green fluorescent protein as the insert, or behind it. Then a joined ring can show itself: the colony is green. Green tells more than white. The gene is there, it lies the right way round behind its switch, the switch is on, and the protein folded well enough to glow.

What does green leave open? It says nothing about letters that change the protein and leave the glow. And a pale colony can be right too: the switch may be off. In the study of overlaps about 95 percent of the colonies were green, and the authors still cut, copied and read the rings of some of them [@huang2017clone]. We will do the same in @sec:is-it-the-right-clone.

::: pitfall pit:f7-10-colony-of-two (A colony is not always one clone)
Two cells that land side by side grow into one spot. Then one "clone" holds two different rings, and later results contradict each other. So people spread a colony out once more and take a spot from the second dish.
:::

::: check chk:f7-10-four-dishes
In a course, dish 2 (no ring, antibiotic) has 40 colonies, and dish 4 (ring, antibiotic) has 45. What do you conclude, and what do you check first?
:::

::: check chk:f7-10-what-colour-says
Say for each colony what you know for certain and one thing that you do not know: a blue one, a white one, a green one.
:::
