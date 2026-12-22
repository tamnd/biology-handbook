# How to cite the data

Biology 3.0, data set `C1/ion-gradients`, 4 ions, typed on 2026-12-22 from the review below. Cite the review for any row that you use. The key is the name of the file in `refs/`.

| Key | What was read | Rows |
| --- | --- | --- |
| kontopidis2025 | the amount of each ion inside and outside a mammalian cell | sodium, potassium, chloride, calcium |

The amounts are the values that physiology uses for a mammalian cell; the review names no single species. Each amount is given as a middle value in `numbers.yaml`, with its range. The columns `ratio` and `side_high` are calculated by `fetch.py`, not read. The calcium row is the free ion in the resting cytoplasm, not all the calcium of the cell.
