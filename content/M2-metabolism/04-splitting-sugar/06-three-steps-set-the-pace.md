---
title: Three steps set the pace
---

Take a little fresh blood, stop all its enzymes at once, and measure how much there is of each molecule of the path. Shigeki Minakami and Haruhisa Yoshikawa did this in 1966 [@minakami1966]. In a litre of red cells they found 5 millimoles of glucose, but only 38.5 micromoles of glucose 6-phosphate and 7 of fructose 1,6-bisphosphate. Sugar pours through this path all day, and hardly anything lies in the middle of it.

A standard free energy belongs to a tube that nobody has: one mole per litre of everything. What is it in the *cell*?

## How far from balance?

You know the two numbers from F2. The [[equilibrium-constant|equilibrium constant]] $K$ is the ratio of products to substrates at rest. The [[reaction-quotient|reaction quotient]] $Q$ is the same ratio as it is now. When $Q$ is smaller than $K$, the step runs forward, and the free energy per mole is

$$\Delta G = RT \ln \frac{Q}{K}$$

In words: what counts is how far the cell is from the balance, and in which direction.

::: example ex:m2-04-hexokinase-in-the-cell (Step 1 in a red cell)
*Now.* $Q = \frac{[\text{glucose 6-phosphate}][\mathrm{ADP}]}{[\text{glucose}][\mathrm{ATP}]}$. In micromoles per litre that is $38.5 \times 180/(5000 \times 1830) = 0.00076$.

*At rest.* The authors take $K = 4000$. So there would be five million times more product for each substrate than there is.

*Free energy.* At 37 °C, $RT$ is 2.58 kilojoules per mole. The logarithm is $\ln(0.00076/4000) = -15.5$. And $2.58 \times (-15.5) = -40$ kilojoules per mole.

*How sure is it?* $K$ is hard to measure when so little substrate is left. With the standard value of F2 you get about \qty{-35}{kJ/mol}. The step is steep either way.
:::

Do the same for each step, and you get this table. Steps 4 and 5 stand together, and so do 6 and 7, as in the paper. From step 6 on, each value counts both halves of the glucose.

| Step | $Q/K$ | $\Delta G$ in the red cell, kJ per mole of glucose |
| --- | --- | --- |
| 1, hexokinase | 0.00000019 | −39.9 |
| 2, isomerase | 0.91 | −0.2 |
| 3, phosphofructokinase | 0.000044 | −25.9 |
| 4 and 5, aldolase and isomerase | 0.72 | −0.9 |
| 6 and 7, oxidation and first ATP | 0.62 | −2.5 |
| 8, mutase | 0.81 | −1.1 |
| 9, enolase | 0.61 | −2.6 |
| 10, pyruvate kinase | 0.0026 | −30.8 |

Three numbers in the middle column are tiny. The others are between a half and one.

::: evidence ev:m2-04-staircase (Is each step a small drop?)
*Question.* Is the drop from glucose to pyruvate shared out evenly in a living cell, or do a few steps take most of it?

*Method.* Minakami and Yoshikawa measured the amounts in the red cells of five samples of blood and compared each $Q$ with the known $K$ [@minakami1966].

*Control.* A step that is fast in both directions must agree with its $K$. Step 2 does: 0.41 now against 0.45 at rest.

*Result.* Hexokinase, phosphofructokinase and pyruvate kinase are far from balance. They take 96.6 of the 103.8 kilojoules, or 93 percent. The seven other steps share the rest.

*Rules out.* An even staircase. And steps 4 and 5, which stand 31 kilojoules *uphill* on paper, run down in the cell.

*Open.* Two values, 1,3-bisphosphoglycerate and the ratio of NAD to NADH, were calculated and not measured. And red cells are not muscle or liver.
:::

In @fig:m2-04-staircase the dashed staircase has a hill in the middle. The full one, of the cell, goes down all the way.

::: figure fig:m2-04-staircase {fig=m2-04-staircase width=1 alt="Two staircases from left to right on an axis of free energy from 0 to minus 110 kilojoules per mole of glucose. The full line, in a red cell, falls by 40 at step 1, by 26 at step 3 and by 31 at step 10, and is almost flat between them. The dashed line, at standard conditions, falls to minus 37 after step 3, climbs to minus 6 after steps 4 and 5, and ends at minus 81."}
Two staircases of free energy for one glucose. Dashed: at standard conditions, all substances at 1 mole per litre and pH 7. Full: with the amounts in human red cells. Both are worked out for 37 °C from the numbers of Minakami and Yoshikawa [@minakami1966]. Steps 6 to 10 count twice.
:::

## What a flat step means

A step near balance is not a slow step. It is a step that runs almost as fast back as it runs forward. For a reaction in one step, the backward traffic divided by the forward traffic is $Q/K$. For the isomerase of step 2 that is 0.91. So for every 100 molecules that go forward, 91 come back, and the path gets nine.

Such a step has little grip on the pace. Give the cell twice as much isomerase, and both streams double. The difference between them hardly changes.

At a steep step nearly nothing comes back, and only the enzyme holds the stream. When it gets faster or slower, the whole path can follow. So a steep step is a *possible* tap. How much of the pace it holds must be measured in each kind of cell, and often several enzymes share the grip.

Once the path runs steadily, all steps run at the same rate, and those after the cut at twice this rate. No step has a crowd in front of it.

## The committed step

Glucose 6-phosphate stands at a crossing. It can go down this path. In many cells it can also go into the store of sugar, glycogen (Chapter 9), or into the path that makes five-carbon sugars (Chapter 10). Fructose 1,6-bisphosphate stands on a road with hardly a turning.

::: definition def:m2-04-committed-step (Committed step) {lean="none: a term of biochemistry"}
The **committed step** of a pathway is the first step that is far from equilibrium and after which the molecule has no other path of any size to take.
:::

For glycolysis this is step 3, with phosphofructokinase. This enzyme listens to the state of the cell. Small molecules sit at a second place on it and change its shape, as you know from [[allosteric-regulation|allosteric regulation]] in M1. @fig:m2-04-pfk shows four signals.

- *ATP slows it.* ATP is a substrate of the enzyme and also a signal. A little of it speeds the reaction up. When there is much, ATP sits at a second place too, and the enzyme holds the sugar less well.
- *AMP speeds it up.* When AMP rises, ATP is falling.
- *Citrate slows some forms.* Citrate is a molecule of the citric acid cycle. When it piles up, there is enough material behind pyruvate.
- *Fructose 2,6-bisphosphate speeds it up.* It looks like the product of step 3, with a phosphate on carbon 2 in place of 1. But it is no station of the path. A separate enzyme makes it, as a signal, and in the liver hormones change its amount (Chapter 9).

::: figure fig:m2-04-pfk {fig=m2-04-pfk width=1 alt="Left, by how much each of four signals multiplies the rate of three human forms of phosphofructokinase at low sugar. AMP: muscle 0.75, liver 8.7, platelet 2.6. Fructose 2,6-bisphosphate: 1.8, 2.5 and 2.1. Citrate: 0.64, 1.0 and 0.22. ATP, twice as much: 0.78, 0.69 and 0.50. Right, rate against fructose 6-phosphate: the muscle form rises at once, the liver and platelet forms bend in an S and reach half speed about nine times later."}
Three human forms of phosphofructokinase, measured side by side at pH 7.4 and 25 °C. (a) How much each signal multiplies the rate when there is little fructose 6-phosphate. Left of 1 it slows the enzyme, right of 1 it speeds it up. (b) The rate with more and more fructose 6-phosphate, drawn from the measured constants [@fernandes2020].
:::

People have three forms of this enzyme, named after muscle, liver and platelets, and many cells mix them. AMP makes the liver form almost nine times faster at low sugar, and changes the muscle form little in this test. Citrate brakes the platelet form and leaves the liver form as it is. So "AMP switches phosphofructokinase on" is a good rule and not a law. In rat liver, fructose 2,6-bisphosphate works at a few micromoles per litre and takes away much of the brake by ATP [@vanschaftingen1981].

## How a small loss becomes a loud signal

ATP itself falls when a cell works, but it falls by little. An enzyme keeps three molecules in balance: two ADP become one ATP and one AMP. This makes AMP a loudspeaker.

::: example ex:m2-04-loudspeaker (Ten percent less ATP)
An example with made-up numbers near those of a red cell. ATP is 1.83 and ADP is 0.18 millimoles per litre. At balance, AMP times ATP, divided by ADP squared, is a fixed number. Take 1 for it.

*Before.* AMP is $0.18 \times 0.18/1.83 = 0.018$. All three together are 2.03.

*After.* Let ATP fall to 1.65, and keep the total. Then ADP is 0.317 and AMP 0.061. ATP has lost a tenth, and AMP has become $0.061/0.018 = 3.4$ times as large.
:::

## Turn off a pump, and see the sugar slow down

A red cell spends a good part of its ATP on the pump that moves sodium out and potassium in. Suppose that you stop this pump. If the *use* of ATP sets the pace, the path slows down.

::: evidence ev:m2-04-pump-off (Does the use of ATP set the pace?)
*Question.* Does a red cell split less sugar when it uses less ATP?

*Method.* Minakami and Yoshikawa kept washed human red cells at 37 °C with plenty of glucose for an hour. One part got ouabain, a molecule from plants that blocks the pump [@minakami1966b].

*Control.* The same cells with no ouabain.

*Result.* Lactate fell from 1.97 to 1.13 micromoles in an hour for each millilitre of cells, which is 43 percent less. The ratio of ATP to ADP rose from 4.6 to 6.3. The molecules *before* step 3 piled up, and those near the end became fewer.

*Rules out.* That the glucose outside sets the pace.

*Open.* A pile before step 3 and a lack behind it point to phosphofructokinase. But hexokinase slowed down as well.
:::

So here is a loop with nobody at the wheel. The pump uses ATP. ATP falls a little, and AMP and phosphate rise. Phosphofructokinase holds its sugar better, and ATP is made faster, until use and supply are even again.

## Two side doors

Milk sugar gives glucose and galactose, and table sugar gives glucose and fructose. All of them end in the same path [@chandel2021].

*Galactose* becomes glucose 6-phosphate in a few steps. It joins before step 3.

*Fructose* goes another way. In the liver another enzyme puts the phosphate on carbon 1. A cut follows, and the pieces join at step 5. So in the liver fructose comes in *behind* step 3, and the tap of phosphofructokinase does not hold it.

::: check chk:m2-04-double-isomerase
You double the amount of the enzyme of step 2 in a cell. What happens to the pace of the path, and why?
:::

::: check chk:m2-04-lactate-stops
A step has $Q/K = 0.5$. How many molecules come back for every 100 that go forward? And with $Q/K = 0.0026$?
:::
