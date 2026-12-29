---
title: One tenth, again and again
---

On a kitchen shelf there is a bottle of dark syrup. One spoon in a glass of water is still red. A spoon of that in a second glass is pink, and a spoon of the second in a third you can hardly see. You have made the syrup weaker in equal steps, and you know at each step by how much.

Microbiologists do this with cells. The aim is not a weaker drink but a number that a person can count.

## Why dilute at all?

One cell is too small to see. Let it sit on jelly with food and it divides, its daughters divide, and after a day or two a round spot stands there, a *colony* of many millions of cells. You can count colonies with a pen. So let the cells count themselves up, one spot for each cell that landed.

That works only if the spots stand apart. A millilitre of yoghurt with ten million living cells would cover the plate with a lawn, and a lawn has no number. So you first make the sample thinner by a known factor, until a plate gets some dozens of cells.

::: definition def:b1-07-serial-dilution (Serial dilution) {lean="none: a way of working in the laboratory"}
A **serial dilution** is a row of dilutions in which each is made from the one before by the same factor, often ten. After $n$ steps of one part in ten the sample is thinner by the factor $10^n$.
:::

@fig:b1-07-dilution-strip shows the row for our cup.

::: mechanism mech:b1-07-dilution (From the cup to the colonies)
1. One millilitre of the cup goes into a tube with nine millilitres of clean water. After mixing, the tube holds a tenth of the cells in each millilitre. It is the tube $10^{-1}$.
2. One millilitre of this tube goes into the next nine millilitres, and so on. Each tube is ten times thinner than the one before: $10^{-2}$, $10^{-3}$.
3. A tenth of a millilitre of each tube is spread over a plate of its own. The plate is a jelly with food.
4. After some days in the same place, each cell that landed and could grow has become a colony. You look for the plate that you can count, and work back.

::: figure fig:b1-07-dilution-strip {fig=b1-07-dilution-strip width=1 panels=4 alt="Four panels. Panel a: a cup and a first tube, with an arrow marked 1 millilitre into 9 millilitres. Panel b: three tubes in a row marked one tenth, one hundredth and one thousandth, each paler than the one before, with arrows between them. Panel c: from each tube an arrow marked 0.1 millilitres goes down to an empty round plate. Panel d: the three plates after some days: 40 colonies on the first, 4 on the second and none on the third."}
The serial dilution of our made-up cup, step by step. (a) The first tenth. (b) A tenth of a tenth, and again. (c) A tenth of a millilitre of each tube on a plate. (d) After some days: 40 colonies, 4 colonies and none. The colonies are drawn larger than they would be on plates of this size.
:::
:::

Why a new pipette tip for each step? A drop that clings to the old tip carries cells from the thick tube into the thin one. In the last tubes, a few stowaways can outnumber the cells that belong there.

## Working back to the cup

The way back is one division. The plate got a known part of a millilitre of the cup, and you ask how many cells a whole millilitre would have given.

::: example ex:b1-07-colonies-to-cup (From 40 colonies to the cup)
*What the plate got.* It got \qty{0.1}{mL} of the tube $10^{-1}$. That holds as many cells as $0.1 \times 0.1 = 0.01$ millilitres of the cup.

*The way back.* If 0.01 millilitres give 40 colonies, a millilitre gives
$$ \frac{40}{0.1 \times 0.1} = 4000. $$

*A check with the next plate.* The tube $10^{-2}$ gave 4 colonies. That makes $4/(0.1 \times 0.01) = 4000$ again. Do not expect such a match in real life. The next section shows how far off 4 colonies can be by luck.
:::

So our third answer is 4,000 in each millilitre. The first was 1,200,000. The same gap as in Razumov's pond has opened in our cup, by a factor of $1\,200\,000/4000 = 300$.

::: definition def:b1-07-viable-count (Viable count) {lean="none: a term of the laboratory"}
A **viable count** is a count of the cells of a sample that can multiply under the conditions of the test. The usual one is the *plate count*: spread a known volume, let it grow, count the colonies.
:::

The words "under the conditions of the test" carry the weight. A plate has one kind of food, one temperature, one amount of air and one waiting time. The cup held thousands of kinds of cells, each with its own needs. Section 5 comes back to this.

## One colony, one cell?

A colony tells you that something started it. It does not tell you how many cells that something had. Look at @fig:b1-07-colony-origins. A single rod gives one colony. A chain of four that landed together gives one colony too, and so does a clump of twelve on a grain of mud. A dead cell gives none.

::: figure fig:b1-07-colony-origins {fig=b1-07-colony-origins width=1 alt="Five columns with an upper and a lower picture each. Upper row, what lands: one rod; a chain of four rods; a clump of many rods on a grain; a torn dead rod; a whole rod that does not divide here. Lower row, what you see after some days: one colony, one colony, one colony, nothing, nothing. The words under the pictures count 1, 4, 12, 1 and 1 cells in the upper row and 1, 1, 1, 0 and 0 colonies in the lower row."}
What lands on a plate, and what you see later. Nineteen cells landed and three colonies grew. The cells are drawn far too large beside the colonies.
:::

So an honest report does not say "cells". It says colony-forming units, or CFU for short.

::: definition def:b1-07-colony-forming-unit (Colony-forming unit) {lean="none: a term of the laboratory"}
A **colony-forming unit** (CFU) is whatever started one colony: a cell, a pair, a chain or a clump. A plate count is given in CFU for each millilitre or gram.
:::

*Streptococcus thermophilus*, one of the two bacteria of yoghurt, grows in chains. Shake a sample hard and some chains break. The number of cells is what it was, and the CFU have gone up. Whoever compares two yoghurts must shake both in the same way.

::: example ex:b1-07-chains-of-four (Which count is wrong?)
Two students count one culture of a bacterium that grows in chains, with made-up numbers. An finds 8,000,000 cells in a millilitre under the microscope. Ben finds 2,000,000 CFU. An says that three of four cells are dead. Is that right?

*What fits.* Dead cells would explain the ratio of 4. So would chains of four living cells on average, with no dead cell at all.

*What tells the two apart.* Look at the cells on the grid again and count chains. If there are about 2,000,000 chains in a millilitre, no dead cells are needed. Or stain with the two dyes, and see whether three of four are red.

*The verdict.* Neither count is wrong. They count different things.
:::

::: check chk:b1-07-back-to-the-milk
A plate got \qty{0.1}{mL} of the tube $10^{-5}$ and shows 62 colonies. How many CFU are in a millilitre of the sample?
:::

::: check chk:b1-07-forgot-to-shake
Someone forgets to mix the first tube and takes the next millilitre from the top, where few cells are. What happens to the result, and can the last plate show it?
:::

Four plates from the same tube, spread with the same care, will not show the same number. Is that bad work, or something else?
