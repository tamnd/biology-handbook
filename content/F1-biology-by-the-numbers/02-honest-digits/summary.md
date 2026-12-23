---
title: Summary
---

- A measured quantity is a number times a unit (@sec:a-number-needs-a-unit). A bare number says nothing until a unit says what one of the thing is. Science fixes the units as the SI, built on the metre, kilogram, second, mole and kelvin [@bipm2019]. Carrying the units through a calculation is the cheapest check of it (@ex:f1-02-density-of-a-cell).
- Scientific notation writes a number as $a \times 10^{n}$, with the coefficient $a$ between 1 and 10 (@sec:the-powers-of-ten). The exponent $n$ is the [[order-of-magnitude>]] and carries the size; the coefficient carries the digits you trust. The prefixes from nano to tera are powers of ten wearing names.
- The [[significant-figures]] of a number are the digits it has earned: the certain ones plus one estimated final digit (@def:f1-02-significant-figures). Leading zeros do not count. A plain 300 claims one figure; $\qty{3.00e2}{}$ claims three. In a calculation, the weakest input sets the figures of the answer (@ex:f1-02-round-the-product).
- False precision is writing more figures than the method supports. The 2013 count of 37.2 trillion human cells is false precision; the 2016 count of about 30 trillion, $3 \times 10^{13}$, is honest, because the count rests on the red cells and is good only to about one figure (@sec:how-many-digits-are-real).
- An [[honest-range]] gives a low and a high in place of an over-exact point (@def:f1-02-honest-range). The cells of a body number about $3 \times 10^{13}$, honestly between $2 \times 10^{13}$ and $4 \times 10^{13}$ (@ev:f1-02-how-many-cells). A rough estimate from body mass lands at $7 \times 10^{13}$, the same order of magnitude, which fixes the power of ten but not the digits (@est:f1-02-cells-from-mass).
- To measure something too small for your tool, measure many together and divide (@lab:f1-02-page-thickness). The spread of a few tries tells you how many digits to keep and gives the range.
- How many digits a number deserves tends to fall as the thing grows and the measurement grows more indirect (@sec:honest-digits-across-scales). A molecule's mass runs to many figures, a cell's size to about two, a body's cell count to one, and the living mass of the Earth only to a factor of two [@baron2018].

@fig:f1-02-summary puts the chapter on one number.

::: figure fig:f1-02-summary {fig=f1-02-summary width=0.9 alt="The cell count written as an honest number and taken apart by call-outs. The number reads 3 times ten to the thirteenth cells, with a range of 2 to 4 times ten to the thirteenth below it. Four call-outs name the parts: the word cells is the unit; the 3 is the coefficient, one significant figure; the ten to the thirteenth is the power of ten, the order of magnitude; the bracket from 2 to 4 is the honest range. A crossed-out 37.2 trillion beside it is labelled false precision."}
The chapter on one number. An honest number carries a unit, a coefficient of only the trusted digits, a power of ten for its size, and a range for what is left over. The crossed-out 37.2 trillion shows the error to avoid.
:::

## New terms

| New term | Section |
| --- | --- |
| significant figures | @sec:how-many-digits-are-real |
| honest range | @sec:a-range-not-a-point |

## Symbols

| Symbol | Meaning | Unit | Section |
| --- | --- | --- | --- |
| $a$ | the coefficient of a number in scientific notation, $1 \le a < 10$ | 1 | @sec:the-powers-of-ten |
| $n$ | the exponent, the order of magnitude | 1 | @sec:the-powers-of-ten |
| $N$ | a count of things, such as the cells in a body | 1 | @sec:a-range-not-a-point |

## Recall

Close the book and answer on paper. The last two questions go back to school and to the previous chapter.

::: check chk:f1-02-recall
1. Why must a measured number carry a unit? Give one quantity whose value changes with the unit, in two unit forms.
2. Write 37.2 trillion and \qty{4}{nm} in scientific notation.
3. What are the significant figures of a number, and how do you tell how many a measurement has earned?
4. Why is 30 trillion a more honest count of the body's cells than 37.2 trillion?
5. What is an honest range, and why is it a stronger statement than a bare point?
6. You must measure the thickness of one sheet of paper with a millimetre ruler. How do you do it, and how do you get the range?
7. Why does the living mass of the whole Earth get fewer significant figures than the mass of a single molecule?
8. In a calculation, which input sets the number of significant figures of the answer? (This chapter.)
9. How many metres are in a kilometre, and how many micrometres in a millimetre? (School mathematics.)
10. What is an order of magnitude, and how many orders of magnitude separate a bacterium at \qty{1}{\micro m} from a person at \qty{1}{m}? (Volume F1, Chapter 1.)
:::
