---
title: Exercises
---

One star means a short problem, and three stars mean a small project. Write down your prediction before you run anything. The notebooks and programs are in the folders `c14...` of this volume. Values that are not from the penguin table or from a named study are examples with made-up numbers.

::: exercise exr:f6-14-three-orders {level=1 kind=computation}
A notebook has three cells: `x = 2`, then `x = x * 3`, then `print(x + 1)`. Each time you begin with a new start. What does the notebook print for the order

1. cell 1, cell 2, cell 3;
2. cell 1, cell 2, cell 2, cell 3;
3. cell 1, cell 3, cell 2?

Which run numbers stand beside the three cells in the third case?
:::

::: exercise exr:f6-14-from-python-to-go {level=1 kind=context}
Say in words what each line does. Then write the first two in Go.

1. `for mass in masses:`
2. `if mass > 3500 and mass < 4500:`
3. `masses.append(3250.0)`
4. `n = len(birds)`
5. `share = counts.get("G", 0) / n`
:::

::: exercise exr:f6-14-two-divisions {level=1 kind=computation}
What does Python give for `7 / 2`, `7 // 2`, `6 / 2` and `-7 // 2`? The sign `//` rounds down, to the next whole number on the left of the number line. What does Go give for `-7 / 2`? A program sorts plants into plots of ten with `number // 10`. Is there a danger here?
:::

::: exercise exr:f6-14-list-or-array {level=1 kind=computation}
`a = [1, 2]` is a list, and `b = np.array([1, 2])` is an array. What do `a * 3`, `b * 3`, `a + [3]` and `b + 3` give?
:::

::: exercise exr:f6-14-read-the-letter {level=1 kind=context}
A program ends with these lines. They are typed here as an example and shortened.

```text
  File "count.py", line 14, in <module>
    report(birds, "Gentoo ")
  File "count.py", line 9, in report
    print(name, birds[name])
KeyError: 'Gentoo '
```

1. What happened, in which line, and which line asked for it?
2. The dictionary `birds` has the name "Gentoo". Why does the program not find it?
3. What would the same program in Go have done?
:::

::: exercise exr:f6-14-share-of-heavy-birds {level=1 kind=computation}
`mass` is an array with the values 3750, 3800, 3250, 5000 and 4100. What do `(mass > 4000).sum()` and `(mass > 4000).mean()` give? Write one sentence for a reader who does not know Python, with the meaning of the second number.
:::

::: exercise exr:f6-14-margin {level=1 kind=context}
The four cells of a notebook carry the numbers 1, 4, 5 and 2, from top to bottom.

1. Write the cells in the order in which they last ran.
2. What can you say about run number 3?
3. The last cell draws a graph. Does the graph show the values that cells 2 and 3 of the page made?
:::

::: exercise exr:f6-14-sample-codes {level=1 kind=data}
A laboratory writes a code beside each of six samples: `Na`, `NA`, `null`, `none`, `None` and `n/a`. The code stands in a file `codes.csv`. `pandas` reads the file and prints the column of the codes like this, from sample 1 to sample 6: `Na`, `NaN`, `NaN`, `none`, `NaN`, `NaN`.

Which codes became holes? Samples with sodium have the code Na, and samples of nucleic acid have NA. What happens to a count of the samples for each code? Give two repairs, one in the program and one in the laboratory.
:::

::: exercise exr:f6-14-the-total {level=2 kind=computation}
The function `mean` of a stranger has this body. `mean([3, 6, 9])` gives 3.0.

```python file=examples/F6/c14bases/total.py.txt region=mean
for value in values:
    total = 0
    total = total + value
return total / len(values)
```

1. Follow the loop with a table: `value` and `total` after each turn.
2. Move one line and get the right mean. How far to the left does it go?
3. For which lists of three numbers does the faulty function give the right mean by accident? Write one down.
:::

::: exercise exr:f6-14-eight-of-a-hundred {level=2 kind=estimation}
Samuel and Mietchen ran 10,388 notebooks of papers in medicine and biology again. 1,203 ended without an error, and 879 gave the results of the page [@samuel2024].

1. Give both as shares of the 10,388. Which share of the notebooks that ran to the end gave the same results?
2. A newspaper writes: "Nine of ten results in biology are false." Judge the sentence.
:::

::: exercise exr:f6-14-by-species-and-sex {level=2 kind=data}
Change the program `penguins.py` so that it groups the birds by species and sex. The names of the columns are `Species` and `Sex`, and `groupby` takes a list. The run of the changed program ends like this:

```text file=examples/F6/c14sol1/session.txt region=run
$ python3 sexes.py
                  count    mean
Species   Sex
Adelie    FEMALE     73  3368.8
          MALE       73  4043.5
Chinstrap FEMALE     34  3527.2
          MALE       34  3939.0
Gentoo    FEMALE     58  4679.7
          MALE       61  5484.8
```

1. Write the changed line.
2. Add up the counts. How many of the 342 birds are not there, and which rule left them out?
3. Compare the numbers with the problem on species and sex in Chapter 7. Does the agreement show that both programs are right?
:::

::: exercise exr:f6-14-two-spreads {level=2 kind=computation}
`numpy` divides the sum of the squares by n, and `pandas` divides it by n - 1. By which factor does the second standard deviation exceed the first for n = 3, and for the 151 Adélie penguins? From which n on is the difference smaller than 1 percent?
:::

::: exercise exr:f6-14-same-wrong-mean {level=2 kind=context}
Two friends write a report: "We computed the mean mass of the 344 penguins in Go and in Python. Both programs give 4,177.3 g, so the value is confirmed." Find the fault with the numbers of this chapter. What could the two have compared their programs with?
:::

::: exercise exr:f6-14-shared-list {level=2 kind=context}
A program keeps the raw readings and works on a copy:

`raw = [3900.0, 3950.0, 3400.0]`, then `work = raw`, then a loop that takes 150 off each place of `work`.

1. What stands in `raw` after the loop, and why?
2. In Python `raw[0:3]` makes a new list. How does this repair the program? What does the same step do in Go?
:::

::: exercise exr:f6-14-nights-of-a-machine {level=2 kind=estimation}
A machine runs 863,878 notebooks again, one after another. Take half a minute for each. How many days does it need? How many machines do you need to be done in two weeks?
:::

::: exercise exr:f6-14-nine-birds {level=2 kind=context}
A page has three cells and says that a penguin weighs 1200.0 g:

```text file=examples/F6/c14notebook/session.txt region=gone-page
$ python3 cells.py page gone.ipynb
[1]  masses = [3750, 3800, 3250]  # g
[3]  total = sum(masses)
[4]  print(total / birds, "g for each bird")
     out: 1200.0 g for each bird
```

1. Which value did `birds` have when the last cell ran?
2. How do the run numbers show that a cell is missing?
3. What happens when you restart and run all cells? Is this better or worse than a wrong number?
:::

::: exercise exr:f6-14-page-of-the-stranger {level=2 kind=data}
Do the lab of @sec:trust-a-notebook-after-a-test first, at least with a pencil. After restart and run all, the page of the stranger says 343 birds and 5035.1 g.

1. Which cell ran twice, and what happened to the table each time?
2. Under the text with "Gentoo" stands the number 3733.1. To which species does it belong? What happened to the cell?
3. The new run gives 5035.1 g for the gentoo penguins, and Chapter 7 gives 5076.0 g. Which word in the program makes the difference?
4. The page says 342 birds, and this is the right number of birds with a mass. Why is it right?
:::

::: exercise exr:f6-14-count-all-letters {level=3 kind=context}
Write a Python function `count_letters(sequence)` that gives back a dictionary with the count of each letter. Write the tests before the function, with `assert`: a text with no letters, the text ATGCGC, and a text with the letter N. Then use it to compute the share of G and C among the letters that are A, C, G or T.
:::

::: exercise exr:f6-14-leaves-in-a-notebook {level=3 kind=data}
Measure the length of 20 fallen leaves, ten from each of two trees, in mm. Make a notebook for them: the readings with their unit, one function, one test by hand, the two means, and a sentence about the leaves. Then hide one of the three faults of @sec:cells-run-out-of-order in a copy, and let a friend look for it. If you have no computer with Jupyter, write the cells on cards, number each card when you "run" it, and keep the memory on a sheet of paper.
:::
