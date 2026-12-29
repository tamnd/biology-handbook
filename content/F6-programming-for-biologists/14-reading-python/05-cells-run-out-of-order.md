---
title: Cells run out of order
---

Back to the page of the stranger, with the penguin in the bag and the numbers 1, 3 and 4 in the margin. You can read each line now:

- cell `[1]` makes an array of three readings with the name `mass`;
- cell `[3]` takes 150 off each value and gives the result the same name, `mass`;
- cell `[4]` prints the mean, 3450.0 g.

You know the right answer from paper: 3,600 g. The page says 150 g less. That is one bag.

## The strip of a wrong number

What did the writer do? Run number 2 is not on the page. Some cell had it, and later got a new number. Follow the memory in @fig:f6-14-stale-strip.

::: figure fig:f6-14-stale-strip {fig=f6-14-stale-strip width=1 alt="Four panels. Cell 1 runs, and mass holds 3900, 3950, 3400. Cell 2 runs as number 2, and mass holds 3750, 3800, 3250. Cell 2 runs again as number 3, and mass holds 3600, 3650, 3100. Cell 3 runs as number 4, prints 3450.0 g, and leaves mass as it is."}
Four runs, and the array `mass` after each. The dark red cell is the one that runs. The middle cell ran twice, and the bag came off twice.
:::

The writer ran the middle cell, perhaps went to look at something, came back, and ran it once more. Each run takes `mass` as it is now, takes 150 off, and puts the result back under the old name. After the second run the birds are 300 g lighter than the readings. The number 2 disappeared from the page when the cell got its new number, 3.

Nothing on the page is wrong. Read from top to bottom, it is a correct program for another number. Here is the same file after a new start, with the cells run in the order in which they stand:

```text file=examples/F6/c14notebook/session.txt region=strip-all
$ python3 cells.py run strip.ipynb all 2>/dev/null
[1]  import numpy as np
     mass = np.array([3900, 3950, 3400])  # g, bird and bag
[2]  mass = mass - 150  # take off the bag
[3]  print(mass.mean(), "g")
     out: 3600.0 g
```

3600.0 g, as on paper. The run numbers are 1, 2 and 3 now, without a gap.

::: check chk:f6-14-three-times
Somebody runs the first cell, then the middle cell three times, and then the last one, all from a new start. Which run numbers stand on the page, and which mean?
:::

## A page without a trace

A gap in the run numbers is a warning, and it is worth a look each time. But the numbers do not catch every fault. Here is another page with the same birds:

```text file=examples/F6/c14notebook/session.txt region=stale-page
$ python3 cells.py page stale.ipynb
[1]  with_bag = [3900, 3950, 3400]  # g, bird and bag
[2]  bag = 250  # g
[3]  sum(with_bag) / len(with_bag) - bag
     out: 3600.0
```

The numbers are 1, 2, 3, as they should be. Do the calculation by hand: 11,250 / 3 - 250 = 3,500. The page says 3600.0. How can this be?

The writer weighed the bag again, typed 250 in place of 150, and did not run the cell. The text of a cell changes when you type. The run number and the output change only when you run it. So the page shows a new text above an old output. Run it from the top, and the last line becomes 3500.0, as the text says.

A cell whose output does not belong to its text any more is called *stale*, like bread. There are three ways to get a page that is not true to itself:

1. A cell ran twice, and each run changed the value that it started from.
2. A cell was changed and not run again.
3. A cell was run and then deleted. Its name lives on in the memory, and the page does not show where it came from.

The first two you have seen. An exercise at the end of the chapter has the third.

## How often does it happen?

It happens to careful people. A notebook invites you to try a thing, go back, change it and try again, and this is what it is good for. The trouble starts when the page of such an afternoon is given to somebody as a result.

João Felipe Pimentel and co-workers took 1.4 million notebooks from the web and let a machine run again those for which this could be tried, 863,878 of them. About 24 of 100 ran to the end without an error, and 4 of 100 gave the same results as the page [@pimentel2019]. @fig:f6-14-hundred-notebooks shows what this means for 100 notebooks.

::: figure fig:f6-14-hundred-notebooks {fig=f6-14-hundred-notebooks width=0.94 alt="A square of 100 small pages. 4 are black, the same results. 20 are grey, ran with other results. 76 are white, stopped with an error."}
What became of 100 notebooks that were run again, rounded from the shares of a study of 863,878 notebooks [@pimentel2019].
:::

Run order is one reason among several. In the same study about 36 of 100 notebooks, among those whose order could be read, had cells that did not run from top to bottom [@pimentel2019]. Often something else was missing, such as a library or a file.

Biology is no exception. Sheeba Samuel and Daniel Mietchen looked for notebooks that belong to papers in medicine and biology. They could install what 10,388 of them asked for, and ran these again. Of the 10,388, 1,203 ran without an error, and 879 gave the same results as before [@samuel2024]. That is about 8 of 100. Most of the others stopped because a library or a data file was not there.

These numbers do not say that the other results are false. A notebook that stops because a file is missing may hold a correct number. What they say is this: for most of these pages, nobody can check it by running them.
