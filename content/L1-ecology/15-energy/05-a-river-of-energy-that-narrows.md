---
title: A river of energy that narrows
---

At Silver Springs in Florida a river comes out of the ground. The water is so clear that visitors look down through boats with a glass floor. They see green blades that wave on the bottom, turtles, and bass that stand in the current. In the 1950s Howard T. Odum used the spring as a laboratory. The water leaves the ground at nearly the same temperature all year. So what the river has gained or lost a kilometre downstream is the work of the life in it.

## The books of a spring

Odum measured oxygen upstream and downstream by day and by night. The gain by day gave the production, and the loss by night gave the breathing. Bell jars on the mud gave the breathing of the bacteria. The animals were counted, and their breathing came from animals in jars [@odum1957]. The result is a budget, as a shop has one.

| Kilocalories for each square metre and year | Taken in | Given off as heat | Built |
| --- | --- | --- | --- |
| Plants and algae (P) | 20,810 | 11,977 | 8,833 |
| Animals that eat plants (H) | 3,368 | 1,890 | 1,478 |
| Animals that eat animals (C) | 383 | 316 | 67 |
| Top animal eaters, bass and gars (C) | 21 | 13 | ? |
| Decomposers (D) | 5,060 | 4,600 | 460 |

"Taken in" means caught from light or digested. In each row the last two numbers make up the first. So the bass and gars built 8 by this sum. Odum printed 6, and called the numbers of the top step rough.

Now add the column of heat: $11{,}977 + 1{,}890 + 316 + 13 + 4{,}600 = 18{,}796$. What came in? The plants caught 20,810. Tourists threw bread to the fish, which held 486 more. Together that is 21,296. The rest, $21{,}296 - 18{,}796 = 2{,}500$, floated away down the river as bits of dead plants.

So 88 percent of all energy that entered this community left it as heat, in the same year. The other 12 percent left with the water. By these books nothing stayed behind, and nothing went back to the plants. @fig:l1-15-energy-river draws it.

::: figure fig:l1-15-energy-river {fig=l1-15-energy-river width=1 alt="A pale band of light enters from the left, as wide as 20,810 kilocalories. At the plants more than half of its width bends away upward as red heat, 11,977. The green band that goes on is 8,833 wide. A narrow part of it, 3,368, goes on into the plant eaters, and a large part bends down to the decomposers and to the water that leaves. At the plant eaters 1,890 bends away upward as heat, and a narrow band bends down to the decomposers. The band to the animal eaters, 383, is a thin line, and the band to the top animal eaters, 21, is thinner than a hair and is drawn as a dotted line. At the lower right the decomposers give off 4,600 as heat, and 2,500 floats away with the water."}
The energy of Silver Springs as a river, in kilocalories for each square metre and year [@odum1957]. The widths are to scale down to 383. The last step, 21, would be too thin to print, so it is a dotted line. Red is heat. The 486 of bread and the small flows from the animal eaters to the decomposers are left out.
:::

::: evidence ev:l1-15-silver-springs (Where does the energy of a community end?)
*Question.* What becomes of all the energy that enters the community of Silver Springs in a year?

*Method.* Production and breathing of the whole community came from the oxygen of the river by day and by night. Counts and jars gave the numbers of each step [@odum1957].

*Observation.* The night, when no light makes oxygen, served as the comparison for the day.

*Result.* Of 21,296 kilocalories that came in, 18,796 left as heat and 2,500 floated downstream.

*Rules out.* It rules out that a large part of the energy stays in the community or goes round in it.

*Open.* The breathing of the plants was not measured by itself. It was what remained when all other breathing had been taken away, so the budget had to balance at that place. Odum called the energy flows rough, good to the order of magnitude.
:::

## Why heat does not come back

Could the plants not use the heat again? A warm pond is full of energy, but no plant can build sugar with it. Heat that has spread into water and air at the same temperature drives nothing. Light can drive the work, because it comes from a source that is far hotter than the Earth.

The carbon of the pond is another matter. An atom of carbon in the breath of a bass is as good as any other. A plant can catch it tomorrow. So matter goes round, and Chapter 16, Matter, follows it. Energy passes through.

::: principle prin:l1-15-once-through (Energy passes through once) {scope="all communities that live on light; the heat goes to air, water and space" evidence=ev:l1-15-silver-springs}
The energy that living things take up leaves them as heat, or as dead matter that decomposers turn into heat or that is buried. No living thing builds its body from that heat. A community needs new light each day.
:::

A part can wait for a long time on the way. Wood, peat and coal are energy that has not yet become heat. When you burn coal, you let out light that was caught hundreds of millions of years ago.

## How fast does it fade?

Suppose that the efficiency were the same at each step. Start with plants that build 10,000 kilocalories, and fill in the table line by line. Each number is the one above it times $e$.

| Steps above the plants | $e = 0.05$ | $e = 0.10$ | $e = 0.20$ |
| --- | --- | --- | --- |
| 0 | 10,000 | 10,000 | 10,000 |
| 1 | 500 | 1,000 | 2,000 |
| 2 | 25 | 100 | 400 |
| 3 | 1.25 | 10 | 80 |
| 4 | 0.06 | 1 | ? |

The missing number is 16. Each column shrinks by the same factor again and again. It is the growth of Chapter 6 turned round.

::: proposition prop:l1-15-energy-fades (The energy fades from step to step)
Let the plants of a place build $P_0$ in a year, and let the animals that stand $n$ steps above them build $P_n$. Suppose that each step has the same efficiency $e$, with $0 \le e < 1$, so that $P_n = e\,P_{n-1}$. Then
$$ P_n = e^n P_0, $$ {#eq:l1-15-fades}
and $P_n$ tends to 0 as $n$ grows.

::: proof
For $n = 0$ the formula says $P_0 = P_0$. If it holds for $n - 1$, then $P_n = e\,P_{n-1} = e \cdot e^{n-1} P_0 = e^n P_0$. So it holds for each $n$.

If $e = 0$, then $P_n = 0$ from the first step on. Otherwise write $1/e = 1 + d$ with $d > 0$. Multiplying out the $n$ factors gives $(1+d)^n \ge 1 + nd$. So $e^n \le 1/(1 + nd)$, and this gets as close to 0 as you like when $n$ is large enough.
:::
:::

Mind the count. The plants stand on trophic level 1 and 0 steps above themselves. An animal on level 3 is two steps above the plants, so $n = 2$.

Two checks at the edge. For $e = 1$ nothing would fade, and each step would build as much as the one below it. That would need animals that give off no heat. For $n = 0$ you are back at the plants.

The box is about the model and not about ponds. In Silver Springs the three efficiencies were 0.167, 0.045 and 0.090. With $e = 0.10$ the model gives $8{,}833 \times 0.10^3 = 8.8$ kilocalories for the top step, where Odum found 6. That is close, and partly by luck.

The proposition says that a chain must end, but not after how many steps. Real chains usually have three to five levels. @sec:why-big-fierce-animals-are-rare asks whether the thin supply is the reason.

::: simulation sim:l1-15-foodchain (The books of a food chain) {sim=foodchain}
The program `foodchain` follows energy from plants up three steps of eaters on one square metre. The numbers are made up. The plants build 20,000 kJ into their bodies in a year. Of what a step loses, one tenth is built into the next step. Three tenths are given off as heat by the eaters, and the rest is dead matter for the decomposers. The program goes day by day from bare ground and writes its books to `sims/L1/foodchain/out/`. In year 100 the four steps build 20,000, 2,000, 200 and 20 kJ. So with the efficiency $e = 0.1$, step $n$ builds $e^{n-1}$ of what the plants build. The program calls the plants step 1, while the proposition counts the steps above the plants, so its $n$ is one less. In 100 years the plants build 2,000,000 kJ. The eaters give off 658,500 kJ of it as heat, and the decomposers 1,278,680 kJ. In dead matter there are 40,020 kJ and in living bodies 22,800 kJ. The four parts add up to all that the plants built.

*What it leaves out.* Each step eats only the step below it, and nobody eats the decomposers. The efficiency is the same on each day, and there are no seasons. The eaters do not change how fast their food is lost, so they can never eat it all.

*What to change.* In the folder `sims`, run `go run ./L1/foodchain -efficiency 0.2`. Step 4 now builds 160 kJ, eight times as much. Then add `-life 3,60,365,1825 -made 5000`, for tiny plants of open water that live for 3 days. Before you look, say which step holds the most energy, and which step builds the most.
:::

::: check chk:l1-15-fade-table
Plants build 6,000 kilocalories for each square metre and year, and the efficiency is 0.10. How much do animals on trophic level 4 build?
:::

::: check chk:l1-15-does-it-return
A pupil draws an arrow from the decomposers back to the plants and writes "energy" on it. What should stand on this arrow?
:::

## Your own plate

::: lab lab:l1-15-a-chain-on-your-plate (A chain on your plate) {kind=data data=land-of-foods minutes=45}
*Question.* How much land and how much light stand behind one meal?

*Your prediction.* Which part of your last hot meal needed the most land? Write it down with a guess in square metres.

*Work.* Use the table below. It has the mean land behind foods from farms of the whole world, about the year 2010 [@poore2018; @owidland2026]. "For one year" belongs to each number: 2 square metres for one year are the same as 4 square metres for half a year.

1. List the main foods of the meal with their masses before cooking.
2. Work out the kilocalories of each food from the second column.
3. Work out the land for each food: its kilocalories, divided by 1,000, times the third column.
4. Work out the light on this land. Near Cần Thơ a square metre receives 1.6 million kilocalories in a year. Use the value of your own place if you can find it [@nasapower2026b].
5. Divide the kilocalories of the meal by those of the light.
6. Swap one food for another with the same kilocalories. What changes most?

*What could be wrong.* A mean hides large differences between farms. The land behind beef holds much dry pasture on which no rice could grow. Food also gives protein and vitamins, and the table counts none of them. So the result is a count of land and light, and not a judgement on what anybody eats.
:::

| Food | Kilocalories in a kilogram | Square metres for one year, for 1,000 kilocalories |
| --- | --- | --- |
| Rice | 3,690 | 0.76 |
| Potatoes | 730 | 1.20 |
| Tofu | 2,710 | 1.30 |
| Eggs | 1,440 | 4.4 |
| Fish from ponds | 1,790 | 4.7 |
| Chicken | 1,850 | 6.6 |
| Pork | 2,390 | 7.3 |
| Beef from beef herds | 2,730 | 119 |

::: example ex:l1-15-one-plate (One plate, worked out)
A plate holds 150 grams of dry rice and 100 grams of pork.

*Rice.* It has $0.150 \times 3690 = 554$ kilocalories, and the land is $0.554 \times 0.76 = 0.42$ square metres for one year.

*Pork.* It has $0.100 \times 2390 = 239$ kilocalories, and the land is $0.239 \times 7.3 = 1.7$ square metres for one year.

*Together.* The plate has 793 kilocalories and stands on 2.2 square metres for one year. The light on that land is $2.2 \times 1.6 = 3.5$ million kilocalories. About 1 part in 4,400 is on the plate.

*Pattern.* The pork gives 30 percent of the kilocalories and takes 80 percent of the land. The pig stands one step above the maize that it eats.
:::
