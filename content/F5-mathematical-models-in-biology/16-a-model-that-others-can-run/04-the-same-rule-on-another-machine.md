---
title: The same rule on another machine
---

In a flask lives a cyanobacterium, one of the tiny green cells that can colour a pond, and it makes a compound that nobody has seen before. To find the shape of the molecule, chemists calculate how each possible shape would answer in a magnetic field, and compare it with the measurement. The calculation ends with a small program that collects the results from many files. In 2019 Jayanti Bhandari Neupane and co-workers gave the same files to the same program on four computers [@bhandari2019].

::: evidence ev:f5-16-four-computers (Do the same files give the same numbers everywhere?)
*Question.* Does a published program give the same result on different computers?

*Method.* The team ran one program, with one set of input files for the same molecule, on two versions of the Mac system, on Windows and on Linux. The result is a list of numbers, one for each carbon atom, in parts per million [@bhandari2019].

*Control.* Nothing but the computer changed. The files and the lines of the program were the same.

*Result.* For the first carbon atom two computers gave 173.2, one gave 172.7 and one 172.4. Then the team added a line that puts the files in a fixed order, and a test that the files belong together. After this all systems gave the same numbers.

*Rules out.* The chemistry was not the reason, and neither was rounding. The program asks the computer for a list of files, and it takes for granted that the list is sorted. Some systems sort it and some do not. So the program paired the wrong files, and it did not complain.

*Open.* How many published results were touched by this, the paper does not count. The team's own conclusion about its molecule did not change.
:::

Half a unit in 173 looks like nothing. But for such molecules a small difference can decide which of two shapes you believe in. The program had an assumption that nobody had written down: *the files come in order*. The machines that run rates of change have two assumptions of this kind that you should know.

## The step is part of the model

A rate of change says how fast the plant grows *now*. A computer that goes forward in time has to take steps, and during a step it must assume something about the rate. The simplest rule keeps the rate of the start for the whole step. You take such *straight steps* when you fill a table by hand.

Take the sunflower at 8.92 centimetres with 0.834 centimetres per day. A straight step of 7 days gives $8.92 + 7 \times 0.834 = 14.76$. The true curve has 17.00 on day 7, because the plant grows faster and faster during the week, and the straight step does not notice. @fig:f5-16-step-size shows the whole summer.

::: figure fig:f5-16-step-size {fig=f5-16-step-size width=1 alt="Two panels. a, height in centimetres from 0 to 280 against days from 0 to 84. The solid line is the exact curve. A dashed line with corners, straight steps of 7 days, runs far below it from day 14 to day 63, and comes near it at day 84. A dotted line, straight steps of 1 day, runs a little below the solid line. A small frame lies round day 28. b, the inside of this frame, from day 26 to day 30: on day 28 the solid line is at 90, the dotted line at 85 and the dashed line at 61."}
One rule, one set of numbers, three ways to run it. (a) The whole summer. (b) The inside of the small frame, larger. No line has a wrong parameter.
:::

| Way to go forward | Step, days | Height on day 28, cm |
| --- | --- | --- |
| straight steps | 7 | 61.45 |
| straight steps | 1 | 84.86 |
| straight steps | 0.1 | 89.52 |
| straight steps | 0.01 | 90.00 |
| a rule that looks four times in each step | 7 | 89.97 |
| a rule that looks four times in each step | 1 | 90.06 |
| the closed formula | none | 90.06 |

: The same sunflower with other steps. The rule that looks four times is called the method of Runge and Kutta. {#tbl:f5-16-steps}

Go down the first four rows. Each time the step gets ten times smaller, from 1 to 0.1 to 0.01, the error gets about ten times smaller too: 5.2, then 0.54, then 0.05. This gives you a test that needs no closed formula. *Take half the step and run again. If the result moves, the step was too long.* Then look at the rows with the better rule. It looks at the rate at the start, twice in the middle and once at the end of each step. With steps of a whole week it is nearer than straight steps of one hour. Math 3.0, Volume C1, treats such rules and their errors.

So "we solved the equations on a computer" is not enough to hand over. Write which rule and which step you took, and say that half the step gives the same digits. Try it with `logistic`, the program of Chapter 4, Limits to growth, which takes the length of the step from you.

## Nothing divided by nothing

A squid flees, and an impulse runs down its thickest nerve. In the 1950s Kenneth Cole and co-workers gave the equations of Hodgkin and Huxley for this nerve [@hodgkin1952] to the SEAC, an electronic computer that was built in 1950 [@cole1955]. It needed about half an hour for five thousandths of a second in the life of the nerve [@moore2010]. And it found something new: at the threshold a sharp edge, on which the nerve would stand still, neither firing nor resting.

Richard FitzHugh doubted the edge. FitzHugh and John Moore looked at what they gave the machine, and drew the rates of the equations as curves. Near one certain voltage the curves went wild [@moore2010]. The equations contain an expression of the form
$$ f(z) = \frac{z}{\mathrm{e}^z - 1}. $$ {#eq:f5-16-zero-over-zero}

At $z = 0$ it says $0/0$, and no machine can do that. The person who wrote the program knew this and put in a value for that one point. But *near* the point the machine subtracts 1 from a number that is nearly 1, and only the last digits are left. @tbl:f5-16-few-digits shows it for a calculator that keeps three decimals of $\mathrm{e}^z$.

| $z$ | $\mathrm{e}^z$, three decimals | $z/(\mathrm{e}^z - 1)$ from them | True value |
| --- | --- | --- | --- |
| 0.5 | 1.649 | 0.770 | 0.771 |
| 0.05 | 1.051 | 0.98 | 0.975 |
| 0.0016 | 1.002 | 0.8 | 0.999 |
| 0.0014 | 1.001 | 1.4 | 0.999 |
| 0.0004 | 1.000 | no value | 1.000 |

: Nearly nothing divided by nearly nothing. This is one way in which wild values arise. The memoir does not say how many digits the SEAC kept at this place. {#tbl:f5-16-few-digits}

The true curve runs smoothly through the place, and its value there is 1. In 1959 FitzHugh and Antosiewicz, one of the authors of the first paper, published the correction. The sharp edge was a product of the program, and the shape of the nerve impulse was hardly touched [@fitzhugh1959; @kolata2007]. The mistake lay in no equation of Hodgkin and Huxley. It lay in the way from the equation to the machine.

You can go round the place. With $\mathrm{e}^z \approx 1 + z + z^2/2$ for small $z$, the bottom of @eq:f5-16-zero-over-zero is about $z(1 + z/2)$, and
$$ \frac{z}{\mathrm{e}^z - 1} \approx \frac{1}{1 + z/2} \approx 1 - \frac{z}{2}. $$ {#eq:f5-16-small-z}
A computer of today keeps about 15 digits. Let it use this line when $z$ lies within 0.0001 of zero, and the expression itself elsewhere. And write it down.

## What to write down

There are longer lists of good habits [@sandve2013]. For a small model four lines are enough.

- *The rule for going forward and its step*, and what half the step gives.
- *The program and its version*, for programs change. "Version 4.2.1" is a fact, and "the newest version" is not.
- *The places where you had to help*, such as a $0/0$ or a number that may not fall below zero.
- *The seed*, if chance plays a part. A computer makes its random numbers from a start number, the seed, and the same seed gives the same run (Chapter 12, Small numbers). Give the mean and the spread of many runs as well.

::: check chk:f5-16-half-the-step
You run a model of a pond with steps of one day and find 412 fish in the end. With half a day you find 455, and with a quarter of a day 478. May you write 478? What do you do next?
:::

Could the model itself be written so that a machine reads it, with no typing in between?
