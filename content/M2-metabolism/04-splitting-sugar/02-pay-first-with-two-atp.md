---
title: Pay first, with two ATP
---

A flask of yeast juice stands in warm water in London, about 1905. The yeast cells in it are broken and gone, but the juice still turns sugar into alcohol and gas. Then it slows down. Arthur Harden and William Young add a little sodium phosphate. Within minutes the juice foams, and the gas comes many times faster. After a while it falls back. They add phosphate again, and it foams again [@harden1906; @harden1914].

You met this juice in Volume M1, where it led to the first [[coenzyme|coenzyme]]. Is the phosphate a whip, which makes the juice work faster and stays what it is? Or is it a part of the reaction, which is used up?

::: evidence ev:m2-04-phosphate-foam (Is phosphate a whip or a part?)
*Question.* Does phosphate only speed up the juice, or does it take part and get used?

*Method.* Harden and Young put \qty{1}{g} of sugar in \qty{25}{mL} of yeast juice at 25 °C and read the gas every five minutes. Then they added a measured amount of phosphate.

*Control.* The same juice before the dose, with its slow and steady stream of gas.

*Predictions.* With a whip the fast stream goes on, and the extra gas has nothing to do with the size of the dose. A part is used up, so the fast stream ends, and the extra gas follows the dose.

*Result.* With glucose the stream rose to \qty{9.6}{mL} in five minutes and later settled at \qty{1.1}{mL}. The phosphate would match \qty{32.6}{mL} of gas, one molecule for one molecule. The extra gas was \qty{34.4}{mL}. With mannose it was \qty{34}{mL}, and with fructose \qty{32.6}{mL} [@harden1914].

*Rules out.* The whip. One molecule of phosphate disappears for each extra molecule of carbon dioxide.

*Open.* Where the phosphate has gone.
:::

They looked for it. It was no longer free. From the juice they got a sugar with *two* phosphates bound to it [@harden1914]. Today we call it fructose 1,6-bisphosphate, the product of step 3.

## Step 1: a phosphate that locks the door

Glucose comes into the red cell through a protein in the membrane. The same door would let it out again. Then hexokinase meets it.

::: remark rem:m2-04-hexokinase-recall (Hexokinase, in short)
You know this enzyme from M1, Chapter 10. It has two lobes with a cleft between them. When glucose lands in the cleft, the lobes close over it. Only then does the last phosphate of ATP sit beside carbon 6, and it moves across.
:::

The product, glucose 6-phosphate, has two negative charges. The door of the membrane does not take it, so the sugar stays inside [@nelson2021].

There is a puzzle here. The phosphate goes to an OH group of glucose. Water has an OH group too, and there are thousands of water molecules for each glucose. Why does the phosphate hardly ever go to water?

@fig:m2-04-hexokinase answers with measured shapes. In the open form, water can touch about 30 percent of the surface of a glucose that lies in the cleft. In the closed form it can touch 3 percent. The enzyme can move the phosphate only when it is closed, and then the one OH group beside the phosphate is that of the sugar. With no sugar the enzyme splits ATP about 40,000 times more slowly than it feeds glucose [@bennett1978].

::: figure fig:m2-04-hexokinase {fig=m2-04-hexokinase width=1 alt="Two outlines of yeast hexokinase, each with a large lobe below and a small lobe above. Left, open: a cleft lies between the lobes. Right, closed: the small lobe has turned down on a glucose. Water touches 30 percent of the sugar in the open form and 3 percent in the closed form. A bar marks two nanometres."}
Hexokinase of yeast, open and closed, as a slice through the cleft, drawn from the positions of its atoms in the Protein Data Bank. (a) Open form, entry 1IG8 [@kuser2000]. (b) Closed form with glucose, entry 3B8A [@kuser2008]. The small lobe has turned by about 15 degrees. The percentages are our own calculation: how much of the glucose a ball of the size of a water molecule can touch. An older closed structure, 1HKG, has almost the same shape [@steitz1981].
:::

The price is one ATP. In F2 you wrote the ledger: the phosphate on glucose costs \qty{13.8}{kJ/mol}, splitting ATP gives \qty{30.5}{kJ/mol}, and the sum is \qty{-16.7}{kJ/mol} at standard conditions. So the coupled step runs, and hardly runs back.

## Step 2: the C=O moves over by one

Open the ring of glucose, and it has a C=O group at carbon 1. Open the ring of fructose, and the C=O is at carbon 2. Glucose 6-phosphate isomerase moves it. The enzyme takes a hydrogen from carbon 2 and gives one to carbon 1. In between, both carbons carry an OH and share a double bond, an [[enol|enol]] twice over.

Not one atom is won or lost, and the energy hardly changes. But two things become possible. Carbon 1 is now a plain $\mathrm{CH_2OH}$ and can take a phosphate. And the C=O stands in the right place for the cut, as @sec:six-carbons-become-two-times-three shows.

## Step 3: a phosphate at the other end

Phosphofructokinase puts the second phosphate on carbon 1. Now the sugar has a phosphate at each end: fructose 1,6-bisphosphate. The prefix *bis* says that the two sit at two places.

This step too runs far downhill, and a cell controls it more closely than any other (@sec:three-steps-set-the-pace).

::: example ex:m2-04-account-so-far (The account after three steps)
Add the three steps, and cross out what is made and then used:

$$\text{glucose} + 2\,\mathrm{ATP} \rightarrow \text{fructose 1,6-bisphosphate} + 2\,\mathrm{ADP} + 2\,\mathrm{H^+}$$

*Charge.* Left: $0 + 2 \times (-4) = -8$. Right: $-4 + 2 \times (-3) + 2 = -8$.

*Phosphorus.* Left: $2 \times 3 = 6$. Right: $2 + 2 \times 2 = 6$.

*ATP.* The cell is two *down*. If the path stopped here, sugar would cost energy.
:::

So a cell with no ATP left cannot begin, even in a sea of sugar.

The two phosphates are not lost. From here to the last step, each molecule of the path carries at least one. It keeps the molecule in the cell and gives the enzymes something to hold. At the end both go to ADP, and the cell has its two ATP back. The profit has to come from somewhere else.

::: check chk:m2-04-whip
Suppose that phosphate were a whip after all. What would a second dose do when the juice has calmed down? What did Harden and Young see?
:::

::: check chk:m2-04-no-atp
A red cell has been without glucose until its ATP is gone. Now you give it glucose. Which enzyme stands still, and why?
:::
