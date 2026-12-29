---
title: A whole column at once
---

You have three penguins on paper, one reading for each: 3,900 g, 3,950 g and 3,400 g. The bag has 150 g. A patient person takes it off three times. A program of Chapter 5, Many things, does it in a loop, one box after another. But you would explain the work to a friend in one sentence: "Take 150 off the whole column."

Python has a library in which the program looks like this sentence. Its name is `numpy`, and most scientific Python stands on it [@harris2020]. A library is a collection of functions that somebody else wrote, like the packages of Go. The line `import numpy as np` brings it in and gives it the short name `np`.

```python file=examples/F6/c14column/column.py.txt region=column
import numpy as np

readings = [3900.0, 3950.0, 3400.0]  # g, bird and bag
with_bag = np.array(readings)
mass = with_bag - 150
print(mass)
print(mass > 3500)
print(mass[mass > 3500])
print(mass.mean())
```

```text file=examples/F6/c14column/session.txt region=column
$ python3 column.py
[3750. 3800. 3250.]
[ True  True False]
[3750. 3800.]
3600.0
```

`np.array(readings)` copies the list into an *array*, a row of boxes that all hold the same kind of value. Then comes the new thing: `with_bag - 150`. On the left stands a row of three boxes, on the right one number. There is no loop on the page. The loop runs inside the library, over all the boxes.

::: definition def:f6-14-array-operation (Operation on a whole array) {lean="none: a term of programming, not a statement of mathematics"}
An **operation on a whole array** does the same calculation with each value of an array and puts the results into a new array, in the same order.
:::

The old array `with_bag` stays as it was. @fig:f6-14-column follows the values down the page.

::: figure fig:f6-14-column {fig=f6-14-column width=0.86 alt="Four rows of boxes under one another. with_bag holds 3900, 3950 and 3400. An arrow with minus 150 leads from each box down to mass, with 3750, 3800 and 3250. Arrows with greater than 3500 lead to True, True and False. The last row, mass[mass > 3500], holds 3750 and 3800, and the third column is left out."}
Four rows, one operation between each two. The arrows go straight down, box by box, and no value looks at its neighbour.
:::

## A question to each value

Look at the second operation, `mass > 3500`. It asks each bird the same question, and the answers make a new array of `True` and `False`. In the next line this array stands between square brackets: `mass[mass > 3500]` keeps the values whose answer is `True`. Read it as "the masses for which the mass is over 3,500".

By hand: 3,750 is over 3,500, yes. 3,800, yes. 3,250, no. Two birds stay. In Go the same step is a loop with an `if` and an `append`, four or five lines. The Python line does no less work. It only hides the loop.

::: check chk:f6-14-which-birds
What does `mass[mass < 3800]` give? Do it by hand, box by box, with the three masses of @fig:f6-14-column.
:::

## Is it a list or an array?

A list and an array look alike on the page, and they do different things with the same sign. Here the two get the same instruction, `* 2`:

```text file=examples/F6/c14column/session.txt region=twice
$ python3 twice.py
[3900.0, 3950.0, 3400.0, 3900.0, 3950.0, 3400.0]
[7800. 7900. 6800.]
```

The first line of output is `readings * 2` with the list, and the second is the same with an array. The list was laid down twice, one copy after the other: six values. The array doubled each value: three values. Neither gives an error.

With the bag you have more luck. `readings - 150` with the plain list stops at once, and the last line of the letter is `TypeError: unsupported operand type(s) for -: 'list' and 'int'`.

There is no rule for a list, a minus sign and a whole number, says this letter. `int` is the kind of 150. So when you read a line such as `x * 2` in the program of a stranger, go up the page and look where `x` was made. Is there an `np.array` or a table? Or square brackets and nothing else?

## Two libraries, two answers

You ask for the spread of three penguins. The mean of 3,750 g, 3,800 g and 3,250 g is 3,600 g, and the distances from it are 150, 200 and -350 g. Their squares add up to 185,000. Volume F4 divided by n - 1 = 2 to get the [[variance]] of a sample: the [[standard-deviation|standard deviation]] is the root of 92,500, which is 304.1 g.

Python has two libraries for this, `numpy` and `pandas`, and the next section is about the second. Give both the same three birds, and then the same three birds and a hole:

```python file=examples/F6/c14column/spread.py.txt region=spread
import numpy as np
import pandas as pd

mass = np.array([3750.0, 3800.0, 3250.0])
print(round(mass.std(), 1), round(pd.Series(mass).std(), 1))

mass = np.array([3750.0, 3800.0, 3250.0, np.nan])
print(mass.mean(), pd.Series(mass).mean())
```

```text file=examples/F6/c14column/session.txt region=spread
$ python3 spread.py
248.3 304.1
nan 3600.0
```

The first pair is not a fault of the machine. `numpy` divides by n = 3 unless you say `std(ddof=1)`, and `pandas` divides by n - 1 = 2 [@numpydocs2026; @pandasdocs2026]. With 151 penguins nobody would see the difference. With three it is 56 g.

The second pair is about a hole. `np.nan` is a number that stands for "not a number". In `numpy` a hole goes into the mean, and the mean becomes a hole. `pandas` leaves the hole out and takes the mean of the three others [@pandasdocs2026]. The first is loud, the second is quiet. Neither tells you how many birds were behind the mean, so ask for the number too.

Both answers are correct for their own rule, and both rules stand in the documents of the library. When a stranger writes `std`, your question is: whose `std`?
