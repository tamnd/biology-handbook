# Data

This folder holds the data of the data labs and of the figures that use measured data ([docs/plan/44-numbers-and-data.md](../docs/plan/44-numbers-and-data.md)). Each data set has its own folder, `data/<code>/<name>/`, with the code of the volume that uses it first. A later volume reads the same folder and does not copy it.

## A data set

| File | What it holds |
| --- | --- |
| `fetch.py` | The download, with the address, the query and the date. It is slow, it keeps what it has, and it filters on the licence when each record has its own licence |
| `SHA256SUMS` | The checksum of each file |
| `LICENSE.md` | The licence, the page where it was read, and `licence_checked_on` with the date |
| `CITATION.md` | How to cite the data, the number of the release, and the papers that made it |
| `extract/` | A small extract, under 2 MB, so that the lab works with no network |

The extract is the default of every lab, because a server can be down on the day of a class. The full download stays out of git. A request to a server names the project tool only, and never a person or an address.

A record in `refs/` cites the paper behind the data. A single number that the text prints goes in `numbers.yaml` with its organism, condition and source.

## The first data sets

There is no data set here yet. This is the list of the plan. "Confirm" means that a person reads the licence again before the first download.

| Data set | Terms | Volumes |
| --- | --- | --- |
| Counts of peas by Mendel, typed from the paper of 1866 | facts, with the citation | S13, G1 |
| Finches of Daphne Major, 40 years (Dryad) | CC0 | E1 |
| The long-term experiment with *Escherichia coli* (Dryad) | CC0 | E1, E12 |
| Peppered moths and birds (Dryad) | CC0 | S15, E1 |
| GBIF records of Viet Nam | CC0, CC BY or CC BY-NC, for each record | L5, L8 |
| Photographs of iNaturalist | for each photograph | S10, A1 |
| Marine records of OBIS | CC0, CC BY or CC BY-NC, for each record | L4 |
| Paleobiology Database | CC BY 4.0 | E4 |
| PREDICTS, corrected release of 2016 | CC BY-NC 4.0, confirm | L3 |
| Open Tree of Life | CC0 | E3, E15 |
| Allele frequencies of gnomAD | CC0, confirm | G4 |
| 1000 Genomes, one region | open, cite the project | E2 |
| One gene in many species (ENA, GenBank) | open | G3, E3 |
| Reviewed entries of UniProt | CC BY 4.0 | M1 |
| Structures of the PDB and predictions of AlphaFold DB | CC0; CC BY 4.0 | M3 |
| BRENDA | CC BY 4.0 | M1, M5 |
| BioModels | CC0 | F5, T1 |
| NeuroMorpho.Org | CC BY 4.0 | N1 |
| DANDI, one recording | CC0 or CC BY 4.0 | N4 |
| CELLxGENE, one tissue | CC BY 4.0 | G3, G12 |

## What this folder never holds

- **Data that others may not copy.** KEGG, GISAID, TimeTree, raw records of eBird, a bulk copy of the Red List, SABIO-RK, TRY, the Allen atlases and UK Biobank. The text links to them and says what they are. A lab on viruses starts from GenBank. A figure of a pathway starts from Reactome and Rhea, and never from a map of KEGG.
- **A copy of BioNumbers.** The text cites one entry at a time, with the paper behind it.
- **Human data behind an application,** and any file with one row for each patient. Open genomes and public survey files made for this use are the only exceptions.

## Data about people

- The labs use summary data: frequencies, associations and medians.
- No lab looks for the name of a person in a data set, and the text says why.
- The first lab with human data stands next to a page on consent, privacy and past harm (F11).
- A group of people has the name that the study gives to its samples. A cluster in genetic data is never called a race.

## Old experiments

The numbers of an old paper are facts, so the book may type them again with a citation. The scans and the drawings can still have an owner, so the book draws its own figures. The `CITATION.md` of such a set gives the page of each table.
