---
title: Trust a notebook after a test
---

On the island you would not write down the first reading of a new spring scale. You would hang a known mass on it first, a bottle with one litre of water, and look whether the scale says 1,000 g. A notebook deserves the same. This section makes the page with the three penguins safe, and then changes a program of a stranger by one word.

## A new box for a new thing

The weak point of the strip was one line: `mass = mass - 150`. It reads a box and writes into the same box, so each run gives something else. Give the result a name of its own, and the trouble is gone. `net = with_bag - 150` starts from the readings each time, and the readings do not change. @fig:f6-14-new-box compares the two.

::: figure fig:f6-14-new-box {fig=f6-14-new-box width=1 alt="Panel a, one row, written over: mass goes from 3900, 3950, 3400 to 3750, 3800, 3250 after one run and to 3600, 3650, 3100 after two. Panel b, a new row each time: two arrows, run once and run twice, lead from with_bag to the same row net with 3750, 3800, 3250."}
Why a new name helps. In (a) the second run starts from the result of the first. In (b) each run starts from the readings, so running it twice gives what running it once gives.
:::

This is the rule from Chapter 7, never write into the raw file, on a small scale. The readings are raw. Leave them as they are.

Here is the whole page again. The subtraction is a function now, with a test under it, and the cell that makes `net` was run twice on purpose:

```text file=examples/F6/c14notebook/session.txt region=safe
$ python3 cells.py run safe.ipynb 1 2 3 4 4 5 2>/dev/null
[1]  import numpy as np
     with_bag = np.array([3900, 3950, 3400])  # g
[2]  def net_mass(readings, bag):
         """Masses without the bag, in g."""
         return readings - bag
[3]  assert net_mass(np.array([3900]), 150)[0] == 3750
[5]  net = net_mass(with_bag, 150)
[6]  print(net.mean(), "g")
     out: 3600.0 g
```

The margin has the gap that made you suspicious before, and the mean is 3600.0 g all the same. The new word is `assert`. It is the smallest test in Python: it does nothing when the statement behind it is true, and it stops the program with an `AssertionError` when it is false. The case in the test is one bird that you can do in your head: 3,900 - 150 = 3,750.

| Cell | What it promises to the reader |
| --- | --- |
| 1 | the readings, with their unit, and nobody changes them later |
| 2 | one job, one name, and what comes back |
| 3 | a case done by hand agrees |
| 4 | a new name for a new thing |
| 5 | the answer, with its unit |

## A new start, from top to bottom

The strongest test of a notebook costs one click. In the menus of Jupyter you find a command that restarts the kernel and runs all cells. It empties the memory and runs the page from the top. After it, page and memory agree, because the page made the memory. Adam Rule and co-workers count it among ten simple rules for notebooks: do it regularly while you work, and once more at the end [@rule2019].

You can do the same from the terminal, without opening the page. A tool of the Jupyter project runs a notebook from a new start and writes the result into a new file. It stops when a cell gives an error [@nbconvertdocs2026].

```text file=examples/F6/c14notebook/session.txt region=nbconvert
$ jupyter nbconvert --to notebook --execute strip.ipynb \
>     --output fresh 2>/dev/null
$ python3 cells.py page fresh.ipynb | tail -1
     out: 3600.0 g
```

The old page said 3450.0 g. The fresh page has the right mean, and the old one is still there to compare. If the two differ, you have learned something about the page. If they agree, you know that the program on the page gives the number on the page. You do not know yet that the program is right.

## One small change

Your colleague's function counts G and C. A friend sends you a piece of DNA in small letters, `atgcgc`, as some files have them. What will the function say? No small g is equal to a large G, so the count stays 0, and the share is 0.0. No error, and a wrong answer.

You want to repair this. First write down what you expect, as a test, and see it fail:

```python file=examples/F6/c14change/before.py.txt region=tests
assert gc_fraction("ATGCGC") == 4 / 6
assert gc_fraction("atgcgc") == 4 / 6
print("both cases agree")
```

```text file=examples/F6/c14change/session.txt region=before
$ python3 before.py
Traceback (most recent call last):
  File "/home/reader/change/before.py", line 12, in <module>
    assert gc_fraction("atgcgc") == 4 / 6
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
```

Good: the first test passed, and the second one failed in the place where it should. Now change one line, the line of the loop. It becomes `for letter in sequence.upper():`.

Run the file again, and it prints `both cases agree`.

`sequence.upper()` gives a copy of the text in large letters. The first test still passes, so the old case did not suffer. This is the order for each change in a program that you did not write: a test for what works now, a test for what you want, one change, and both tests again.

::: check chk:f6-14-the-letter-n
Machines write N for a letter that they could not read. What does the function give for `ATGCNN`? Is this the share of G and C that a biologist wants? Write the `assert` that says what you want, and not yet the repair.
:::

## When two programs agree

Your Go program and the Python program gave the same three means. This is a strong sign: two languages, two libraries, two people. But think of what they share. Had both counted NA as 0, both would say 4,177.3 g for the mean of all birds, in full agreement, and both would be wrong. Two programs that agree rule out a slip in one of them. They do not rule out an idea that both have.

So here is a list for the page of a stranger. It fits on a card:

1. Read the page from top to bottom. What is the question, and what are the units?
2. Look at the run numbers. Is there a gap or a step back?
3. Find each name that gets a new value from its own old value.
4. Find where rows go out, and which texts become holes.
5. Restart, run all, and compare the numbers with those of the page.
6. Do one case by hand and put it into an `assert`.

## Check the page of a stranger

::: lab lab:f6-14-check-a-stranger (Check the page of a stranger) {kind=data data=penguins hazard=0 minutes=60 people=none}
*Question.* The notebook `stranger.ipynb` says that the mean mass of the gentoo penguins (*Pygoscelis papua*) is 3733.1 g. Is this true, and if not, how did the number come about?

*Your prediction.* Read the page under the steps with a pencil, before you run anything. Mark each place that you do not trust. Write down how many faults you expect to find.

::: safety
There is no hazard in this activity beyond a screen and a keyboard. The notebook reads one file and writes none. Work in a new folder, and keep a copy of the notebook as it came.
:::

*You need.* A pencil and the page below. For the steps with a computer you need Python with Jupyter and pandas, the folder `c14notebook` of this chapter, and the file `penguins-raw.csv` from the folder `data/F6/penguins/extract` of this handbook.

*Steps.*

1. Go through the page with the list of six points, and fill the column "On paper" of the table.
2. Open the notebook, restart the kernel and run all cells. Write down both numbers.
3. Repair the page: a new name for each new table, `dropna` for the birds without a mass, and no line that removes a row without a reason.
4. Restart and run all once more. Compare with the output of @sec:the-penguin-table-in-pandas.

```text file=examples/F6/c14notebook/session.txt region=stranger-page
$ python3 cells.py page stranger.ipynb
[1]  import pandas as pd
     table = pd.read_csv("penguins-raw.csv")
[3]  table = table[1:]  # the first row holds the units
[4]  mass = table["Body Mass (g)"].fillna(0)
     print(len(mass), "birds")
     out: 342 birds
[5]  kind = table["Species"].str.startswith("Gentoo")
     print(round(mass[kind].mean(), 1), "g")
     out: 3733.1 g
```

| | On paper | On the page | Restart and run all | After the repair |
| --- | --- | --- | --- | --- |
| Birds | | 342 | | |
| Mean mass (g) | | 3733.1 | | |

*Analysis.* For each fault, write one sentence: what stands on the page, what happened in the memory, and what it did to the number. Which of the four numbers on the page and after the first new run is right by accident?

*What could be wrong.* The comment in the second cell says that the first row holds the units. Look into the file before you believe it. A comment is not run by the machine, so nothing tests it.

*Cleaning.* Delete the copies whose numbers are wrong, or write "wrong, see the repaired file" in their first cell.

*Next.* Give the page to a friend who has not read this chapter. Which of the faults do they find, and in which order?
:::

The exercises come back to this page, and the solutions have the run of the repaired one.
