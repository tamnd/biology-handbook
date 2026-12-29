# How to cite the data

Biology 3.0, data set `M2/citrate-synthase`: positions of atoms from two entries of the Protein Data Bank, read on 2026-12-29. Cite the structure papers below. The key is the name of the file in `refs/`.

| Key | What was read | Rows |
| --- | --- | --- |
| liao1991 | entry 5CSC, citrate synthase of chicken heart, open form, turned onto 5CTS | 858 of `backbone.csv` |
| karpusas1990 | entry 5CTS, the same enzyme, closed form, with oxaloacetate and carboxymethyl-CoA | 429 of `backbone.csv`, all of `atoms.csv` |

The positions are those of the entries. The rows of 5CSC were moved as one body, as the head of `fetch.py` says.
