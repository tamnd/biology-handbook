---
title: Exercises
---

One star means a short problem, three stars a small project.

::: exercise exr:m2-07-who-am-i {level=1 kind=context}
Name the machine or the carrier.

1. I take electrons one at a time from complex III, and I live in the water beside the membrane.
2. I sit in the membrane, and I am also an enzyme of the citric acid cycle.
3. I make ATP, and I have never held an electron.
4. I am the only one who meets oxygen.
5. I carry two electrons and two protons through the oil.
:::

::: exercise exr:m2-07-worth-of-acetyl {level=1 kind=computation}
One acetyl group goes once round the citric acid cycle. It fills 3 NADH and 1 FADH₂, and it makes 1 GTP.

1. How many protons does the chain move out for it?
2. How many ATP is that, with 4 protons each, and how many with the GTP added?
3. One turn uses no oxygen directly. How many molecules of O₂ does the chain use for its carriers?
:::

::: exercise exr:m2-07-another-chain {level=1 kind=data}
A bacterium has a chain of four carriers, P, Q, R and S. Three poisons cut it at three places. Full carriers are marked with F and empty ones with E.

| Cut | P | Q | R | S |
| --- | --- | --- | --- | --- |
| X | E | E | F | E |
| Y | F | E | F | F |
| Z | E | E | F | F |

1. Write down the order of the four carriers, from food to oxygen.
2. Where does each poison cut?
3. A fourth poison leaves all four carriers empty. Where does it cut?
:::

::: exercise exr:m2-07-breathing-nitrate {level=1 kind=computation}
Some bacteria of the soil live without oxygen and give their electrons to nitrate. The pair of nitrate and nitrite has a potential of +0.42 V at pH 7 [@nelson2021].

1. How large is the fall from NADH, at −0.32 V, to nitrate?
2. How much energy does one mole of NADH give, for two electrons? One volt is worth 193 kilojoules per mole for two electrons.
3. Compare with the 220 kilojoules for oxygen. Why do many of these bacteria use oxygen first when both are there?
:::

::: exercise exr:m2-07-atp-for-each-oxygen {level=1 kind=computation}
One glucose uses 6 O₂ and gives 32 ATP, of which 28 come from the chain.

1. How many atoms of oxygen are that?
2. How many ATP of the chain go with one atom?
3. This is less than 2.5. Which carriers pull it down?
:::

::: exercise exr:m2-07-lactate-as-fuel {level=2 kind=computation}
The heart takes lactate from the blood and burns it. Lactate becomes pyruvate in the cytosol, which fills 1 NADH. Then the pyruvate is burned in the matrix.

1. List all carriers that one lactate fills, and the ATP made without the chain.
2. Count the ATP for one lactate, once with each shuttle.
3. One glucose gives two lactate and a gain of 2 ATP. Show that your numbers add up to the 32 and the 30 of the proposition.
:::

::: exercise exr:m2-07-leaking-share {level=2 kind=derivation}
A share $\lambda$ of the protons that are moved out leaks back past ATP synthase. Take 112 protons for each glucose, 4 protons for each ATP, and 4 ATP made without the chain.

1. Show that one glucose gives $Y(\lambda) = 32 - 28\lambda$ ATP.
2. What are $Y(0)$ and $Y(1)$? Which one describes a strong uncoupler?
3. In resting liver cells about 1.3 ATP were made for each atom of oxygen [@brand1993]. Take 2.5 as the value without a leak. Which share $\lambda$ would explain the difference if the leak were the only cause?
4. Protons do not leak in fixed shares. Why is the share larger when a cell makes little ATP?
:::

::: exercise exr:m2-07-protons-with-errors {level=2 kind=data}
In mitochondria of rat liver the chain moved $8.3 \pm 1.0$ protons for each atom of oxygen with a fuel that fills NAD, and $6.0 \pm 0.2$ with succinate [@alshawi1981].

1. Turn both values and their uncertainties into ATP for each atom of oxygen, with 4 protons for each ATP.
2. Compare with the measured means of the lab, 2.47 and 1.55.
3. By how many of its own uncertainties does 8.3 lie below 10? Is that a contradiction?
4. The difference between the two numbers is the share of complex I. What do you get, and how uncertain is it? (Uncertainties of a difference add as squares.)
:::

::: exercise exr:m2-07-milliseconds {level=2 kind=data}
Half-times for emptying after a shot of oxygen were 2 ms for cytochrome *c*₅₄₉, 8 ms for *b*₅₅₇ and 500 ms for *b*₅₅₃ [@storey1969]. Suppose that each empties at a fixed share per time.

1. Which share of each is still full after 8 ms?
2. Calculate the rate constant $k = 0.693/t_{1/2}$ of each, in 1/s.
3. In a working chain each cytochrome is filled and emptied about 50 times a second. Which of the three cannot be on the main line?
:::

::: exercise exr:m2-07-size-of-the-ring {level=2 kind=derivation}
Let a synthase need $c$ protons for three ATP, and let the delivery cost one more proton for each ATP.

1. Show that one glucose with 112 protons gives $Y = 4 + 336/(c+3)$ ATP.
2. Calculate $Y$ for $c = 8$, 9, 10 and 15.
3. For which $c$ do you get the 32 of the textbooks?
4. Where could a large ring be useful, though it gives fewer ATP? Think of a store of protons that is only a little fuller than the matrix.
:::

::: exercise exr:m2-07-water-that-you-make {level=2 kind=estimation}
A person at rest gives off 100 watts, and each mole of oxygen goes with about 470 kilojoules.

1. How many moles of O₂ does this person use in a day?
2. How much water does complex IV make from it, in grams?
3. Compare it with a day's drinking. Some animals of the desert hardly drink. What could help them?
:::

::: exercise exr:m2-07-oxygen-is-short {level=3 kind=derivation}
A cell has little oxygen and plenty of fuel. Which fuel gives more ATP for each O₂: glucose or palmitic acid?

Use 2.5 and 1.5 ATP, and the high way in for glucose. One palmitic acid gives 8 acetyl-CoA, 7 NADH and 7 FADH₂, and it costs 2 ATP at the start. Each acetyl-CoA is worth 10 ATP. Then find a general rule: how does the ATP for each O₂ depend on the ratio of FADH₂ to NADH?
:::

::: exercise exr:m2-07-an-unknown-poison {level=3 kind=context}
A new substance lowers the ATP of cells. You have mitochondria, an electrode for oxygen, a light meter for cytochromes, a known uncoupler, NADH-filling fuel, succinate and ADP. The substance could (a) block complex I, (b) block complex IV, (c) block ATP synthase, or (d) be an uncoupler. Plan the shortest row of measurements that tells the four apart. Write down what you expect for each.
:::

::: exercise exr:m2-07-honest-interval {level=3 kind=estimation}
"One glucose gives 30 to 32 ATP." Make an honest interval. Let the protons for each ATP lie between 11/3 and 4, the leaking share between 0 and 0.26, and the shuttle be either one. Find the lowest and the highest yield. Then let a spreadsheet draw each input by chance a thousand times, and draw the histogram. Which input widens it most? What would you print in a textbook?
:::

::: exercise exr:m2-07-more-papers {level=3 kind=data}
The table of the lab has five papers. Find three more in which a P/O ratio of mitochondria was measured, before 1975 if you can. Write down animal, organ, fuel, ratio, uncertainty and method. Add them to the drawing. Do older values lie closer to whole numbers? Give two explanations, one from chemistry and one from people.
:::
