---
title: A notebook from a stranger
---

A penguin does not stand still on a kitchen scale. So you put it into a cloth bag, hang the bag on a spring scale, read the scale, and let the bird go. The scale shows the bird and the bag together. Somewhere you must take the bag off again.

Here are three readings: 3,900 g, 3,950 g and 3,400 g. The empty bag has 150 g. By hand you add the readings, 3,900 + 3,950 + 3,400 = 11,250 g, and divide by three birds, which gives 3,750 g. Then you take off the bag, and the mean mass of a bird is 3,600 g. Keep this number. It comes back on many pages of this chapter.

The readings and the bag are made up. But take off the bag, and you get 3,750 g, 3,800 g and 3,250 g. These are the first three masses of the penguin table from Chapter 7, Files and tables.

## A page that can run

On paper you would write the readings, the calculation and the result under one another, with a few words about the birds. There is a kind of file that does the same and can run.

::: definition def:f6-14-computational-notebook (Computational notebook) {lean="none: a term of data handling, not a statement of mathematics"}
A **computational notebook** is a file that holds text, pieces of program and the output of these pieces, one under the other. You can run each piece by itself, and its output then appears under it.
:::

One such piece is called a cell. This cell is not a cell of a table and not a living cell. It is a box on the page with a few lines of program in it.

Here is the calculation with the bag as a notebook with three cells. In this book a small program shows notebooks as plain text: the number of the cell stands in brackets, and the word `out:` marks an output.

```text file=examples/F6/c14notebook/session.txt region=weigh
$ python3 cells.py run weigh.ipynb 1 2 3 2>/dev/null
[1]  with_bag = [3900, 3950, 3400]  # g, bird and bag
[2]  bag = 150  # g
[3]  sum(with_bag) / len(with_bag) - bag
     out: 3600.0
```

In Python a name gets its value with one sign, `=`, and nobody declares the kind of the value. Square brackets hold a list, the row of boxes that Go calls a slice. The sign `#` starts a comment, like `//` in Go. `sum` adds up a list, and `len` counts its boxes. The last cell has no instruction to print. A notebook shows the value of the last line of a cell by itself.

## The page and the running Python

Where does the third cell get `bag` from? It does not read the second cell. It asks a program that runs in the background, the running Python. Each time you run a cell, its text goes to the running Python. This program does what the text says, keeps the names in its memory, and sends the output back to the page. @fig:f6-14-page-and-memory shows the two sides.

::: figure fig:f6-14-page-and-memory {fig=f6-14-page-and-memory width=1 alt="Left, a page with three cells numbered 1 to 3 and the output 3600.0. Right, a panel, the running Python, with a row of three boxes with_bag, holding 3900, 3950 and 3400, and a box bag with 150. Arrows lead from cells 1 and 2 to the boxes, and an arrow leads back to the output."}
Two different things. The page holds texts and outputs. The running Python holds the values. The third cell uses the boxes on the right, and never looks at the page.
:::

The number in brackets is the run number. The running Python counts each cell that it runs, and writes the count beside the cell. A cell that never ran has an empty bracket. So the run numbers tell you in which order the cells ran, and the page tells you in which order they stand. In a good notebook these two are the same.

| What you do | What the running Python does | What is on the page |
| --- | --- | --- |
| run cell 1 | makes the list `with_bag` in its memory | `[1]`, no output |
| run cell 2 | makes the box `bag` with 150 | `[2]`, no output |
| run cell 3 | adds, divides and takes off 150 | `[3]` and 3600.0 |

Now start again with an empty memory, and run cell 1 and then cell 3. You skip the cell in the middle.

```text file=examples/F6/c14notebook/session.txt region=weigh-early
$ python3 cells.py run weigh.ipynb 1 3 2>/dev/null
[1]  with_bag = [3900, 3950, 3400]  # g, bird and bag
[ ]  bag = 150  # g
[2]  sum(with_bag) / len(with_bag) - bag
     out: NameError: name 'bag' is not defined
```

`NameError` is a letter from the machine, as in Chapter 1, Hello, cell. The running Python has no box with the name `bag`. The line `bag = 150` stands on the page, in plain sight, one cell higher. This does not help, because nobody ran it.

::: check chk:f6-14-next-morning
You run the three cells, save the notebook, switch the computer off and go home. The next morning you open the file. What do you see under cell 3? What happens if you run cell 3 first?
:::

## How to open one

The most common notebooks come from the project Jupyter, and their file names end in `.ipynb`. Inside, such a file is plain text. It holds the text of each cell, its run number and its outputs, and it does not hold the memory of the running Python [@jupyterdocs2026].

To run the notebooks of this chapter you need Python and a program that shows notebooks. Python comes from `python.org`, with instructions for each kind of computer. The page `jupyter.org/install` gives the rest, two commands in a terminal:

```text
pip install jupyterlab
jupyter lab
```

The second command opens the notebooks in your web browser. They still run on your own computer. A cell runs when you press the keys Shift and Enter together. Jupyter calls the running Python the *kernel*, and you will meet this word in its menus. The programs of this chapter also need the libraries `numpy` and `pandas`, which `pip install` brings in the same way.

You can also read the chapter without installing anything. Each output on these pages is real. It comes from Python 3.13.18 with numpy 2.5.5 and pandas 3.1.2, and the notebooks ran with ipykernel 7.4.0 and nbclient 0.11.0.

One rule before you open the file of a stranger: a notebook is a program, and a program can delete files. Reading the page is safe. Before you run a cell, read it. The next three sections teach you how.
