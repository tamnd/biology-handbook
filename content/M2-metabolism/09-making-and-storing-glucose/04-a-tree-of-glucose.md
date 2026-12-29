---
title: A tree of glucose
---

In 1848 Claude Bernard reported something odd for an animal. There is sugar in the blood that leaves the liver, whether the food held sugar or not. The liver must make it from a stock. It took seven more years until Bernard had isolated this stock, and wrote in a notebook: "I baptize this substance glycogen" [@jorgens2013]. The word means maker of sugar.

::: definition def:m2-09-glycogen (Glycogen) {lean="none: a term of chemistry, not a statement of mathematics"}
**Glycogen** is a large branched molecule made of glucose, the store of sugar in animals and in many microbes. Along a chain the glycosidic bond joins carbon 1 of one glucose to carbon 4 of the next. At a branch a bond to carbon 6 starts a second chain.
:::

Starch in plants has the same two bonds, but its branches are further apart [@nelson2021]. Why branches at all, and why not a pool of glucose?

## Why not a bag of sugar?

Water moves by [[osmosis>]] to the side with more dissolved particles, and what counts is their number and not their size. In a well-filled liver the glucose units of glycogen would make about 400 millimoles in a litre if they swam free [@melendezhevia1993]. The blood plasma has about 285 millimoles of all particles together [@statpearls2024]. A liver cell with so much free sugar would take in water until it burst.

Pack the glucose into grains of 50,000 units, and 400 millimoles become $400/50000 = 0.008$ millimoles of grains. For osmosis this is almost nothing.

## Twelve tiers

How is such a grain built? The usual picture, @fig:m2-09-glycogen-tree, is a model, worked out from the lengths of the chains and the distances between branches [@melendezhevia1993]. In the middle sits a protein, glycogenin, which joins the first glucose to itself. From there chains grow outwards in tiers. Each chain has 13 glucose units. Each chain that is not in the last tier carries two branches, so each tier has twice as many chains as the one before it.

::: figure fig:m2-09-glycogen-tree {fig=m2-09-glycogen-tree width=1 alt="Left, a round tree seen as a flat slice: a plum disc in the middle, from which chains fork outwards in five tiers, with a ring for each tier. The chains of the last tier are orange. Right, one chain of thirteen hexagons in a row with two branches that go off. The four units next to the last branch are grey, and the outer units are orange, with the mark: phosphorylase stops four units from a branch."}
(a) The model of a grain of glycogen, a flat drawing of a ball with 5 of its 12 tiers. In the middle is glycogenin, and the chains of the outermost tier are orange. (b) A chain of 13 units with two branches. Phosphorylase cuts from the free end and stops four units before a branch.
:::

::: example ex:m2-09-twelve-tiers (Chains, units and ends in a full grain)
Tier 1 has one chain, tier 2 has two, tier 3 has four. Tier $n$ has $2^{n-1}$ chains, and all tiers up to $n$ have $2^n - 1$. For 12 tiers:

$$2^{12} - 1 = 4095 \qquad 13 \times 4095 = 53235 \qquad 2^{11} = 2048$$

In words: 4,095 chains, 53,235 glucose units, and 2,048 chains in the last tier. Each of these has a free end where enzymes can work. The last tier holds as many chains as all the others together, and one more.

Each tier adds 1.9 nanometres to the radius, and the authors give a width of 42 nanometres for a ball of 12 tiers.

*Look back.* Is it real? Most grains that people have measured are 20 to 30 nanometres wide, and none are much above 44 [@brewer2019]. So most grains are not full.
:::

Why does a grain not grow a thirteenth tier? The chains double with each tier, and the surface of the ball does not. At tier 12 each outer chain has about 2.7 square nanometres of the surface. At tier 13 it would have 1.6, and an enzyme is several nanometres wide. It would find no room to work [@melendezhevia1993].

The middle of the tree has a surprise. For a long time glycogenin was taken to be necessary: no core, no tree. Then mice were bred that have no glycogenin. They make glycogen all the same, with no protein in its middle, and their muscles hold more of it than usual [@testoni2017]. In their livers the amount is normal [@tan2025]. What starts a tree without its core is open.

## Why ends matter

The enzyme that cuts glycogen works only at the free ends. So the speed of the store depends on the number of its ends, and not on its size.

::: estimate est:m2-09-empty-tree (How long does it take to empty a grain?)
*Known.* Six volunteers sprinted for 30 seconds. In their fast muscle fibres each kilogram of dry muscle held 472 millimoles of glucose units and used 4.2 millimoles in a second [@greenhaff1994].

*Time for the store.* $472/4.2 = 112$ seconds, if the speed stayed the same. So a sprint could empty it in about two minutes.

*Speed of one end.* In each second $4.2/472$ of the store goes. For a full grain this is $53235 \times 4.2/472 = 474$ units in a second, shared by 2,048 ends. Since $474/2048 = 0.23$, each end loses one glucose unit in about 4 seconds.

*Without branches.* Let the same 53,235 units hang in one chain with one free end, cut at the same speed. It takes $53235/0.23 = 231000$ seconds, which is 64 hours.

*What is rough.* We took each grain as full and all alike. Smaller grains have fewer units and also fewer ends, so the answer moves by a small factor. The factor of 2,048 between the tree and the thread stays large.
:::

A sprinter with unbranched glycogen could not sprint on it. And glucose is also *added* at the ends.

::: check chk:m2-09-ten-tiers
A grain has 10 tiers. How many chains, glucose units and outer chains does it have? What share of all its chains lies in the last tier?
:::
