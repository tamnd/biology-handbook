---
title: Thousands of steps, a few crossroads
---

A stranger must learn the map of a city. Learning every street in the order of the alphabet would take years. A better way is to look first for the squares where many streets meet. You can do this with the map of metabolism, and it takes one table and some patience.

The table lies next to this chapter as the data set `human-reactions`. It has one row for each of the 2,378 reactions that Reactome files under human metabolism [@reactome2026]. Each row gives a name, what goes in, and what comes out. Take any molecule and count in how many rows it stands. A molecule that stands in many rows is a crossroads. Network people call it a hub.

::: lab lab:m2-01-roads-to-a-hub (Which molecules sit at the crossroads?) {kind=data data=human-reactions minutes=45}
*Question.* In how many human reactions do pyruvate, acetyl-CoA, ATP and NADH take part, compared with eleven other molecules?

*Your prediction.* Put these fifteen in order, the most frequent first: ATP, NADH, pyruvate, acetyl-CoA, glucose, glucose 6-phosphate, citrate, lactate, urea, cholesterol, glutamate, 2-oxoglutarate, alanine, aspartate, phenylalanine. Write the order down.

*Steps.*

1. *With a pencil.* Take every 238th row of the table. That gives nine rows, printed here in short form. Count in how many of the nine you find ATP, pyruvate and water.
2. *With a computer.* Open the file `human-reactions.csv` in a spreadsheet. For each molecule, count the rows in which its short name stands in the column `in_` or `out`. Count a row once, even when the name stands on both sides.
3. Use the short names of the table: `PYR` for pyruvate, `Ac-CoA`, `Glc` for glucose, `G6P`, `CIT` for citrate, `LACT`, `CHOL`, `L-Glu` for glutamate, `2OG` for 2-oxoglutarate, `L-Ala`, `L-Asp`, `L-Phe`. Count whole names only: `PYR` is also the end of `3MPYR`.
4. Put your fifteen counts in order and compare them with your prediction.

| Row | What goes in | What comes out |
| --- | --- | --- |
| 238 | cysteine, water | pyruvate, hydrogen sulfide, ammonium, H⁺ |
| 476 | an inositol phosphate in the cytosol | the same in the endoplasmic reticulum |
| 714 | the gene of a receptor | the receptor in the outer membrane |
| 952 | a product of a fatty acid, water | the same with two OH groups |
| 1190 | a branched acyl-CoA, water | a hydroxyacyl-CoA |
| 1428 | hydroxyproline in the cytosol | hydroxyproline in the mitochondrion |
| 1666 | phosphoenolpyruvate, ADP, H⁺ | pyruvate, ATP |
| 1904 | pantetheine | pantothenate, cysteamine |
| 2142 | a medicine for diabetes, a channel | the two bound together |

*From counts to an answer.* In the nine rows you find ATP once, pyruvate twice and water three times. One in nine is 0.11, and with nine rows this share is uncertain by about 0.10. The full table has ATP in 253 of 2,378 rows, which is 0.106. So the pencil gives the right size for ATP by luck and by sampling, and for pyruvate it is far too high: 35 rows of 2,378 are 0.015.

*What could be wrong.* The table counts what somebody wrote down. A reaction that runs both ways often stands there twice. Row 476 moves a molecule and changes nothing in it. Row 714 is no chemical step at all. Row 1904 forgot the water. And a count of rows says nothing about how many grams pass.
:::

## What the count says

@fig:m2-01-hub-counts shows the fifteen counts.

::: figure fig:m2-01-hub-counts {fig=m2-01-hub-counts width=1 alt="Fifteen bars, one under the other, with the number of reactions. ATP 253 and NADH 100 are pale with a coloured edge. Glutamate 57, acetyl-CoA 46, 2-oxoglutarate 42 and pyruvate 35 are in full colour. Alanine 17, glucose 16, aspartate 14, cholesterol 14, glucose 6-phosphate 13, phenylalanine 6, citrate 4, lactate 3 and urea 3 are grey."}
In how many of 2,378 human reactions each molecule stands [@reactome2026]. Pale bars: carriers. Full bars: four molecules made of carbon that sit at crossroads. Grey bars: nine others.
:::

Did you put glucose near the top? Many of us would. It is the most famous molecule of the fifteen, and it stands in 16 reactions, fewer than half as many as pyruvate. Fame is one thing and a crossroads is another.

Now look at all 2,467 names in the table. Almost half of them, 1,165, stand in one single reaction. The middle value is 2. That answers the first question of your prediction: a usual molecule has about two arrows, one in and one out, like a house in a side street. At the other end ten names stand in more than a hundred reactions each. They are water, H⁺, NADPH, NADP, ATP, oxygen, phosphate, ADP, coenzyme A and NAD.

Those ten belong to the traffic and not to the streets. Water and H⁺ take part in so much because everything happens in water. The others are carriers, and Section 4 is about them. Take them off, and ask which molecules with a carbon skeleton are left at the top. Glutamate comes first with 57, together with a shared name for all long fatty acids. Then come [[acetyl-coa]] with 46, 2-oxoglutarate with 42 and pyruvate with 35.

These four are the crossroads. You have met all of them if you have read Volumes F3 and M1:

- *pyruvate*, three carbons, what is left when a sugar is cut in half;
- *acetyl-CoA*, two carbons on a carrier, what sugar and fat both become;
- *2-oxoglutarate*, five carbons (many books print α-ketoglutarate for the same molecule);
- *glutamate*, the same five carbons with an amino group, the meeting point of nitrogen.

::: estimate est:m2-01-how-much-of-the-map (How much of the map do a few names touch?)
Count the reactions in which at least one name of a group stands. All numbers come from the same table.

*The four crossroads.* 149 of 2,378 reactions, which is $149/2378 \approx 0.06$. Four names of 2,467 are 0.16 percent of the names, and they touch 6 percent of the reactions. That is almost forty times their share.

*Three carriers,* each in all its forms: ATP or ADP in 257 reactions, NAD or NADP with or without electrons in 368, coenzyme A free or loaded in 258. Many reactions use two of them, so the total is smaller than the sum: 791 reactions, or $791/2378 \approx 0.33$.

*What this means.* If you know what the three carriers do, you understand something about one arrow in three. You do not yet know the other two.
:::

::: check chk:m2-01-usual-molecule
The mean number of reactions for each name in the table is 3.9, and the median is 2. Why is the mean so much larger? Which of the two tells you more about a usual molecule?
:::

## Is this so only in people?

One table from one database could fool us. Perhaps the people who filled it like pyruvate. So look for a second count, made by others, for another living thing.

::: evidence ev:m2-01-hubs-in-a-bacterium (Does a bacterium have the same crossroads?)
*Question.* Are the crossroads a habit of one database, or do they show up in a living thing that is far from us?

*Method.* Andreas Wagner and David Fell put together the central metabolism of the gut bacterium *Escherichia coli* from the literature, about 317 reactions with some 280 substances. For each substance they counted its neighbours, which are all substances that share a reaction with it [@wagner2001].

*Control.* They did the count with and without ATP, ADP, NAD and NADP. These stand in so many reactions that they join everything with everything.

*Result.* Without them the top of the list was glutamate with 51 neighbours, pyruvate with 29, coenzyme A with 29, 2-oxoglutarate with 27, glutamine with 22, aspartate with 20 and acetyl-CoA with 17. A substance had fewer than five neighbours on average.

*Rules out.* The idea that the crossroads are only a taste of the people who built Reactome, or something special to animals. All four of our crossroads stand among the first seven of a bacterium.

*Open.* Both counts were made from what was known, and central paths are the best studied ones. Some part of the pattern may come from where people have looked.
:::

Why should these molecules be the ones? One part of the answer is chemistry. Pyruvate, 2-oxoglutarate and acetyl-CoA are small, and each has a carbonyl group, C=O, at which bonds are easy to make and to break (Volume F3 has the reasons). A small molecule with such a handle can become many things. The other part is history. The same crossroads turn up in bacteria, plants and animals, so they were probably there before these groups parted. Chapter 16, When one step fails, comes back to this.

::: check chk:m2-01-false-shortcut
Somebody calculates that any two molecules on the map are only two steps apart: "glucose reacts with ATP, and ATP reacts with everything." Why is this shortcut no path that a carbon atom could take?
:::

You have four crossroads now. The next question is what the roads do there. Do they run in or out?
