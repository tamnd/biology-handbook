# Sunflowers of 1919

The mean height of 58 sunflowers, measured each seven days for 84 days at the Citrus Experiment Station in Riverside, California. H. S. Reed and R. H. Holland printed the table in 1919 and laid an S-shaped curve over it.

`extract/heights.csv` holds Table 1 of the paper and the calculated heights of Table 2. `fetch.py` holds the numbers and tests that the printed increases lead from 10 cm to each printed height.

**One slip in the paper.** Table 2 repeats the mean height of day 42 as 169.00 cm. Table 1 has 169.50 cm, and the increase of 38.50 cm from 131.00 cm confirms 169.50. The extract has 169.50.

`extract/sunflower-model.xml` is the curve of the paper as an equation of change, in SBML Level 3 Version 1. The file was written for the handbook. The checker of libSBML 5.22 finds no error in it, units included. A small program of our own read the equation from the file and got the four check values that stand at its head.

F5, Chapter 16 uses the data in two figures, in its lab and in several problems.
