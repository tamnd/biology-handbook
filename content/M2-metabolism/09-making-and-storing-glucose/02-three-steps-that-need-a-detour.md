---
title: Three steps that need a detour
---

A red cell sends its lactate into the blood, as you saw in Chapter 4. A little later a cell of the liver takes this lactate in, and glucose comes out on the other side. The liver cell has in its [[cytosol>]] the same ten enzymes of [[glycolysis|glycolysis]] as the red cell. Is it enough to let them run backwards?

## Seven steps turn, three do not

An enzyme speeds up a step both ways, and the distance from equilibrium says which way wins. Near equilibrium a small change is enough to turn a step. Far away, no change that a cell can bear will do it.

::: example ex:m2-09-turn-a-steep-step (Could a liver turn the third step round?)
Phosphofructokinase puts the second phosphate on fructose 6-phosphate. In the liver of fed mice at 37 °C its $\Delta G$ was \qty{-21.6}{kJ/mol}, worked out from measured concentrations [@abekawa2026]. To reach zero, the ratio $Q$ of products to substrates must grow by the factor $e^{x}$, where $x$ is this energy divided by $RT$. At 37 °C, $RT$ is \qty{2.58}{kJ/mol}. So $x = 21.6/2.58 = 8.37$, and the ratio has to grow by $e^{8.37}$, which is about 4,300 times. The cell would need thousands of times more product, or thousands of times less ATP.

For the isomerase, the step in front of it, $\Delta G$ was \qty{-0.24}{kJ/mol}. Here the ratio has to grow by 10 %, and the step turns.
:::

So seven steps of glycolysis lie near equilibrium and serve both directions. Three lie far from it: the first, the third and the last [@chandel2021b]. These three need another way back, with other enzymes and other helpers. @fig:m2-09-side-by-side lays the two paths side by side.

::: figure fig:m2-09-side-by-side {fig=m2-09-side-by-side width=1 alt="A column of names from glucose at the top to pyruvate at the bottom. On the left arrows go down for glycolysis, on the right dashed arrows go up for gluconeogenesis. Between fructose 1,6-bisphosphate and phosphoenolpyruvate one double arrow stands for six shared steps, and another double arrow joins glucose 6-phosphate and fructose 6-phosphate. At three places the two directions use different arrows: glucose with glucose 6-phosphate, fructose 6-phosphate with fructose 1,6-bisphosphate, and phosphoenolpyruvate with pyruvate. The last detour goes through oxaloacetate in a box marked matrix, and glucose is set free in a box marked endoplasmic reticulum. Coins mark the ATP and GTP paid or earned at each step."}
Down on the left, glycolysis. Up on the right, gluconeogenesis. Double arrows are steps near equilibrium that both paths share, seven in all. The three detours have four enzymes of their own. A coin is one ATP or GTP for each glucose: a plus means earned, a minus means paid.
:::

## The first detour: a carbon on loan

You start at the bottom of the figure, with pyruvate, and want to get to phosphoenolpyruvate. On the way down this step makes an ATP and is steep. The way up takes two enzymes, and @fig:m2-09-borrowed-carbon shows their trick.

::: mechanism mech:m2-09-borrowed-carbon (From pyruvate to phosphoenolpyruvate)
1. *Load.* Pyruvate carboxylase, in the matrix of the [[mitochondrion>]], takes a carbon from bicarbonate, the dissolved form of carbon dioxide. One ATP pays. The vitamin biotin carries the carbon on the enzyme.
2. *Join.* The carbon goes onto carbon 3 of pyruvate. This gives oxaloacetate, with four carbons.
3. *Unload.* Phosphoenolpyruvate carboxykinase takes the same carbon off again as carbon dioxide. The two electrons of the broken bond stay behind.
4. *Hand over.* These electrons make a double bond between carbon 2 and carbon 3. The oxygen on carbon 2 takes a phosphate from GTP. The product is phosphoenolpyruvate.

::: figure fig:m2-09-borrowed-carbon {fig=m2-09-borrowed-carbon width=1 alt="Four panels. One: pyruvate as a chain of three numbered discs, and beside it an enzyme that holds a fourth disc, a borrowed carbon. Two: the four discs are joined, oxaloacetate. Three: the borrowed disc leaves as carbon dioxide, and a pair of dots stays at carbon 3. Four: the three discs with a double bond between 2 and 3 and a disc marked P on carbon 2, phosphoenolpyruvate."}
A carbon comes and goes. The orange disc is the borrowed carbon, and the numbers are those of pyruvate. The pair of dots in the third panel are the electrons that the leaving carbon has left behind. Not to scale.
:::
:::

What was the loan good for? The bond to the new carbon was made with an ATP, and its breaking helps to make the double bond and to seat the phosphate. So two payments, one ATP and one GTP, push the step up in two parts, and each part runs downhill. In the liver of fed mice $\Delta G$ was \qty{-3.5}{kJ/mol} for the first and \qty{-3.7}{kJ/mol} for the second. After 16 hours without food both were steeper, $-9.1$ and \qty{-5.3}{kJ/mol} [@abekawa2026].

The first enzyme works only in the matrix, and the next steps take place in the cytosol. The inner membrane does not let oxaloacetate through. So the cell turns it into malate, which has a carrier, and back again outside. Or it makes phosphoenolpyruvate in the matrix and sends that out. In human liver the second enzyme is found about equally in both rooms, and in the rat mostly in the cytosol [@modaressi1996].

## The second and the third detour: water takes the phosphate

From phosphoenolpyruvate the cell walks up six shared steps to fructose 1,6-bisphosphate. There the road is closed again.

- *Second detour.* Fructose 1,6-bisphosphatase cuts off the phosphate of carbon 1 with water. The product is fructose 6-phosphate, and a shared step turns it into glucose 6-phosphate.
- *Third detour.* Glucose 6-phosphatase cuts off the last phosphate with water, and glucose is free.

On the way down each of these phosphates came from an ATP. On the way up they leave as plain phosphate, and no ATP is made. This is why the steps run: water takes a phosphate from a sugar far downhill, while handing it to ADP would run uphill.

The last enzyme has a room of its own. It sits in the membrane of the [[endoplasmic-reticulum>|endoplasmic reticulum]] with its working side turned inwards, and a carrier brings the glucose 6-phosphate in [@bansal2022]. Liver and kidney have this enzyme. Muscle does not [@chandel2021]. So a muscle cell can make glucose 6-phosphate, but the phosphate stays on, and with its charges the molecule cannot leave. Now you know why the 400 grams in the muscles are closed to the brain.

::: check chk:m2-09-count-the-enzymes
Count the enzymes on the way from pyruvate up to glucose, without those that only help to cross a membrane. How many are shared with glycolysis, and how many are not?
:::

## What can feed the path

Whatever a cell can turn into pyruvate or into a later member of the path can become glucose.

::: compare cmp:m2-09-three-feeds (Three feeds for new glucose)
| | Lactate | Alanine | Glycerol |
| --- | --- | --- | --- |
| *Comes from* | red cells, muscles at work | proteins of muscle | stored fat |
| *Enters at* | pyruvate, after giving two electrons to NAD | pyruvate, after giving away its amino group | dihydroxyacetone phosphate, half-way up |
| *Molecules for one glucose* | 2 | 2 | 2 |
| *ATP and GTP for one glucose* | 6 | 6, and more for the nitrogen | 2 |
| *Detours on its way* | three | three | two |
:::

In nine people after a night without food, 12.6 micromoles of lactate came into the blood in a minute for each kilogram, and a third of it went on into glucose. Of alanine it was 4.2 micromoles, and more than two fifths went into glucose [@consoli1990]. Glycerol gave only about 3 % of the glucose in the blood of 13 people after a night, and yet half of all the glycerol went this way [@nurjhan1986].

What cannot feed it? The acetyl groups that come from most of a fat. In animals two carbons enter the [[citric-acid-cycle|citric acid cycle]] as an acetyl group and two leave as carbon dioxide, so none is left over for glucose. Chapter 11, Burning fat, follows these carbons one by one.

## Do the two halves meet?

Glycerol enters as a sugar of three carbons, dihydroxyacetone phosphate. A shared enzyme turns half of it into the other triose, and the two join tail to tail into one sugar of six. If this is right, marked glycerol must leave its mark in both halves of the glucose, in the same amount and at places that you can predict.

::: evidence ev:m2-09-two-halves (Where does the mark of glycerol end up?)
*Question.* Is new glucose made from two trioses that turn into each other?

*Method.* S. M. Cohen and co-workers put living liver cells of rats into the tube of a magnet at 25 °C and fed them glycerol with carbon-13 at both ends, carbons 1 and 3 [@cohen1979]. Carbon-13 answers to radio waves, and each place in glucose has its own tone. So one can listen while the glucose is made.

*Control.* The same cells with glycerol that carries carbon-13 in the middle. Now the mark must be at carbons 2 and 5.

*Result.* From glycerol marked at the ends, glucose was marked at carbons 1, 3, 4 and 6. The two halves had the same amount.

*Rules out.* That one half of the glucose is taken from another supply, or that the glycerol is broken into smaller pieces first. Then the marks would be unequal or in other places.

*Open.* The cells came from rats.
:::

So glucose is two trioses, joined at carbons 3 and 4. In glycolysis these two carbons become the acid end of pyruvate, and on the way back the acid end becomes carbon 3 or carbon 4.

::: check chk:m2-09-marked-pyruvate
A liver cell gets pyruvate that is marked at its methyl carbon, number 3. Leave side roads out. At which carbons of glucose do you find the mark?
:::
