# How to cite the data

María Isabel González Siso, Manuel Becerra, Daniel Torrecilla, Ana-María Díaz-Díaz, Jorge López-Beceiro and Ramón Artiaga (2026). Optical Density Data from the Growth of Escherichia coli at Different Temperatures and Glucose Concentrations. Zenodo. https://doi.org/10.5281/zenodo.19416053

The paper that belongs to the data: the same authors (2026). A logistic model for glucose-driven asymmetry in multi-phase E. coli growth kinetics. Scientific Reports 16, 24347. https://doi.org/10.1038/s41598-026-54144-5

This extract: Biology 3.0, data set `B1/ecoli-warmth`, nine settings of temperature with 289 times and eight wells each, made on 2026-12-29 with `fetch.py`.

What was changed: the workbook with 0.1 % glucose was read, and its readings were written as two tables. `readings.csv` holds the wells with cells and `blank.csv` a well without cells, which belongs to one of the nine runs. No blank is subtracted in the tables. The figures of the book take the median of the eight wells and subtract the median of the blank, 0.084. The run with the setting 35 has a logged temperature of 37, so the book does not use it.
