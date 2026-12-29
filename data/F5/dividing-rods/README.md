# Dividing rods: birth and division of *Escherichia coli* in narrow channels

Lengths of single cells of the bacterium *Escherichia coli* at birth and at division, followed for 70 generations in 279 lineages at three temperatures. The lengths were measured by Tanouchi and co-workers from pictures taken once a minute (`CITATION.md`).

The raw files are three zip files of 2 to 13 MB with one text file for each lineage. They are not in the folder. `fetch.py` downloads them, checks their sizes and sums, and makes the extract.

- `extract/cycles.csv`: one line for each cell whose birth, division and next birth were all measured, 19,251 lines.
- `extract/ten-groups.csv`: the same cells of one temperature, sorted by length at birth and cut into ten groups of nearly equal number, with the means of each group.
- `extract/one-cell.csv`: the length of one cell minute by minute, from the first complete life of the first lineage at 37 °C.

| File | Column | Meaning | Unit |
| --- | --- | --- | --- |
| all | `celsius` | temperature of the chamber | °C |
| `cycles.csv` | `lineage`, `cell` | number of the lineage at this temperature, and place of the cell in it | |
| `cycles.csv` | `minutes` | pictures from birth to division, which is the time in minutes to the nearest minute | min |
| `cycles.csv` | `birth`, `division`, `next_birth` | length of the cell in its first picture and in its last one, and length of the followed daughter in its first picture | µm |
| `ten-groups.csv` | `group`, `cells` | number of the group, from the shortest births to the longest, and number of cells in it | |
| `ten-groups.csv` | `birth`, `division`, `minutes` | means of the group | µm, µm, min |
| `one-cell.csv` | `minute`, `length` | time since the first picture, and length | min, µm |

## What the numbers say

| | 37 °C | 27 °C | 25 °C |
| --- | --- | --- | --- |
| lineages | 160 | 54 | 65 |
| cells | 11,040 | 3,726 | 4,485 |
| mean length at birth | 2.111 | 1.705 | 2.073 |
| mean length at division | 4.548 | 3.698 | 4.506 |
| mean minutes | 32.6 | 53.4 | 67.6 |
| slope of the line of division length on birth length | 0.932 | 1.022 | 1.090 |

## Limits

- The unit of the length is not written in the raw files. The figures of the first paper of the same group on the same lineages give it as micrometres (`tanouchi2015`).
- The length is the long axis of a mask laid over the light of a protein in the cell. A lower threshold of the mask gives larger lengths, as the paper says. So the lengths can hold a constant that belongs to the method.
- The first and the last cell of each lineage are not complete and are left out.
- Nothing else is left out. Some cells grow into long threads before they divide. The group left out about 0.6 percent of the cells for this reason in some of their analyses. So our slopes differ a little from the printed ones (0.932 here and 0.871 in `tanouchi2015` at 37 °C).
- The cell at the closed end of a channel is followed, so one of the two ends of the cell is always the old one.
