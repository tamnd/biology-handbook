---
title: A ladder of phosphate
---

A sprinter crouches in the blocks. The gun goes, and in the next second the large muscles of the legs begin to split ATP many times faster than at rest. The blood has not brought any more oxygen yet. And the muscle holds so little ATP that it would be gone in a second or two. Yet the sprinter runs.

Something makes ATP again, on the spot, faster than breathing can.

## Handing on a phosphate

::: definition def:m2-02-phosphoryl-transfer (Phosphoryl transfer) {lean="none: a term of chemistry"}
A **phosphoryl transfer** is a reaction in which a phosphorus with three of its oxygens, the group $\mathrm{-PO_3^{2-}}$, goes from one molecule to another. The molecule that gives it keeps the oxygen of the old bridge, and an atom of the taker, most often an oxygen, attacks the phosphorus.
:::

Hexokinase hands the group from ATP to glucose (Volume M1, Chapter 10). When water is the taker, we call it hydrolysis. Water is one taker among many.

Many molecules can give such a group. Which can give to which? We need one yardstick, and we take water. Let each molecule give its phosphate to water, under standard conditions, and write down by how much the free energy falls. A large fall means that the molecule holds its phosphate high.

| Molecule that gives its phosphate to water | $\Delta G'^{\circ}$, kJ/mol |
| --- | --- |
| phosphoenolpyruvate | −61.9 |
| 1,3-bisphosphoglycerate | −49.4 |
| phosphocreatine | −43.1 |
| ATP, to ADP | −30.5 |
| glucose 6-phosphate | −13.8 |

These are standard values at pH 7 and \qty{25}{°C}, from the table in the review of Lucien Bettendorff and Pierre Wins [@bettendorff2026]. @fig:m2-02-phosphate-ladder turns the table into a ladder. A molecule can hand its phosphate to a taker lower down. ADP, sitting on the step of ATP, can take from the three above it. ATP can give to glucose below it.

::: figure fig:m2-02-phosphate-ladder {fig=m2-02-phosphate-ladder width=1 alt="A ladder with a scale from 0 to 70 kilojoules per mole at the left. Five steps stand at their heights, each with a small disc marked P: phosphoenolpyruvate at 61.9, 1,3-bisphosphoglycerate at 49.4, phosphocreatine at 43.1, ATP at 30.5 with its coin of three dots, and glucose 6-phosphate at 13.8. Three arrows come down from the upper steps to the step of ATP, and one arrow goes down from ATP to glucose 6-phosphate."}
The ladder of phosphate transfer. The height is the free energy that is set free when water takes the phosphate, under standard conditions. A phosphate can be handed down by itself, and an arrow shows each handover that a cell uses. Values from a review [@bettendorff2026].
:::

Why does phosphoenolpyruvate stand so high? Because of what is left. When its phosphate goes, the rest is a form of pyruvate in an awkward shape, an enol, and it falls at once into the common one. This is the lesson of Section 2 again: look at the products.

ATP stands in the *middle* of the ladder. That is what makes it the coin. At the top, nothing could make it again by handing over a phosphate. At the bottom, it could pay for nothing. Chapter 4, Splitting a sugar, uses both of the top steps to make ATP.

::: example ex:m2-02-two-steps-down (From phosphocreatine to ADP)
*Step 1.* Phosphocreatine and water give creatine and phosphate: \qty{-43.1}{kJ/mol}.

*Step 2.* To put the phosphate on ADP is the reverse of ATP splitting: \qty{+30.5}{kJ/mol}.

*Step 3.* The sum is $-43.1 + 30.5 = -12.6$ kilojoules per mole. The water cancels. The handover runs from phosphocreatine to ADP.

*Step 4. The constant.* $K' = e^{12.6/2.479} = 161$, at pH 7. John Lawson and Richard Veech measured this constant directly in the test tube and found 166, at \qty{38}{°C} with \qty{1}{mmol/L} of free magnesium [@lawson1979].
:::

## The first six seconds

::: definition def:m2-02-phosphocreatine (Phosphocreatine) {lean="none: the name of a substance"}
**Phosphocreatine** is creatine, a small molecule with nitrogen, with a phosphate on one of its nitrogens. Muscle and brain hold it as a store of phosphate that can be handed to ADP in one step.
:::

The enzyme of this step is creatine kinase (RHEA:17157) [@bansal2022]:

$$ \text{phosphocreatine} + \text{ADP} + \mathrm{H^+} \rightleftharpoons \text{creatine} + \text{ATP}. $$ {#eq:m2-02-creatine-kinase}

At rest a calf muscle holds about \qty{35}{mmol/L} of phosphocreatine, against 8 of ATP [@zoladz2010]. When ADP goes up, the reaction runs to the right. It needs one step and no oxygen. The ATP hardly falls as long as phosphocreatine lasts. When the runner rests, the same enzyme runs backwards, and new ATP from the mitochondria fills the store again.

::: estimate est:m2-02-six-seconds (How long would ATP last without help?)
Eight men went as hard as they could on a bicycle for six seconds. A small sample of the thigh muscle before and after showed that 57 percent of the phosphocreatine was gone. It had made about half of the ATP that did not come from oxygen, and the splitting of sugar to lactate the other half [@gaitanos1993].

*How much ATP?* With 35 millimoles of phosphocreatine in a litre, $0.57 \times 35 = 20$ were used. The other half adds 20 more. So a litre of muscle used about 40 millimoles of ATP in six seconds, or nearly 7 in a second.

*How long would the stock last?* The stock is about 8 millimoles in a litre: $8/7 = 1.1$ seconds.

We put the calf of some men together with the thigh of others, so the number could be half or double.
:::

@fig:m2-02-sprint shows the store in a longer effort. After 30 seconds, 17 percent was left. After less than four minutes of rest, 79 percent was back [@bogdanis1996]. Longer runs wait for Chapter 15, One body, many organs.

::: figure fig:m2-02-sprint {fig=m2-02-sprint width=1 alt="A chart of the phosphocreatine that is left in the thigh muscle, in percent of the value at rest. Four columns: 100 at rest, 43 after a sprint of 6 seconds, 17 after a sprint of 30 seconds, and 79 after 3.8 minutes of rest that follow. Above, three small pictures of the handover: phosphocreatine gives its phosphate disc to a coin of ADP with two dots, and a coin of ATP with three dots and free creatine come out."}
The store that pays first. Above: the handover, with a disc marked P for the phosphate. Below: phosphocreatine in the thigh, as a share of the value at rest, for the means of eight men in each of two studies [@gaitanos1993; @bogdanis1996]. The two studies had different men, so the columns do not belong to one run.
:::

## Is it ATP that the muscle uses?

For thirty years this was a sore point. Phosphocreatine was found in 1927, and in 1930 Einar Lundsgaard showed that a muscle whose sugar splitting is blocked still contracts and uses up phosphocreatine. ATP was known from 1929. But when somebody looked for the ATP that a short contraction uses, there was no less of it than before [@barclay2023]. Was ATP the fuel at all, or was it phosphocreatine?

::: evidence ev:m2-02-atp-is-used (Catch the ATP before it is made again)
*Question.* Does a muscle that contracts split ATP, or does it use phosphocreatine directly?

*Method.* In 1962 D. F. Cain and R. E. Davies blocked creatine kinase in a frog muscle with a chemical. They let the muscle contract, froze it at once, and measured both substances [@cain1962; @barclay2023].

*Control.* Muscles without the block. In these the phosphocreatine fell with the work that the muscle did.

*Result.* With the block, the muscles still contracted. Now the phosphocreatine did not fall, and the ATP did.

*Rules out.* That the machine of the muscle takes its phosphate from phosphocreatine. If it did, the store would have fallen and the ATP would have stayed.

*Open.* A small doubt remained about what else the chemical does.
:::

The ATP had been used all along. It was made again so fast that nobody saw the gap.

::: check chk:m2-02-ladder-direction
Can glucose 6-phosphate hand its phosphate to ADP under standard conditions? Work out $\Delta G'^{\circ}$.
:::

::: check chk:m2-02-half-of-store
A muscle at rest has \qty{35}{mmol/L} of phosphocreatine and splits \qty{7}{mmol/L} of ATP in a second in a sprint. Suppose that only phosphocreatine made ATP again. How long would it last?
:::
