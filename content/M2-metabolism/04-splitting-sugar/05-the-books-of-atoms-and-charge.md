---
title: The books of atoms and charge
---

A shop has a book with a line for each kind of goods. Each evening the owner writes what came in with a plus and what went out with a minus. If the book does not agree with the shelf, there is a mistake. A pathway can have such a book too. It finds errors that the eye does not see. And it shows what a cell can never change by running its reactions faster or slower.

## A table of three steps

Take the first three steps. Give each substance a row and each step a column. Write $-1$ when a step uses one molecule of the substance, $+1$ when it makes one, and 0 when it does not touch it.

| Substance | Step 1 | Step 2 | Step 3 |
| --- | --- | --- | --- |
| glucose | −1 | 0 | 0 |
| glucose 6-phosphate | +1 | −1 | 0 |
| fructose 6-phosphate | 0 | +1 | −1 |
| fructose 1,6-bisphosphate | 0 | 0 | +1 |
| ATP | −1 | 0 | −1 |
| ADP | +1 | 0 | +1 |
| $\mathrm{H^+}$ | +1 | 0 | +1 |

A column is a reaction. A row is the life of a substance: glucose 6-phosphate is made in step 1 and used in step 2.

::: definition def:m2-04-matrix (Stoichiometric matrix) {lean="none: the name of a table; the statement that uses it stands below"}
A **stoichiometric matrix** is a table with a row for each substance and a column for each reaction. The number $N_{ij}$ in row $i$ and column $j$ says how many molecules of substance $i$ are made when reaction $j$ runs once. It is negative when they are used.
:::

## The test

Now check step 1 for phosphorus. Glucose 6-phosphate has one atom of it, ATP has three and ADP has two. Multiply each number of the column by the atoms, and add:

$$(-1) \times 0 + (+1) \times 1 + (-1) \times 3 + (+1) \times 2 + (+1) \times 0 = 0.$$

The sum is zero, so no phosphorus is made or lost. You can do the same with carbon, with hydrogen and with charge. The numbers of atoms are called *weights* here.

*The charge of step 1.* The charges are 0, $-2$, $-4$, $-3$ and $+1$ for glucose, glucose 6-phosphate, ATP, ADP and a proton. The sum is $-2 + 4 - 3 + 1 = 0$. Leave out the proton, and it is $-1$: the book has found a mistake. Many books leave the proton out on purpose. In this chapter we write it.

## What stays, whatever the enzymes do

The weights need not be atoms. Take the weight 1 for ATP and 1 for ADP, and 0 for all else. In step 1 the sum is $-1 + 1 = 0$. In step 2 it is 0, and in step 3 again $-1 + 1 = 0$. The next statement says that this is enough for the total to stay.

::: proposition prop:m2-04-totals-that-stay (Totals that stay)
Let substances $i = 1, \dots, m$ have the amounts $n_i(t)$, and let these amounts change only by the reactions $j = 1, \dots, r$ of a stoichiometric matrix with entries $N_{ij}$. Let $w_1, \dots, w_m$ be weights with
$$\sum_{i} w_i N_{ij} = 0 \quad \text{for each reaction } j.$$
Then the total $W(t) = \sum_i w_i\, n_i(t)$ is the same at all times, whatever the rates of the reactions are.
:::

In words: weights that make each column add up to zero belong to something that the pathway cannot change.

::: proof
Let $x_j(t)$ say how often reaction $j$ has run from the start until time $t$, forward runs minus backward runs, in moles. One run of reaction $j$ changes the amount of substance $i$ by $N_{ij}$. Nothing else changes it, so
$$n_i(t) = n_i(0) + \sum_j N_{ij}\, x_j(t).$$
Multiply by $w_i$ and add over all substances:
$$W(t) = \sum_i w_i\, n_i(0) + \sum_i \sum_j w_i N_{ij}\, x_j(t) = W(0) + \sum_j \Big( \sum_i w_i N_{ij} \Big) x_j(t).$$
In the second step only the order of adding has changed. Each bracket is zero by assumption. So $W(t) = W(0)$, and it does not matter how fast each reaction ran, or in which direction.
:::

The statement needs a closed account: nothing crosses the membrane, and no other reaction touches the substances. In a living cell you must ask each time whether that holds.

## All ten steps

@fig:m2-04-matrix shows the whole book: 18 substances and ten steps. The numbers come from two public databases, Rhea for the reactions [@bansal2022] and ChEBI for the formulas and charges [@malik2026]. All ten columns pass the test for carbon, hydrogen, nitrogen, oxygen, phosphorus, sulfur and charge.

::: figure fig:m2-04-matrix {fig=m2-04-matrix width=0.95 alt="A table with 18 rows, the substances, and ten columns, the steps. A filled round means that a step makes one molecule, an open round that it uses one. From glucose to pyruvate the rounds form a staircase from the upper left to the lower right. Below it are ATP, ADP, phosphate, NAD, NADH, proton and water. The rows of ATP and ADP mirror each other, and so do those of NAD and NADH."}
The stoichiometric matrix of glycolysis. A filled round is $+1$, an open round is $-1$, and an empty field is 0. The staircase is the path: what one step makes, the next one uses. Look at the pairs of rows that mirror each other.
:::

ATP goes up where ADP goes down, and NAD goes down where NADH goes up. Each pair is a total that stays. So this path by itself can only shift NAD into NADH. A cell with little NAD will run out of it, and this follows from counting, before you know a single rate.

::: example ex:m2-04-how-often (How often must each step run?)
We want all substances between glucose and pyruvate to come out even: what is made is used. Step 1 runs once.

*Row by row.* Glucose 6-phosphate is even when step 2 runs once. In the same way steps 3 and 4 run once. Dihydroxyacetone phosphate is made once in step 4, so step 5 runs once. Glyceraldehyde 3-phosphate is now made once in step 4 and once in step 5. So step 6 must run $1 + 1 = 2$ times, and then steps 7 to 10 run twice as well.

*ATP.* $-1 - 1 + 2 + 2 = 2$.

Nobody told the matrix that the chain is cut in the middle. The "twice" came out of the rows.
:::

::: simulation sim:m2-04-balance (Ten steps that keep their atoms) {sim=balance}
The program `balance` writes the ten steps of glycolysis as a matrix of whole numbers, with 18 substances and 10 columns. It multiplies the matrix by a table of the elements and the charge, with the formulas of the database Rhea at pH 7.3. All ten steps balance. Then it asks how often each step must run so that nothing piles up between glucose and pyruvate. The matrix answers 1 for the steps 1 to 5 and 2 for the steps 6 to 10, because aldolase cuts the sugar in two. The net equation comes out as well: one glucose, 2 ADP, 2 phosphate and 2 NAD become 2 pyruvate, 2 ATP, 2 NADH, 2 H⁺ and 2 water. The program also finds the totals that no step changes, such as ATP plus ADP and NAD plus NADH. It writes its tables to `sims/M2/balance/out/`.

*What it leaves out.* The matrix says what can happen and not how fast. It has no enzymes, no free energy and no amounts. The totals stay only while these ten steps are the only reactions, and a living cell has many others. Each substance has one formula, although a real solution holds forms with one proton more or less.

*What to change.* In the folder `sims`, run `go run ./M2/balance -forget 6`. Step 6 now lacks its proton. The program finds 32 hydrogen atoms on the left and 31 on the right, and a charge of $-5$ against $-6$, and it stops. Then run it with `-all`. It prints all 21 totals that cannot be made shorter. Choose a long one and follow it by hand through the ten steps.
:::

## Check the database yourself

::: lab lab:m2-04-ten-steps-in-rhea (Do the ten steps balance?) {kind=data data=glycolysis-balance minutes=45}
*Question.* Does each of the ten reactions of glycolysis balance for atoms and charge, as a public database writes them?

*Your prediction.* In which steps do you expect a proton on one side?

*Safety.* You need paper, a pencil and a computer. Nothing here is dangerous.

*What to take.* The table `steps.csv` of the data set gives the Rhea number for each step, such as RHEA:17825 for step 1. The table `compounds.csv` gives the formula and the charge of each substance at pH 7.3.

*Steps.*

1. Open the page of Rhea and type the number of step 1. Write the equation down.
2. Rhea does not always write a reaction in the direction of the cell. Turn it round if you must.
3. Fill in a table with a line for each substance: C, H, O, P, and charge. Add up each side, and compare.
4. Do the same with steps 6, 9 and 10.
5. Now use the file. Write a formula in a spreadsheet, or a short program, that does the sum for all ten steps.

| Step 6 | C | H | O | P | Charge |
| --- | --- | --- | --- | --- | --- |
| glyceraldehyde 3-phosphate | 3 | 5 | 6 | 1 | −2 |
| phosphate | 0 | 1 | 4 | 1 | −2 |
| 1,3-bisphosphoglycerate | 3 | 4 | 10 | 2 | −4 |

*From counts to an answer.* In step 6 the left has two hydrogen atoms more, and the charges are equal. NAD takes one hydrogen with two electrons, and one proton goes free. With them, both sides agree.

*What could be wrong.* A formula depends on the pH. The database chooses one form for each substance and writes the protons to fit.

*Cleaning.* Close the file.

*What next.* Test a step of Chapter 6, The citric acid cycle, in the same way.
:::

The book says what can happen and what cannot. It does not say in which direction a step runs, or how fast. For that we need the amounts in a real cell.

::: check chk:m2-04-missing-row
Someone writes step 9 as "2-phosphoglycerate gives phosphoenolpyruvate" and forgets the water. Which atoms does the test show to be missing? Does the charge show it?
:::
