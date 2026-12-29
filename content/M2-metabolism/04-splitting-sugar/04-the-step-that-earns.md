---
title: The step that earns
---

In 1939 Otto Warburg and Walter Christian made crystals of an enzyme from yeast, and called it the oxidising enzyme of fermentation [@martin2017]. Give it glyceraldehyde 3-phosphate, NAD and phosphate, and NADH appears. Leave out the phosphate, and the reaction soon stops.

Why should an oxidation need phosphate? The answer is the heart of this chapter. In step 6 the cell takes two electrons from a sugar, and it catches a part of the energy in a new bond to phosphate. Everything before was preparation. Everything after is collection. @fig:m2-04-earning shows how.

## From an aldehyde to an acid, in three moves

The top carbon of glyceraldehyde 3-phosphate, carbon 3 or 4 of the glucose, is an aldehyde: C=O with one hydrogen. When it becomes an acid, it loses two electrons, and the change runs far downhill. The enzyme lets the electrons go to NAD. And it does not let the acid fall free.

::: mechanism mech:m2-04-earning (How an oxidation is caught in a phosphate)
1. The enzyme has a cysteine in its [[active-site>|active site]], with a sulfur atom at the end. The sulfur adds to the aldehyde carbon. The sugar now hangs on the enzyme.
2. The carbon gives its hydrogen away as a hydride, H with two electrons, to the NAD beside it. Now carbon has a C=O again and is bound to sulfur. This is a [[thioester|thioester]], and it holds much of the energy.
3. NADH leaves and a new NAD takes its place. A free phosphate cuts the thioester and takes the place of the sulfur. The product, 1,3-bisphosphoglycerate, leaves, and the enzyme is free.
4. A second enzyme, phosphoglycerate kinase, moves this phosphate to ADP. The first ATP is made, and 3-phosphoglycerate is left.

::: figure fig:m2-04-earning {fig=m2-04-earning width=1 alt="Four panels. a: a sulfur of a plum enzyme is bound to the carbon marked 3 and 4 of a short chain, and an open square of NAD waits. b: the square is full, NADH, and the carbon has a double-bonded oxygen. c: a phosphate sits on the carbon in the place of the sulfur, and the sulfur is free. d: on a second enzyme the phosphate goes to a coin with two dots, and it becomes a coin with three."}
The step that earns, and the step that collects. The disc with the numbers 3 and 4 is the same carbon in all four panels. A full square is NADH, an open one is NAD. The enzymes are drawn as plain shapes, and nothing is to scale.
:::
:::

The third move decides the matter. If *water* cut the thioester, the energy would go off as heat. When *phosphate* cuts it, the acid leaves with a phosphate on it, a mixed [[acid-anhydride|anhydride]]. This bond is worth more than the one in ATP. Its reaction with water gives about \qty{52}{kJ/mol} at standard conditions, against \qty{30.5}{kJ/mol} for ATP [@martin2017]. So step 7 can hand the phosphate to ADP and still run downhill.

Two reactions are [[energy-coupling|coupled]] when they share a molecule, as you know from F2. Here the shared molecule sits on the enzyme and never leaves it.

::: evidence ev:m2-04-acyl-enzyme (Does the sugar hang on the enzyme?)
*Question.* Does the enzyme carry the sugar on its sulfur, or does it only bring NAD, sugar and phosphate together?

*Predictions.* If the sulfur carries the sugar, one can catch the loaded enzyme, and an enzyme without this sulfur does no work. If not, no part of the sugar is ever bound to it.

*Method.* In 1955 Isidore Krimsky and Efraim Racker started from the far end. They gave the enzyme its product, or a smaller molecule with the same kind of bond, and looked for a loaded enzyme [@krimsky1955]. Much later, researchers changed this cysteine in a bacterial enzyme to alanine, which has no sulfur [@wolfson2013].

*Control.* A second cysteine, four places further on, was changed in the same way.

*Result.* The loaded enzyme was there, and it was stable enough to be studied. Without the first cysteine the enzyme did not work at all. Without the second it was as fast as before.

*Rules out.* An enzyme that only brings the partners together.

*Open.* How the parts of the enzyme move.
:::

Compare this with chymotrypsin in M1, Chapter 12. There an [[acyl-enzyme|acyl-enzyme]] waits for water. Here one waits for phosphate.

## The first ATP

In step 7 the phosphate goes straight from a molecule of the path to ADP. No membrane is needed, no gradient and no oxygen.

::: definition def:m2-04-substrate-level (Substrate-level phosphorylation) {lean="none: a name of a way to make ATP"}
**Substrate-level phosphorylation** is the making of ATP from ADP with a phosphate that comes directly from a molecule of the pathway, the substrate of the enzyme.
:::

The other way to make ATP is the motor in the membrane of the mitochondrion, the [[atp-synthase>|ATP synthase]]. It uses a gradient of protons (Chapter 7). The red cell has only the first way.

After step 7 the cell has earned back the two ATP that it paid. The account stands at zero, and each half still has one phosphate.

## How to get value out of a poor phosphate

3-phosphoglycerate has its phosphate on a plain OH group. This bond is worth much less than the one in ATP [@nelson2021], so it cannot pay for one. Three steps change that (@fig:m2-04-handovers).

::: figure fig:m2-04-handovers {fig=m2-04-handovers width=1 alt="Four panels with a chain of three carbon discs, 3 and 4 on top, 2 and 5 in the middle, 1 and 6 below. a: the phosphate moves from the lowest carbon to the middle one. b: water leaves, and a double line joins the two lower carbons. c: the phosphate goes to a coin. d: the double line has gone, and the middle carbon has a double-bonded oxygen: pyruvate."}
The last three steps. (a) The phosphate moves to the middle carbon. (b) Water leaves, and two carbons share a double bond. (c) The phosphate goes to ADP. (d) The enol that is left flips at once into its other form, pyruvate. This flip is where the energy comes from. The carboxylate group is drawn as a disc with its number and two oxygens.
:::

*Step 8.* Phosphoglycerate mutase moves the phosphate from the end carbon to the middle one. Now an OH group stands at the end.

*Step 9.* Enolase takes that OH and a hydrogen off as water. Two carbons now share a double bond, and the middle one carries the phosphate. This is phosphoenolpyruvate.

*Step 10.* Pyruvate kinase gives the phosphate to ADP. The second ATP of this half is made.

The name tells you what is special: *enol*. An enol has its OH on a carbon with a double bond, and here it flips at once into the form with C=O. As long as the phosphate sits on the oxygen, the flip is blocked. When it goes, the flip pulls the whole step downhill. So the last ATP is not paid by a rich bond that breaks. It is paid by what the molecule becomes afterwards.

::: example ex:m2-04-net-equation (The whole account)
Write steps 1 to 5 once and steps 6 to 10 twice, and cross out all that is made and used again.

$$\text{glucose} + 2\,\mathrm{ADP} + 2\,\mathrm{P_i} + 2\,\mathrm{NAD^+} \rightarrow 2\,\text{pyruvate} + 2\,\mathrm{ATP} + 2\,\mathrm{NADH} + 2\,\mathrm{H^+} + 2\,\mathrm{H_2O}$$

*ATP.* Paid $2$, earned $2 \times 2 = 4$, net $2$.

*Charge.* Left: $0 + 2 \times (-3) + 2 \times (-2) + 2 \times (-1) = -12$. Right: $2 \times (-1) + 2 \times (-4) + 2 \times (-2) + 2 \times (+1) + 0 = -12$.

*Phosphorus.* Four phosphates went to ADP. Two are the ones that ATP gave at the start.
:::

Now you know where the profit comes from. The two phosphates that the cell paid come home again, and that is no gain. The gain is the two that came in at step 6, pulled in by an oxidation.

## One thing is not in order yet

Look at the equation again. It uses up two NAD and leaves two NADH. A cell holds only a little NAD. If nothing turned NADH back, step 6 would soon stand still, and with it all the ATP. The red cell gives the two electrons to pyruvate, which becomes lactate, and NAD is back. Yeast does it in another way. Chapter 5, When oxygen is short, begins at this point.

::: check chk:m2-04-water-cuts
Suppose that the enzyme of step 6 let water cut the thioester in half of all rounds. How many ATP would one glucose then give, net?
:::

::: check chk:m2-04-where-profit
"The cell pays two phosphates and gets four, so sugar contains two phosphates." What is wrong, and where do the two extra ones come from?
:::
