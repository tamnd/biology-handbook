# balance

The simulation of M2, Chapter 4. Ten steps take glucose to pyruvate. Does each step keep its atoms and its charge? What is the net equation, and which totals does no step change?

## The model

The ten steps are a matrix of whole numbers. It has 18 rows, one for each substance, and 10 columns, one for each step. A number is -1 when the step uses the substance, +1 when it makes it and 0 when it does neither. A second table holds the atoms of C, H, N, O, P and S and the charge of each substance. A step balances when its column, multiplied by the second table, gives zero seven times.

**The net equation.** No substance between glucose and pyruvate may pile up. This condition gives nine equations for the ten steps, and the program solves them with fractions. Aldolase cuts the sugar into two halves, so the steps 6 to 10 run twice. The program does not know this before: it finds the numbers 1 1 1 1 1 2 2 2 2 2 in the matrix.

**The totals that stay.** Take a row of weights that sends each column of the matrix to zero. Then the weighted total of the amounts does not change, whatever the rates are. The program looks for all such rows with whole positive weights that are as short as they can be. It starts with each substance on its own and joins two sums when one step raises the one and lowers the other.

The formulas and charges are those of Rhea at pH 7.3 (release read on 29 December 2026), and each step has its RHEA number. Rhea gives one number to a reaction in both directions, and it writes the steps 5, 7, 8 and 10 the other way round. It has two entries for glucose 6-phosphate, one of them for the alpha form of the ring. Their atoms are the same, so the table has one row. The data set `data/M2/glycolysis-balance` of the chapter holds the same table.

There is no chance and no rounding in the program.

## Run

```sh
cd sims
go run ./M2/balance -out M2/balance/out
```

Flags: `-forget` (0) leaves the proton out of step 1, 3, 6 or 10; `-all` prints all totals that stay; `-out` is the folder for the files. The program always prints its tables.

## Output

- `substances.csv`: the formula, the atoms and the charge of each substance, and its number in the net equation.
- `matrix.csv`: the 18 rows and 10 columns.
- `steps.csv`: the RHEA number, the enzyme and the equation of each step, and how often it runs for one glucose.
- `checks.csv`: the atoms and the charge of each step. One number says that both sides agree; `24/23` says 24 on the left and 23 on the right.
- `totals.csv`: the totals that no step changes, with the meaning of four of them.
- `summary.json`: the main results.

All ten steps balance. The net equation is

    glucose + 2 ADP + 2 phosphate + 2 NAD -> 2 ATP + 2 H+ + 2 NADH + 2 H2O + 2 pyruvate

It has 68 C, 90 H, 24 N, 62 O, 10 P and the charge -12 on each side. Eight totals are independent. With positive weights there are 21 totals that cannot be made shorter. Four have a plain meaning: ATP + ADP, NAD + NADH, phosphate + NADH, and the chains of three carbons.

## Tests

- Each step balances each element and the charge. Step 1 is also counted by hand.
- The check sees a fault that is made on purpose. Without the proton of step 1, 3, 6 or 10, this step is off by one hydrogen and one unit of charge, and the nine others stay right.
- The net equation of the textbooks comes out of the matrix, with 1 for the steps 1 to 5 and 2 for the steps 6 to 10.
- No step changes any of the totals. They span all rows of weights that the matrix sends to zero: 18 substances minus the rank 10 makes 8. The count of each element and of the charge is a sum of them.
- The ten steps run 10,000 times with other rates, forwards and backwards, and no total moves.

## Things to change

- Run `-forget 6`. The program stops and names the element and the charge that do not agree.
- Run `-all` and choose one of the long totals. Follow it by hand through the ten steps.
- In the table `glycolysis`, let the last step end with lactate: add the row lactate, C3H5O3 with the charge -1, and the step pyruvate + NADH + H+ -> lactate + NAD. Then say what the net equation becomes before you run it. (Set `between` to true for pyruvate.)

## What the model leaves out

The matrix says what may happen and not how fast. It has no enzymes, no free energy and no amounts. The totals stay only while these ten steps are the only reactions. In a living cell other reactions use ATP and NADH. Each substance has one formula, the main form at pH 7.3, although a real solution holds several forms with one proton more or less. Magnesium ions, which most of the ATP in a cell holds, are not in the table.
