# How to cite the data

Biology 3.0, data set `F9/mendel-counts`: the counts of seeds and plants that Gregor Mendel printed in 1866, class by class, typed on 2026-12-28 from the paper below. Cite the paper for any row that you use. The keys are the names of the files in `refs/`.

| Key | What was read | Rows |
| --- | --- | --- |
| mendel1866 | all tables of the experiments with peas, in the German text and in an English translation | all |
| fisher1936 | Tables I to V, for the way of putting the tables into groups | the column `group` |

Two things were checked. The counts in the German text and in the translation are the same. The chi-square of each group that `python3 fetch.py --sum` prints is the value in Table V of Fisher, and the total is 41.6055 with 84 for the sum of k - 1.
