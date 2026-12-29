---
title: Reading Python across scales
---

One line of a program does not know how large the thing is that it counts. Here is the same step, a question to each value and the mean of the answers, on a piece of DNA, on a photograph and on three birds:

```python file=examples/F6/c14scales/scales.py.txt region=scales
import numpy as np

letters = np.array(list("ATGCGCTA"))
print((letters == "G").mean())  # share of G in a piece of DNA

photo = np.array([[12, 14, 13], [15, 90, 88], [11, 92, 95]])
print((photo > 50).mean())  # share of the photograph with cell

mass = np.array([3750, 3800, 3250])
print(mass.mean(), "g")  # mean of three birds
```

```text file=examples/F6/c14scales/session.txt region=run
$ python3 scales.py
0.25
0.4444444444444444
3600.0 g
```

**Letters of DNA.** `letters == "G"` asks each of the eight letters whether it is a G. When you take the mean of `True` and `False`, `True` counts as 1 and `False` as 0. So the mean is the share of the G: two of eight, 0.25. Chapter 8, Sequences, does this along the 48,502 letters of a virus.

**A cell in a photograph.** `photo` is a small table of numbers, and each number is the light at one point. The example has nine points with made-up numbers. Four points are brighter than 50, so 4/9 of the picture is cell. An array can have rows and columns, and the operation goes through all of them.

**Three animals.** The mean of the masses, 3600.0 g, is the number of this chapter.

**A colony, and a whole coast.** The groups of the penguin table are species. In the file with the two countries they were nests of a coast. The line with `groupby` stays the same.

The programs on the three scales look alike, and this is their use and their danger. The machine accepts `(photo > 50).mean()` for a photograph, for masses and for the numbers of a telephone book. What the number means, its unit, and whether 50 is a good limit, stands nowhere in the line. A short line needs a sentence beside it: what is counted, in what, and why this limit. A notebook has room for this sentence, and that is the best thing about it.
