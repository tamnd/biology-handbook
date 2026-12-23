---
title: The powers of ten
---

Biology runs across an enormous range of sizes. A protein is a few nanometres; a cell is a few micrometres; you are a couple of metres; the living skin of the Earth is thousands of kilometres around. To write such numbers as strings of zeros is to invite mistakes: is 30000000000000 thirty trillion or three hundred trillion? You cannot tell at a glance, and neither can the person who copies it. Scientific notation cures this. Every number is written as a single digit or two in front of a point, times a power of ten.

$$ \text{number} = a \times 10^{n}, \qquad 1 \le a < 10. $$

The part $a$ is the coefficient; it carries the digits you believe. The power $10^{n}$ carries the size: $n$ is the order of magnitude, the number of tens multiplied together. So thirty trillion is $3 \times 10^{13}$: the $3$ is the one digit we trust, and the $10^{13}$ says it is thirteen tens up from one. A protein \qty{5}{nm} across is $5 \times 10^{-9}$ metres; the minus sign says thirteen, no, nine steps *down* from one. You met this ladder of powers as the [[order-of-magnitude]] in Chapter 1; scientific notation is just the way to write a number so that its order of magnitude is the thing you see first. @fig:f1-02-powers-line sets some sizes of biology on the ladder.

::: figure fig:f1-02-powers-line {fig=f1-02-powers-line width=0.95 alt="A vertical ladder of powers of ten from ten to the minus nine metres at the bottom to ten to the ninth at the top, each rung a power of ten. Marks on it: a protein at about ten to the minus eight metres, a bacterium near ten to the minus six, a human cell near ten to the minus five, an ant near ten to the minus three, a person near ten to the zeroth, a blue whale near ten to the first, and a forest near ten to the third. The prefixes nano, micro, milli, kilo, mega and giga are named beside their powers."}
The sizes of biology on the ladder of powers of ten. Each rung is ten times the one below. A thing's place on the ladder is its order of magnitude; scientific notation writes that place as the exponent.
:::

The powers of ten also have names, the prefixes, which stand in front of a unit to move it up or down the ladder. Biology uses this handful most:

| Prefix | Symbol | Factor |
| --- | --- | --- |
| nano | n | $10^{-9}$ |
| micro | $\mu$ | $10^{-6}$ |
| milli | m | $10^{-3}$ |
| kilo | k | $10^{3}$ |
| mega | M | $10^{6}$ |
| giga | G | $10^{9}$ |
| tera | T | $10^{12}$ |

A prefix is just a power of ten wearing a name. A nanometre is $10^{-9}$ metres, a micrometre is $10^{-6}$ metres, a kilogram is $10^{3}$ grams. So the width of a cell, \qty{10}{\micro m}, is $10 \times 10^{-6} = 10^{-5}$ metres, and you can move between the prefix form and the power form freely. Choose the prefix that makes the coefficient a small, friendly number: a bacterium is better called \qty{1}{\micro m} than \qty{0.000001}{m} or \qty{1000}{nm}.

::: example ex:f1-02-write-in-powers (From zeros to powers and back)
Thirty trillion is a 3 followed by thirteen zeros:
$$ 30\,000\,000\,000\,000 = 3 \times 10^{13}. $$
Count the places from just after the 3 to the end: thirteen. Going the other way, a ribosome about \qty{20}{nm} across is
$$ 20 \times 10^{-9}\ \mathrm{m} = 2 \times 10^{-8}\ \mathrm{m}, $$
one digit in front of the point and the size in the exponent. The coefficient 2 holds what we claim to know; the $10^{-8}$ holds how small it is.
:::

Written this way, a number wears its size on its sleeve, and two numbers are easy to compare: you look first at the exponents, which tell you the orders of magnitude apart, and only then at the coefficients. It also makes the next question sharp. The size lives in the exponent; the claim to knowledge lives in the coefficient. So the real question of honesty is: how many digits does the coefficient deserve? @fig:f1-02-anatomy-of-a-number takes a number apart to show the two jobs, and @sec:how-many-digits-are-real answers the question.

::: figure fig:f1-02-anatomy-of-a-number {fig=f1-02-anatomy-of-a-number width=0.75 alt="The number three times ten to the thirteenth drawn large and taken apart by two braces. A brace under the 3 is labelled the coefficient: the digits we trust. A brace under the ten to the thirteenth is labelled the power of ten: how large the number is, its order of magnitude. An arrow points to the exponent 13 and names it the order of magnitude."}
A number in scientific notation does two jobs with two parts. The coefficient carries the trusted digits; the power of ten carries the size. Honesty is a question about the coefficient alone.
:::

::: check chk:f1-02-to-powers
Write each of these in scientific notation, with one digit before the point: the 37.2 trillion cells of the 2013 count; a cell membrane \qty{4}{nm} thick; the \qty{5}{L} of blood in a body, in cubic metres.
:::

::: check chk:f1-02-which-prefix
A bacterium is $2 \times 10^{-6}$ metres long. Which prefix makes its length a small whole number, and what is the length with that prefix?
:::
