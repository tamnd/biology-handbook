---
title: Counting the ATP of palmitate
---

In September a brown bird with long legs stands on a mudflat in Alaska, and its belly is round with fat. The bar-tailed godwit, *Limosa lapponica*, is about to fly to New Zealand in one go. Seven females with a small transmitter flew between 8,100 and 11,700 kilometres without landing, and they were in the air for six to nine days [@gill2009].

What is in the tank? Nine young males that died in an accident at the start of such a flight have been measured. Of 367 grams, 201 were fat. That is 55 percent of the bird [@piersma2021]. Why fat and not sugar? You can answer this with a count.

## One line for each gain

Take one molecule of palmitate. @sec:four-steps-again-and-again has the list of what it gives: 8 acetyl-CoA, 7 $\mathrm{FADH_2}$ and 7 NADH. Three numbers from earlier chapters turn the list into ATP. The [[electron-transport-chain|respiratory chain]] gives about 2.5 ATP for each NADH and about 1.5 for each $\mathrm{FADH_2}$ (Chapter 7, The respiratory chain). One acetyl group burned in the [[citric-acid-cycle]] gives 3 NADH, 1 $\mathrm{FADH_2}$ and 1 ATP or GTP, so $3 \times 2.5 + 1.5 + 1 = 10$.

::: example ex:m2-11-palmitate-in-atp (What does one palmitate give?)
| Line | How many | ATP for each | ATP |
| --- | --- | --- | --- |
| $\mathrm{FADH_2}$ from the seven rounds | 7 | 1.5 | 10.5 |
| NADH from the seven rounds | 7 | 2.5 | 17.5 |
| acetyl-CoA burned in the cycle | 8 | 10 | 80 |
| loading the chain on coenzyme A | 1 | -2 | -2 |
| **Sum** | | | **106** |

*Why minus two and not minus one?* Loading turns ATP into AMP. To make ADP from this AMP a cell spends the phosphate of a second ATP: $\mathrm{AMP + ATP \rightarrow 2\,ADP}$. So two ATP have become two ADP.

*A test of the list.* Each NADH and each $\mathrm{FADH_2}$ brings two electrons. The rounds give $14 \times 2 = 28$ electrons and the eight turns of the cycle $8 \times 4 \times 2 = 64$. One oxygen molecule takes four, so $92/4 = 23$ are needed. The balance says the same: $\mathrm{C_{16}H_{32}O_2 + 23\,O_2 \rightarrow 16\,CO_2 + 16\,H_2O}$.
:::

Three quarters of the ATP come from the acetyl groups. The other quarter comes from the seven rounds.

Is 106 a fact of nature? No. It is a count with two rounded means in it. Older books used 3 and 2 for the two carriers and got 129. A real cell gets less than 106, because protons leak back through the membrane and some of the gradient pays for other work (Chapter 7 has the reasons). What is firm is the list: 8, 7, 7 and the cost of loading.

::: check chk:m2-11-old-count
Work out the older number. Use 3 ATP for NADH and 2 for $\mathrm{FADH_2}$, with 12 for one acetyl group.
:::

## Gram for gram

A bird does not carry moles. It carries grams. So divide by the molar mass. @fig:m2-11-gram-for-gram has the result.

::: example ex:m2-11-fat-against-glycogen (How much ATP is in a gram?)
*Fat.* Palmitic acid has \qty{256.4}{g/mol}. So one gram gives $106/256.4 = 0.413$ moles of ATP. A whole fat of three palmitic acids with its glycerol gives nearly the same, about 0.42.

*Glycogen, dry.* One glucose unit in the chain has \qty{162.1}{g/mol}. Glucose gives 30 to 32 ATP. A unit cut from [[glycogen]] with phosphate saves one, so take 32. That is $32/162.1 = 0.197$ moles for each gram. Fat has 2.1 times as much.

*Glycogen as it is stored.* Glycogen loves water. In the body three to four grams of water go with each gram [@kreitzman1992]. Then one gram of the wet store holds only a quarter or a fifth of a gram of glycogen, and gives 0.049 or 0.039 moles. Fat has 8 to 10 times as much.
:::

::: figure fig:m2-11-gram-for-gram {fig=m2-11-gram-for-gram width=1 alt="Four bars with the ATP from one gram, in thousandths of a mole: palmitic acid 413, dry glycogen 197, glycogen with three parts of water 49, glycogen with four parts of water 39. Beside each bar stands one gram as a square: full for the first two, one quarter or one fifth full for the glycogen with its water."}
One gram of fuel, and the ATP that it gives by the count of this section. The squares show how much of the gram is fuel. The rest, in blue, is water.
:::

There are two reasons. The first is chemistry. The carbon atoms of a fat still have nearly all their electrons, and those of a sugar have already given some away to oxygen (Chapter 3, Carriers of electrons). The second reason is packing. A fat droplet keeps water out, and glycogen holds it.

Now fill the bird with glycogen in place of fat. For the ATP of 201 grams of fat it needs $201 \times 0.413/0.049 \approx 1700$ grams of wet glycogen. That is more than four times the mass of the whole bird. It would never leave the ground.

## Water from the fuel

Over the open sea there is nothing to drink. But look at the equation of @sec:where-did-the-ten-kilograms-go again. Burning makes water, and a gram of fat makes more than a gram of it, because the oxygen of the air is added.

::: estimate est:m2-11-a-bird-drinks-its-fuel (How much water does the fuel make?)
*For each gram.* 100 grams of a mean fat give $52 \times 18.02/861.4 \times 100 = 108.7$ grams of water.

*For the bird.* If it burned all 201 grams of fat, it would make $201 \times 1.087 \approx 219$ grams of water. That is almost twice the water that the measured birds had in their bodies, which was 31 percent of 367 grams, or 113 grams [@piersma2021].

*What this does not show.* The bird also breathes out water, thousands of times an hour, and it uses some protein with its fat. Whether the two sides are equal over eight days cannot be read from this estimate.
:::

::: check chk:m2-11-camel
Somebody says: "The hump of a camel is full of water." What is in it? Calculate how much water a kilogram of it could give, and say what else the camel must take in for this, and through which organ.
:::
