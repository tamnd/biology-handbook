---
title: A carbon lost and two NADPH
---

Red blood cells have no [[mitochondrion>|mitochondria]]. They have no citric acid cycle, and the ten steps of glycolysis set no carbon dioxide free. Now give red cells some glucose with radioactive carbon at place 1, and catch the gas above them. Radioactive carbon dioxide comes off [@segal1961].

So there must be another road, and it must cut off carbon 1.

::: definition def:m2-10-pentose-phosphate-pathway (Pentose phosphate path) {lean="none: a term of biochemistry, not a statement of mathematics"}
The **pentose phosphate path** is a pathway in the cytosol that starts from glucose 6-phosphate. Its first part oxidises the sugar and gives two NADPH, one carbon dioxide and a sugar phosphate with five carbons. Its second part changes sugar phosphates of five carbons into sugar phosphates of six and three carbons, and back.
:::

A sugar with five carbons is a pentose, and that gave the path its name. Older books write "hexose monophosphate shunt".

## The first part in four steps

The path begins at a fork. Glucose 6-phosphate, the product of the first step of [[glycolysis]], can go on to fructose 6-phosphate, or it can meet G6PD. In @fig:m2-10-carbon-one-leaves keep your eye on carbon 1.

::: mechanism mech:m2-10-carbon-one-leaves (Carbon 1 leaves as carbon dioxide)
1. *The first hydride.* Glucose 6-phosphate lies in G6PD as a ring. Carbon 1 has one hydrogen. It goes over to NADP as a [[hydride-transfer|hydride]], and the first NADPH is full. Carbon 1 now has a double bond to oxygen. The ring is still closed.
2. *Water opens the ring.* A second enzyme lets water in. Carbon 1 becomes an acid group, $\mathrm{COO^-}$, and the molecule is a chain, 6-phosphogluconate.
3. *The second hydride, and carbon 1 goes.* A third enzyme takes a hydride from carbon 3, and the second NADPH is full. Carbon 3 now has a double bond to oxygen, two places away from the acid group. In such a molecule the bond to the acid group breaks easily, and carbon 1 leaves as carbon dioxide. What stays is ribulose 5-phosphate, with five carbons.
4. *A shift, or a flip.* One enzyme moves the double-bonded oxygen to the end of the chain and makes ribose 5-phosphate, the sugar of RNA. Another turns one hydroxyl group to the other side and makes xylulose 5-phosphate. Both steps go both ways.

::: figure fig:m2-10-carbon-one-leaves {fig=m2-10-carbon-one-leaves width=1 alt="Four panels from left to right with discs for the carbons 1 to 6 and a small disc P for the phosphate. One: a ring of glucose 6-phosphate; a hydrogen goes from carbon 1 to a square, NADPH. Two: water opens the ring to a chain, 6-phosphogluconate. Three: a second square fills, and carbon 1 leaves as carbon dioxide. Four: a chain of five carbons with a double arrow to ribose 5-phosphate and to xylulose 5-phosphate."}
The first part of the path. The carbons keep the numbers that they had in glucose. Full arrows mark steps that go one way in the cell, double arrows steps that go both ways. Not to scale.
:::
:::

In one line, with the molecules as they are at pH 7:

$$ \text{glucose 6-phosphate} + 2\,\mathrm{NADP^+} + \mathrm{H_2O} \rightarrow \text{ribulose 5-phosphate} + \mathrm{CO_2} + 2\,\mathrm{NADPH} + 2\,\mathrm{H^+} $$ {#eq:m2-10-first-part}

The first part goes one way in the cell [@stincone2015]. The step with water hardly runs backwards, and the carbon dioxide drifts away. Nothing drives the carbon back on.

The electrons add up too. By the count of Chapter 3 glucose has 24 to give. The sugar of five carbons has 20, the carbon dioxide has none, and two NADPH hold the other 4.

## The test with two labels

How did people find out which cells use this road? They used a difference between carbon 1 and carbon 6.

In glycolysis the sugar is cut in the middle, and the two halves become the same thing. Carbon 1 and carbon 6 both end as the methyl group of pyruvate. In tissues with mitochondria both come out later as carbon dioxide. On the pentose phosphate path, carbon 1 leaves in the third step, and carbon 6 stays behind (@fig:m2-10-label-test (a)).

::: evidence ev:m2-10-two-labels (Which road did the glucose take?)
*Question.* Does a tissue send some of its glucose down a road that cuts off carbon 1?

*Method.* Take two portions of glucose. One has radioactive carbon at place 1, the other at place 6. Give them to two samples of the same tissue, and collect the carbon dioxide. Ben Bloom, Marjorie Stetten and DeWitt Stetten did this with tissues of rats in 1953 [@bloom1953]. Stanton Segal, Mones Berman and Alberta Blair did it with people in 1961. Three men and one woman, 18 to 21 years old, got the sugar into a vein, and their breath was collected for five hours [@segal1961].

*Control.* Glucose with the label at carbon 6. With glycolysis and the citric acid cycle only, both labels must come out at the same speed.

*Result.* In all four people more of the label of carbon 1 came out than of carbon 6, at each time. After one hour it was 4.3 percent against 2.8 percent of the dose on average, and after five hours 37 percent against 32 percent [@segal1961].

*Rules out.* That all glucose goes down the ten steps of glycolysis.

*Open.* The ratio of the two is not the share of the path. With a model of the whole body the authors got a share of about 8 percent at rest, with a range from 7 to 12 percent.
:::

::: figure fig:m2-10-label-test {fig=m2-10-label-test width=1 alt="Panel a: glucose with six discs. By way of glycolysis carbon 1 and carbon 6 both end in the methyl group of pyruvate. By way of the pentose phosphate path carbon 1 leaves at once as carbon dioxide. Panel b: a graph of the percentage of the label in the breath over five hours. The line for carbon 1 climbs to 46 percent and lies above the line for carbon 6, which climbs to 39 percent."}
The test with two labels. (a) The logic. (b) One of the four people of 1961, with the label at carbon 1 and, in a second test, at carbon 6 [@segal1961].
:::

Read the curves in (b) from left to right. The gap opens early, because carbon 1 has the short way out. After one hour the ratio is $5.7/3.7 = 1.54$. Later the label of carbon 6 catches up by way of the citric acid cycle, and after five hours the ratio is $45.7/38.9 = 1.17$. The share of the path did not fall so much in four hours. So a paper that gives the ratio must also give the time.

## Who uses the road

The authors of 1961 put together what others had found in single tissues.

| Tissue | Share of glucose on the path |
| --- | --- |
| Milk gland of a rat that feeds its young | 40 to 60 percent |
| The same gland, after the young are weaned | 0 |
| Diaphragm, a muscle of a rat | 0 |
| Human red blood cells | 11 percent |

Milk contains much fat, and to build fat takes NADPH (Chapter 12). The muscle works and builds little fat. These are old values, and a zero means "too little to see" [@segal1961]. But the pattern has held. The road is wide where a cell builds, and where it has peroxide to clear away.

::: check chk:m2-10-label-two
Suppose that the glucose had its label at carbon 2. Would the first part of the path set it free as carbon dioxide?
:::
