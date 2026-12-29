# How to cite the data

Biology 3.0, data set `M1/michaelis-menten-1913`: the first rates of invertase with rising sucrose, and seven time courses, from the paper of Leonor Michaelis and Maud Menten, copied on 2026-12-28 from the tables of its English translation. Cite the paper and the translation below. A key is the name of a file in `refs/`.

| Key | What was read | Rows |
| --- | --- | --- |
| michaelis1913 | Table I, the time courses, on page 4 of the translation | `progress.csv`, all 76 |
| michaelis1913 | the first rates of experiment 1, on page 5 | `rates.csv`, rows 1 to 7 |
| michaelis1913 | the first rates of experiment 2, on page 7 | `rates.csv`, rows 8 to 15 |
| michaelis1913 | the first rates of experiment 4, on page 10 | `rates.csv`, rows 16 to 21 |
| johnson2011 | the translation, as supporting information, and the notes on the old print | |

The rates are in degrees of rotation in a minute, as in the paper. In experiment 1 the paper prints them a hundred times larger, and `rates.csv` keeps the printed number in a column of its own. The rates of experiment 3 are left out, because its table does not agree with its figure. `fetch.py` names two times and rotations in Table I that look like misprints. They are copied as they stand.
