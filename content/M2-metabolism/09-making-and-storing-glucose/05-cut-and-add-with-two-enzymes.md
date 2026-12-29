---
title: Cut and add with two enzymes
---

A volunteer sprints on a treadmill for 30 seconds, as hard as they can. A thin needle takes a thread of thigh muscle before and after. In the fast fibres more than a quarter of the glycogen has gone: 126 of 472 millimoles for each kilogram of dry muscle [@greenhaff1994]. Which tool cut so many bonds in half a minute, and what was the price?

## Cut with phosphate, not with water

Your mouth cuts starch with water. The muscle cuts glycogen with phosphate. Glycogen phosphorylase takes the glucose unit at a free end, breaks its bond to the next unit, and puts a phosphate in the gap. The unit leaves as glucose 1-phosphate, and the chain is one unit shorter:

$$\text{glycogen}_n + \mathrm{P_i} \rightarrow \text{glycogen}_{n-1} + \text{glucose 1-phosphate}$$

This saves a coin: the sugar comes out with a phosphate that no ATP has paid. A second enzyme moves the phosphate from carbon 1 to carbon 6. Glucose 6-phosphate enters glycolysis after the first payment, so a unit from glycogen earns 3 ATP on its way to pyruvate and not 2.

In muscle this is the end of it. In the liver glucose 6-phosphatase takes the phosphate off, and glucose goes into the blood.

## Past the branches

Phosphorylase stops four units before a branch. Without help it would eat the outermost ends and then stand still, with two thirds of the tree left. One more enzyme clears the way, the debranching enzyme. It is one long chain with two active sites that do two different things [@nakayama2001; @brewer2019]. @fig:m2-09-debranching shows it at work.

::: mechanism mech:m2-09-debranching (How a branch is cleared)
1. *Stop.* Phosphorylase has cut both chains down to four units from the branch.
2. *Move.* The first active site of the debranching enzyme takes three of the four units of the side chain and joins them to the end of the main chain.
3. *Cut.* One unit is left at the branch, held by a bond to carbon 6. The second active site cuts it off with water. It leaves as free glucose.
4. *Go on.* The chain is straight now, with seven units beyond the old branch point. Phosphorylase starts again.

::: figure fig:m2-09-debranching {fig=m2-09-debranching width=1 alt="Four panels, each with a main chain of hexagons and a branch. One: four units on the branch and four on the main chain beyond the branch point. Two: the three outer units of the branch, orange, move to the end of the main chain. Three: the last unit of the branch, held at carbon 6, leaves as a free hexagon. Four: a straight chain of seven units beyond the old branch point, and phosphorylase at its end."}
One branch is cleared. The orange units move together, and the grey unit leaves as free glucose. The plum shape is phosphorylase. Each hexagon is a glucose unit.
:::
:::

So most units come out as glucose 1-phosphate, and one for each branch as free glucose. By the model of the last section that is one in 13, because each chain hangs on one bond to carbon 6.

## Add with UDP-glucose

Building needs another enzyme and a payment. Glucose 1-phosphate meets UTP, a cousin of ATP with the base uracil. The two phosphates at the end of UTP come off, and what is left is UDP-glucose: a glucose that sits on a good handle. Glycogen synthase takes the glucose from the handle and joins it to a free end of the tree. When a chain is long enough, the branching enzyme cuts off a piece and sets it on a carbon 6 further in, and there are two ends where there was one.

@fig:m2-09-cut-and-add shows the two ways round the same end.

::: figure fig:m2-09-cut-and-add {fig=m2-09-cut-and-add width=1 alt="A chain of hexagons at the top with an orange unit at its free end. On the left phosphorylase takes the unit off with a phosphate, as glucose 1-phosphate, and a double arrow joins this with glucose 6-phosphate below. An arrow leads from glucose 1-phosphate to the right: UTP comes in, two phosphates leave, and UDP-glucose forms. From there glycogen synthase adds the unit to the same end."}
Two enzymes at the same end. Left: phosphorylase cuts with phosphate. Right: glycogen synthase adds from UDP-glucose, and a UTP has been paid.
:::

::: example ex:m2-09-price-of-storing (What does it cost to put a glucose away?)
*Storing.* A free glucose enters the cell and gets a phosphate: 1 ATP. To become UDP-glucose it uses 1 UTP, and one ATP makes this UTP again. Sum: 2 ATP for each glucose unit.

*Taking out.* From a chain, by phosphorylase, a unit earns 3 ATP on the way to pyruvate. The one unit at each branch comes out as free glucose, needs an ATP again, and earns 2. With one such unit in 13 the mean is $(12 \times 3 + 1 \times 2)/13 = 2.9$.

*Compare.* A glucose that is burned at once earns 2 in glycolysis. One that is stored first costs 2 and earns 2.9, which leaves 0.9. Burned to carbon dioxide it earns some 30 ATP, so the store costs about 1 in 30.
:::

With this small fee on one side of the round, both ways can run downhill, each at its time (@prop:m2-09-both-ways-cost).

## Which enzyme builds?

For almost twenty years the answer seemed plain, and it was wrong.

In 1936 Carl and Gerty Cori found glucose 1-phosphate in extracts of muscle [@coricori1936]. Then they saw that the enzyme could be made to run backwards. In 1939, with Gerhard Schmidt, they put glucose 1-phosphate and an extract of muscle in a tube, and a long chain of sugar grew [@cori1939; @nunezvaldes2023]. So the enzyme that cuts was also taken for the enzyme that builds.

::: evidence ev:m2-09-cut-or-build (Does phosphorylase build glycogen in a living muscle?)
*Question.* The tube shows that the enzyme *can* build. Does it do so in the cell?

*Method.* A review of the field tells of three lines of evidence [@katz2022]. First, measure phosphate and glucose 1-phosphate in muscle, and compare with the ratio at equilibrium. Second, look for another enzyme that builds. Third, look at muscle that has no phosphorylase.

*Control.* In people with McArdle disease the muscles lack phosphorylase from birth. The other enzymes of glycogen can be measured in the same samples, to see whether they are normal.

*Result.* In muscle there is so much phosphate that the ratio lies 75 to 100 times away from equilibrium, on the side of cutting. In 1957 Luis Leloir and Carlos Cardini found an enzyme that adds glucose from UDP-glucose [@leloir1957]. And muscle without phosphorylase has not less glycogen but more: often above 800 millimoles for each kilogram, while the enzymes that make and use UDP-glucose are normal.

*Rules out.* That phosphorylase is needed to build. If it were, those muscles would have no glycogen.

*Open.* How the first units of a tree are joined when glycogenin is missing.
:::

Why did the tube mislead? It held much glucose 1-phosphate and little phosphate, and in a cell it is the other way round. A result in a tube tells what an enzyme can do, and the concentrations in the cell tell what it does.

In a cell the two enzymes are switched against each other. The signal that puts a phosphate on phosphorylase and turns it on also puts phosphates on glycogen synthase and turns it down (M1, Chapter 15). So the store is filled or emptied, and seldom both at full speed.

::: check chk:m2-09-no-debrancher
Take a liver cell without the debranching enzyme. After some hours without food, are the outer chains of its glycogen longer or shorter than usual? Can the cell use any of its store?
:::
