---
title: Solutions
---

## Are you ready?

::: answer chk:f6-14-ready
1. 4/6, about 0.67, and no error. For an empty text it gives back an error, because a share of nothing has no value.
2. The number 2. The places are 0, 1 and 2.
3. It takes the values of the slice one after another and puts each into the box `mass`. The `_` throws the number of the place away.
4. 10,800 / 3 = 3,600 g. You divide by three, the number of birds with a mass.
:::

## Check yourself

::: answer chk:f6-14-next-morning
Under cell 3 you see 3600.0, because the file keeps the outputs. The memory is gone. Cell 3 gives a `NameError`, this time for `with_bag`, the first name that it needs.
:::

::: answer chk:f6-14-empty-loop
It gives `None`. The body of the loop runs zero times, so its `return` is never reached. After the loop there is no line left, and a function that ends without `return` gives `None`.
:::

::: answer chk:f6-14-two-names
3. There is one list with two names. Python does not make a copy when a list gets a second name.
:::

::: answer chk:f6-14-which-birds
`[3750. 3250.]`. The bird of 3,800 g stays out, because 3,800 is not smaller than 3,800.
:::

::: answer chk:f6-14-flipper
`[MASS]` in the line with `groupby` becomes `[FLIPPER]`. The number beside `Gentoo` is a length now, 217.2 mm.
:::

::: answer chk:f6-14-three-times
Run numbers 1, 4 and 5, and the mean 3300.0 g. The bag came off three times: 3,750 - 450 = 3,300.
:::

::: answer chk:f6-14-the-letter-n
It gives 2/6, because `len` counts the two N as well. Of the four letters that were read, two are G or C, so most biologists want 2/4. The test is `assert gc_fraction("ATGCNN") == 2 / 4`. Whatever you choose, write it down: what the function does with N is a decision.
:::

## Recall

::: answer chk:f6-14-recall
1. The name says the unit, so nobody adds g to kg by accident.
2. With the second value: in `v, ok := m[k]` the value `ok` is `false`.
3. It shows that the test can fail. A test that passes with the fault in place does not look at that fault.
4. So that each decision can be seen, changed and made again from the same start.
5. 1 percent, one letter in a hundred.
6. You can draw the same random numbers again, and so repeat a run.
7. On average the penguin with the longer flipper has about 497 g more mass. This says nothing certain about one pair of birds.
:::

## Problems

::: answer exr:f6-14-three-orders
The outputs are 7, 19 and 3. The third page has the run numbers 1, 3 and 2.
:::

::: solution exr:f6-14-three-orders
Order 1: `x` goes from 2 to 6, and 6 + 1 = 7. Order 2: 2, 6, 18, and 18 + 1 = 19. Order 3: the print comes when `x` is still 2, so it gives 3, and the last run makes `x` 6 without an output.
:::

::: answer exr:f6-14-from-python-to-go
1. `for _, mass := range masses {`. 2. `if mass > 3500 && mass < 4500 {`. The other three lines append a value, count the birds, and compute a share.
:::

::: solution exr:f6-14-from-python-to-go
Line 1 takes one mass after another from the list. Line 2 goes in when both answers are yes. Line 3 puts one more value at the end of the list, and nobody has to write `masses =` in front. Line 4 gives the number of values, or of rows. Line 5 takes the count of G, or 0 when the dictionary has no G, and divides it by `n`.
:::

::: answer exr:f6-14-two-divisions
3.5, 3, 3.0 and -4. Go gives -3.
:::

::: solution exr:f6-14-two-divisions
The sign `/` always gives a number with a decimal point, also for 6 / 2. The sign `//` goes to the left on the number line: from -3.5 to -4. Go cuts off what stands behind the point: from -3.5 to -3. For the plants there is no danger, because no plant has a negative number. But count the first plot: when the plants start with number 1, the plot 0 holds only nine plants, 1 to 9.
:::

::: answer exr:f6-14-list-or-array
`[1, 2, 1, 2, 1, 2]`, then `[3 6]`, then `[1, 2, 3]`, then `[4 5]`.
:::

::: solution exr:f6-14-list-or-array
A list is a row that can be laid down again and made longer, so `*` repeats it and `+` joins two lists. An array is a column of numbers, so `*` and `+` calculate in each box. The printed array has no commas. This is a small help when you read an output.
:::

::: answer exr:f6-14-read-the-letter
1. A name was not found in a dictionary, in line 9, and line 14 asked for it. 2. There is a space after the last letter: "Gentoo " is another text. 3. It would print 0 and go on.
:::

::: solution exr:f6-14-read-the-letter
The last line shows the name in quotation marks, and so the space can be seen. Go gives the zero value for a name that is not in a map. Then the report says that there are 0 gentoo penguins, and nobody is warned. The Python program stops, and this is the better day for the penguins.
:::

::: answer exr:f6-14-share-of-heavy-birds
2 and 0.4. "Two of the five birds, or 40 percent, have a mass over 4,000 g."
:::

::: solution exr:f6-14-share-of-heavy-birds
The answers are False, False, False, True and True. `True` counts as 1, so the sum is 2, and the mean is 2/5 = 0.4.
:::

::: answer exr:f6-14-margin
1. First cell, fourth cell, second cell, third cell. 2. Some cell ran as number 3, and later ran again or was deleted. 3. No.
:::

::: solution exr:f6-14-margin
The last cell ran as number 2, before the cells with 4 and 5. Its graph shows what was in the memory at that moment. It may be from an earlier version of the two cells above it. The page cannot tell you which cell had the number 3: the second or third cell in an earlier run, or a cell that is gone.
:::

::: answer exr:f6-14-sample-codes
`NA`, `null`, `None` and `n/a` became holes. The nucleic acid samples disappear from a count.
:::

::: solution exr:f6-14-sample-codes
`Na` and `none` are not on the list of pandas and stay as they are. Holes are left out of the groups, so the count has no line for the nucleic acid, and there is no message. In the program, read the file with `keep_default_na=False`. In the laboratory, use codes that no library takes for a hole and that a tired eye can tell apart, such as `sodium` and `nucleic`.
:::

::: answer exr:f6-14-the-total
1. `total` is 3, 6 and 9 after the three turns. 2. `total = 0` goes in front of the loop, four spaces to the left. 3. Lists whose first two numbers add up to 0, such as 0, 0, 9.
:::

::: solution exr:f6-14-the-total
Each turn sets the box to 0 and then adds one value, so only the last value stays: 9 / 3 = 3.0. The right sum is 18, and the mean 6.0. The faulty function gives the last value divided by 3. This is the mean only when the last value is the whole sum. A test with one case of this kind, such as `mean([0, 0, 9])`, would pass.
:::

::: answer exr:f6-14-eight-of-a-hundred
1. 11.6 percent ran to the end, and 8.5 percent gave the same results. Of those that ran to the end, 73 percent did. 2. The numbers do not support the sentence.
:::

::: solution exr:f6-14-eight-of-a-hundred
1,203 / 10,388 = 0.116, 879 / 10,388 = 0.085, and 879 / 1,203 = 0.731. A notebook that stops because a library or a file is missing says nothing about the truth of its result. Nor does the study speak about all of biology: it looked at papers with a notebook. What the numbers do show is that most of these results could not be checked in this way.
:::

::: answer exr:f6-14-by-species-and-sex
1. `birds.groupby([kind, "Sex"])[MASS]`, and the rest of the line stays. 2. 333 birds. Nine have no entry for the sex. 3. No, but it rules out a slip in one of them.
:::

::: solution exr:f6-14-by-species-and-sex
73 + 73 + 34 + 34 + 58 + 61 = 333, and 342 - 333 = 9. The cell `Sex` of these nine says NA. `read_csv` makes a hole of it, and `groupby` leaves out rows with a hole in the group. No line of the program says so. The six means are those of Chapter 7. If both programs had one wrong idea in common, they would agree as well.
:::

::: answer exr:f6-14-two-spreads
1.225 for n = 3 and 1.0033 for n = 151. From n = 51 on the difference is smaller than 1 percent.
:::

::: solution exr:f6-14-two-spreads
The factor is the root of n / (n - 1). For 3 it is the root of 1.5. For 151 it is the root of 1.00667. The factor is below 1.01 when n / (n - 1) is below 1.0201. Then n - 1 is larger than 1 / 0.0201 = 49.75, and the first whole n is 51.
:::

::: answer exr:f6-14-same-wrong-mean
Both programs count the two birds without a mass as 0 g. The mean of the 342 measured birds is 4,201.8 g.
:::

::: solution exr:f6-14-same-wrong-mean
4,201.8 × 342 / 344 = 4,177.4, and with more decimals 4,177.3. The number 344 in their sentence gives the fault away: only 342 birds have a mass. The two programs share the idea that a hole is a zero. A small case done by hand helps, for example the first four birds, 3,750, 3,800, 3,250 and NA, with the mean 3,600 g.
:::

::: answer exr:f6-14-shared-list
1. The readings without the bag, the same as in `work`. 2. `work = raw[0:3]` gives `work` its own boxes.
:::

::: solution exr:f6-14-shared-list
`work = raw` gives the one list a second name, so the loop changes the raw readings. A piece of a Python list is a new list with copies of the values. In Go `raw[0:3]` is a second slice on the same row of boxes, and the readings would change. There you need `copy`, or `append` to an empty slice. An array of numpy behaves like Go here: a piece of it looks at the same boxes [@numpydocs2026].
:::

::: answer exr:f6-14-nights-of-a-machine
About 300 days, and 22 machines.
:::

::: solution exr:f6-14-nights-of-a-machine
863,878 × 0.5 = 431,939 minutes. Divided by 60 and by 24 this is 300 days. For 14 days you need 300 / 14 = 21.4, so 22 machines, if no two of them wait for each other.
:::

::: answer exr:f6-14-nine-birds
1. The value 9: 10,800 / 9 = 1,200. 2. There is no number 2. 3. A `NameError` for `birds`.
:::

::: solution exr:f6-14-nine-birds
Somebody had a cell with `birds = 9`, ran it, and deleted it. The name stayed in the memory. The gap at 2 is the only trace. After a new start the name is missing, and the last cell stops. This is better than the wrong number, because now everybody sees that a piece is gone. The repair is `len(masses)` in place of `birds`: 10,800 / 3 = 3,600 g.
:::

::: answer exr:f6-14-page-of-the-stranger
1. The second cell, and each run removed the first row that was left. 2. To the chinstrap penguins; the cell was edited and not run again. 3. `fillna(0)`. 4. By accident.
:::

::: solution exr:f6-14-page-of-the-stranger
The numbers in the margin are 1, 3, 4 and 5, so one cell ran twice. `table = table[1:]` writes into its own box, and each run cuts off one real bird. The comment about the units is false: the first row is a penguin. When the last cell ran, its text said "Chinstrap", and 3,733.1 g is the mean of that species. `fillna(0)` turns the hole of one gentoo into 0 g, and so 5,076.0 becomes 5,035.1. The page shows 342 birds because 344 - 2 = 342: two real birds were cut off, and two holes were counted. Here is the repaired page:

```text file=examples/F6/c14notebook/session.txt region=repaired
$ python3 cells.py run repaired.ipynb all 2>/dev/null
[1]  import pandas as pd
     table = pd.read_csv("penguins-raw.csv")
[2]  birds = table.dropna(subset=["Body Mass (g)"])
     print(len(birds), "birds")
     out: 342 birds
[3]  kind = birds["Species"].str.startswith("Gentoo")
     print(round(birds["Body Mass (g)"][kind].mean(), 1), "g")
     out: 5076.0 g
```
:::

::: hint exr:f6-14-count-all-letters
Begin with an empty dictionary, `counts = {}`. In the loop, `counts.get(letter, 0)` gives the count so far, or 0 for a new letter.
:::

::: answer exr:f6-14-count-all-letters
```python file=examples/F6/c14sol2/letters.py.txt region=letters
def count_letters(sequence):
    """How often each letter stands in a sequence."""
    counts = {}
    for letter in sequence:
        counts[letter] = counts.get(letter, 0) + 1
    return counts
```

Tests: `count_letters("")` is `{}`, and `count_letters("ATGCGC")` is `{"A": 1, "T": 1, "G": 2, "C": 2}`. For the share, add the counts of G and C, and divide by the sum of the four counts. When this sum is 0, stop with a message.
:::

::: hint exr:f6-14-leaves-in-a-notebook
Write the cell that reads the lengths first, and never write into that box again. The fault that is hardest to find is the edited cell that was not run.
:::

::: answer exr:f6-14-leaves-in-a-notebook
There is no single answer. Your notebook is good when "restart and run all" changes none of its numbers, when the test by hand passes, and when each mean stands beside its unit and the number of leaves. Your friend can find the cell that ran twice in the margin, and the edited cell only by doing the calculation again.
:::
