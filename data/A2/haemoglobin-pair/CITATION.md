# How to cite the data

Biology 3.0, data set `A2/haemoglobin-pair`: positions of atoms from two entries of the Protein Data Bank, read on 2026-12-29. Cite the structure papers below. The key is the name of the file in `refs/`.

| Key | What was read | Rows |
| --- | --- | --- |
| fermi1984 | entry 2HHB, human haemoglobin without oxygen | 574 of `backbone.csv`, 172 of `atoms.csv` |
| shaanan1983 | entry 1HHO, human haemoglobin with oxygen, the biological assembly | 574 of `backbone.csv`, 172 of `atoms.csv` |

The positions are those of the entries. The chains of the second half of 1HHO were named C and D, and the helices of 2HHB were used for both, as the head of `fetch.py` says.
