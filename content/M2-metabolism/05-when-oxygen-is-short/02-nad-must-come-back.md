---
title: NAD must come back
---

A track cyclist stands on the pedals and goes all out for thirty seconds. Then come minutes of gasping. In these thirty seconds the thigh muscles have broken down sugar faster than the blood could bring oxygen for it. What did they do with the electrons?

A laboratory in Canada looked. Six people cycled with all their force for 30 seconds, and small samples of the thigh muscle were taken before and after. Before the sprint a kilogram of dry muscle held 2.7 millimoles of lactate. After it there were 76.1 [@parolin1999]. Lactate is pyruvate with two electrons more.

## The step that cannot be left out

Go back to Chapter 4, Splitting sugar. In the middle of glycolysis an aldehyde becomes an acid, and in this step the sugar loses a [[hydride-transfer|hydride]], a hydrogen with two electrons. $\mathrm{NAD^+}$ takes it and becomes NADH. The two ATP that glycolysis earns come after this step. No $\mathrm{NAD^+}$, no step. No step, no ATP.

One glucose becomes two halves, so it loads two $\mathrm{NAD^+}$. A cell has only a small stock of NAD. It is like the trolleys of a supermarket: there are enough of them only because each one comes back.

::: example ex:m2-05-chain-without-return (What stops first?)
Build the chain of causes for a cell in which nothing unloads NADH.

*Link 1.* Each half of a glucose turns one $\mathrm{NAD^+}$ into NADH. The empty carriers get fewer.

*Link 2.* When the last ones are loaded, the oxidation step stands still. The enzyme and the sugar are there, and the taker is missing.

*Link 3.* The steps before it go on for a moment and use up two ATP for each glucose. The steps after it get nothing and do not give four back.

*Link 4.* The ATP falls. In a muscle, the pull gets weak.

*The test.* The chain predicts that the cell still has sugar when it stops. A cell that stops from hunger has none.
:::

## Less than a second

How long does the stock last? We take a human muscle in a sprint, because people have measured both the stock and the use.

::: estimate est:m2-05-nad-sprint (How long does the NAD of a muscle last?)
*The stock.* Resting human muscle holds 1.5 to 1.9 millimoles of $\mathrm{NAD^+}$ in a kilogram of dry muscle, and a tenth of that or less as NADH [@white2012].

*The use.* In the sprint lactate rose by $76.1 - 2.7 = 73.4$ millimoles for each kilogram in 30 seconds [@parolin1999]. That is $73.4/30 \approx 2.4$ millimoles in a second. Each lactate stands for one NADH that was loaded and unloaded again.

*How long.* $1.5/2.4 \approx 0.6$ seconds and $1.9/2.4 \approx 0.8$ seconds.

*In the right room.* Most of the NAD of a muscle lies in the mitochondria. The [[cytosol>]], where glycolysis runs, has an estimated 0.5 millimoles [@white2012]. This lasts $0.5/2.4 \approx 0.2$ seconds.

The numbers come from different people. The lactate that had already left the muscle is not counted, so the true time is a little shorter. Trust the size: well under one second.
:::

@fig:m2-05-nad-stock shows the estimate as a graph. Both the band and the line reach zero before the cyclist has turned the pedals twice. Yet the sprint lasted 30 seconds. So each NAD molecule went round some 40 to 50 times, and each time something unloaded it.

::: figure fig:m2-05-nad-stock {fig=m2-05-nad-stock width=1 alt="(a) A graph with seconds across, from 0 to 1, and the NAD plus that is left up, in millimoles for each kilogram of dry muscle, from 0 to 2. A band for the whole muscle falls from 1.5 to 1.9 at the start to zero between 0.6 and 0.8 seconds. A lower line for the cytosol falls from 0.5 to zero at 0.2 seconds. (b) Two rows of eight squares. In the upper row, before the sprint, all squares are open. In the lower row, less than a second later, all are full, and the word stop stands beside them."}
How long the NAD of a muscle would last in a sprint if none of it came back. (a) The stock of $\mathrm{NAD^+}$ against time, worked out from measured stocks [@white2012] and a measured use [@parolin1999]. (b) The same thing with carriers: an open square is $\mathrm{NAD^+}$, a full one is NADH. This does not happen in a living muscle, because lactate dehydrogenase unloads the carrier.
:::

## Pyruvate takes the electrons

What unloads NADH in the thigh is the end product of glycolysis itself.

$$\mathrm{CH_3COCOO^- + NADH + H^+ \rightleftharpoons CH_3CH(OH)COO^- + NAD^+}$$

On the left stands pyruvate, on the right lactate. The enzyme is lactate dehydrogenase. Its name tells the reaction backwards: it takes hydrogen off lactate. The enzyme does both, and the amounts on the two sides decide the direction.

Look at what changes in pyruvate. The middle carbon has a double bond to oxygen, a ketone. The hydride from NADH lands on this carbon, the oxygen takes a proton from the water, and the ketone has become an alcohol. All three carbons are still there.

The ladder of potentials tells the direction. NAD stands at $-0.32$ volts and the pair of pyruvate and lactate at $-0.185$ volts, both at pH 7 with all else at one mole per litre and at \qty{25}{°C} [@nelson2021]. Electrons go to the higher place on this ladder. The step is \qty{0.135}{V}, and with two electrons that gives

$$\Delta G'^{\circ} = -2 \times 96.5 \times 0.135 \approx -26$$

in kilojoules per mole, under the same standard conditions. In the cell the step lies so near to equilibrium that physiologists measure lactate and pyruvate to read off how much of the NAD in the cytosol is loaded. In resting human muscle there are about 540 empty carriers for each loaded one [@white2012].

::: definition def:m2-05-lactate-fermentation (Lactate fermentation) {lean="none: a term of biochemistry, not a statement of mathematics"}
**Lactate fermentation** is a fermentation in which pyruvate takes the electrons of NADH and becomes lactate. One glucose gives two lactate and no gas.
:::

Many bacteria live in this way: they turn milk sugar into lactate, and the milk becomes yoghurt. A red blood cell does it all its life, with oxygen all around it, since it has no mitochondria that could use the oxygen.

## Close the books

Put glycolysis and this step together and see what is left over. The two NADH that were loaded are the two that are unloaded. They cancel.

$$\mathrm{C_6H_{12}O_6 \rightarrow 2\,CH_3CH(OH)COO^- + 2\,H^+}$$

Count it. Six carbons on the left and three plus three on the right. Twelve hydrogens on the left, and $2 \times 5 + 2 = 12$ on the right. Six oxygens on both sides. The charge is zero on the left, and two minus and two plus on the right. No $\mathrm{NAD^+}$ stands in the equation, and no oxygen gas. Next to it, the cell has turned two ADP into two ATP.

Two protons come out with two lactates, and a muscle does grow more acid in a sprint. Yet the last step by itself *takes up* a proton. So Robert Robergs and co-workers argued that the protons come from other reactions, above all from the splitting of ATP [@robergs2004]. The sum of all steps is not in dispute: two lactate and two protons for each glucose. People argue about which step to blame, and an equation of a sum cannot tell.

::: check chk:m2-05-red-cell-oxygen
A red blood cell is full of oxygen. Why does its NADH not give its electrons to this oxygen?
:::

::: check chk:m2-05-slower-ride
In an easy ride the muscle makes lactate at one hundredth of the rate of the sprint. How long would the NAD of the cytosol last without a way back? Does the muscle need the way back less?
:::
