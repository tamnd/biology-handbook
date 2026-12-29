# How to cite the data

Biology 3.0, data set `M1/fold-coordinates`: positions of atoms from six entries of the Protein Data Bank, read on 2026-12-29. Cite the structure papers below. The key is the name of the file in `refs/`.

| Key | What was read | Rows |
| --- | --- | --- |
| watson1969 | entry 1MBN, myoglobin of the sperm whale | 153 of `backbone.csv`, 57 of `atoms.csv`, all of `myoglobin.csv` |
| park2006 | entry 2DN2, human haemoglobin without oxygen | 574 of `backbone.csv`, 172 of `atoms.csv` |
| muller1996 | entry 4AKE, adenylate kinase without substrate, turned onto 1AKE | 214 of `backbone.csv` |
| muller1992 | entry 1AKE, adenylate kinase with an inhibitor | 214 of `backbone.csv`, 57 of `atoms.csv` |
| lawson1991 | entry 1FHA, human ferritin, and its 24 turns | 172 of `backbone.csv`, all of `ferritin-turns.csv` |
| improta1996 | entry 1TIT, one domain of human titin, first model | 89 of `backbone.csv` |

The positions are those of the entries. The rows of 4AKE were moved as one body, as the head of `fetch.py` says.
