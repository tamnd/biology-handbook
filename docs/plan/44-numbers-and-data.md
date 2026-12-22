# Numbers and data

This file gives the rules for every number, name, data set and found image in Biology 3.0. Decision K8 says that each number has its organism and its condition, K15 that real data is kept and cited, and K12 that pictures are many and honest. The facts about sources and licences come from [part 5 of the research](research/5-data-and-images.md), read on 2026-12-22. A term marked "confirm" there is read again by a person before the first download.

## Why a biological number is different

Physics has CODATA: one body that weighs all measurements of a constant and gives one value with an uncertainty. We found no such body for biology in general, and there is a reason. A number of biology depends on the species, the tissue, the age, the temperature and the method. "The size of a cell" has no single value. The old line "ten bacteria for each human cell" stood in books for decades, and a study of 2016 replaced it with about 38 trillion bacteria and about 30 trillion human cells for a man of 70 kg, with a wide spread between people. So a number here is a small record, not a constant.

## Two files of numbers

| File | What it holds | How the text writes it |
| --- | --- | --- |
| `constants.yaml` | Physical constants, with the values of the file of Physics 3.0 (CODATA 2022) | `\const{R}` |
| `numbers.yaml` | Measured numbers of living things | `\num{ecoli-length}` |

Each entry of `numbers.yaml` has these fields:

| Field | Meaning | Needed |
| --- | --- | --- |
| `id` | The name in the text | Yes |
| `value`, `low`, `high`, `unit` | The typical value and the range | A range or a value, and the unit |
| `organism` | An entry of `organisms.yaml` | Yes |
| `tissue`, `condition` | The cell type or tissue; the medium, the temperature, the age | The condition is needed when the number depends on it |
| `method`, `year` | How and when it was measured | Yes |
| `source` | A key of `refs/`, with the DOI | Yes |
| `bnid` | The number of the entry in BioNumbers, when it has one | No |
| `grade` | `measured`, `estimated` or `rule of thumb` | Yes |
| `use` | The volumes that use it, written by `bhb` | Written by the tool |

`bhb check` fails on an entry with no organism or no source. The text gets the value with the decimal mark of the language, and the web page shows the full record on a tap. BioNumbers has no licence on its site and asks for a citation, so the book takes single numbers with their BNID, reads the paper behind each one, and never copies the collection.

F1 Biology by the Numbers is the home of the skill: sizes, times, energies, counts, and the estimate as a way to test a claim. `numbers.yaml` reaches its full size with that volume (v0.9.0).

## Quantities, units and rounding

`quantities.yaml` lists the quantities of the models with their symbols and dimensions, as in Physics 3.0, and the units check of `bhb` reads it on every displayed equation and every worked example.

1. SI units with prefixes. Other units appear where the field uses them, with the conversion at first use: the dalton, the molar (M) and its prefixes, the base pair, the degree Celsius, the millimetre of mercury for blood pressure, the calorie only on food labels.
2. A concentration always has its unit. The Vietnamese text explains M and mol/L together, because school books use mol/L.
3. A rate says "for each what": for each second, each cell, each generation, each person in a year.
4. A result has the figures that the inputs allow. Most numbers of biology have one or two.
5. A count of something alive gives its spread when the source gives it. A mean with no spread is marked.

## Uncertainty and statistics

F4 Experiments and Statistics is the home: variation between individuals, samples, the design of an experiment with controls, the difference between a standard deviation and a standard error, effect sizes with intervals, and what a p value does and does not say. Every plot with bars says what the bars are. A plot of fewer than about ten individuals shows each individual. A data lab reports the effect and its interval first and the test second.

A picture of data says whether the points are different animals, different cells of one animal, or repeats of one measurement. This one habit removes a common error of the field.

## Names

Each list of names has one pinned version for an edition of the handbook. `nomenclature.yaml` holds the versions, and the colophon of each book prints them.

| Names of | Authority | Version on 2026-12-22 |
| --- | --- | --- |
| Animals | The code of the ICZN | 4th edition, with its amendments |
| Algae, fungi, plants | The Madrid Code | 18th code, 2025 |
| Bacteria and archaea | The code of the ICNP; the SeqCode for uncultured ones | 2025 Revision |
| Viruses | The ICTV | List MSL41 |
| Species, as a check | Catalogue of Life; the NCBI Taxonomy for the numbers | Release of 4 December 2026; the taxonomy date in `EDITION` |
| Human genes | HGNC | The download date |
| Enzymes | The numbers of the IUBMB, from the Expasy file (CC BY 4.0) | The file date |
| Gene function | Gene Ontology | The release date |
| Human anatomy | Terminologia Anatomica 2 | 2019 |

1. A species is written with its common name first, then its scientific name once in each chapter. `organisms.yaml` gives both, in English and Vietnamese.
2. Gene symbols follow the style of the species: *TP53* in people, *Trp53* in mice. `molecules.yaml` gives the form.
3. When a name has changed, the entry keeps the old name, because the reader meets it in older books.
4. The licence of Terminologia Anatomica 2 seems to allow no changed versions. The book may use its Latin terms one by one, but the Vietnamese anatomy glossary is our own work, from school books and from a medical reader.

## Data sets

Each data lab has a folder `data/<code>/<name>/`, as in Physics 3.0:

| File | What it holds |
| --- | --- |
| `fetch.py` | The download, with the address, the query and the date; it is slow, it caches, and it filters on the licence field when each record has its own licence |
| `SHA256SUMS` | The checksum of each file |
| `LICENSE.md` | The licence, the page where it was read, and `licence_checked_on` |
| `CITATION.md` | How to cite the data, its release number, and the papers that made it |
| `extract/` | A small extract (under 2 MB) in the repository, so that the lab works with no network |

The extract is the default of every lab. In one day of checks, several well-known servers did not answer, and several blocked a script. A lab that needs a live server is a lab that fails in class.

### The first twenty data sets

| Data set | Terms | First lab | Volume |
| --- | --- | --- | --- |
| Mendel's counts of peas, typed again from the paper of 1866 | Facts, with the citation | Ratios and chance | S13, G1 |
| Finches of Daphne Major, 40 years (Dryad) | CC0 | Selection in one lifetime | E1 |
| The long-term experiment with *E. coli* (Dryad) | CC0 | A curve of fitness | E1, E12 |
| Peppered moths and birds (Dryad) | CC0 | Who gets eaten | S15, E1 |
| GBIF records of Viet Nam | CC0, CC BY, CC BY-NC | Species near home; the bias of a map | L5, L8 |
| Photographs of iNaturalist | For each photo | Sort living things and use a key | S10, A1 |
| OBIS marine records | CC0, CC BY, CC BY-NC | Life by depth | L4 |
| Paleobiology Database | CC BY 4.0 | Diversity through time | E4 |
| PREDICTS, corrected release of 2016 | CC BY-NC 4.0, confirm | Land use and species | L3 |
| Open Tree of Life | CC0 | Read a large tree | E3, E15 |
| gnomAD allele frequencies | CC0, confirm | Rare variants, Hardy-Weinberg | G4 |
| 1000 Genomes, one region | Open, cite | Populations | E2 |
| One gene in many species (ENA, GenBank) | Open | Align and build a tree | G3, E3 |
| UniProt reviewed entries | CC BY 4.0 | What proteins do | M1 |
| PDB and AlphaFold DB | CC0; CC BY 4.0 | A structure and a prediction, side by side | M3 |
| BRENDA | CC BY 4.0 | Enzyme constants | M1, M5 |
| BioModels | CC0 | Check our Go simulations against published models | F5, T1 |
| NeuroMorpho.Org | CC BY 4.0 | The shapes of neurons | N1 |
| DANDI, one recording | CC0 or CC BY 4.0 | Spikes and noise | N4 |
| One tissue of CELLxGENE | CC BY 4.0 | Cell types from expression | G3, G12 |

### What the repository never stores

KEGG, GISAID, TimeTree, raw eBird records, a bulk copy of the Red List, SABIO-RK, TRY, the Allen atlases, UK Biobank, and any human data behind an application. The book links to them and says what they are. A virus lab starts from GenBank. A pathway figure starts from Reactome and Rhea, and never from a KEGG map.

### Data about people

1. The book uses summary data: frequencies, associations, medians. It has no file with one row for each patient, apart from open genomes and public survey files made for this use.
2. No lab tries to find who a person in a data set is, and the text says why.
3. The first lab with human data stands next to a page on consent, privacy and past harm (F11).
4. Groups of people are named as the study names its samples. A genetic cluster is never called a race (K18).

### Old experiments

The numbers of an old paper are facts, and the book may type them again with a citation. The page scans and the drawings can still have an owner, so the book draws its own figures. This is a working rule, not legal advice. Mendel is typed from the German text.

The famous curve of lynx and hare is a lesson of its own. Many books show it as a clean count of two populations. The numbers come from fur sales and later from questionnaires, joined into one line. L2 teaches the curve together with this history, and asks the reader what the line really counts.

## Real images

A drawing of our own is the first choice. A found image is used where only a real picture will do: a micrograph, a photograph of an organism, a historic plate.

| Licence of the image | Shown unchanged, with its notice | Cropped, labelled or merged into a figure of ours |
| --- | --- | --- |
| Public domain, CC0, CC BY, CC BY-NC, CC BY-NC-SA | Yes | Yes |
| CC BY-SA | Yes | No |
| CC BY-ND, CC BY-NC-ND | Yes | No |
| "Free for education", all rights reserved, no licence page | No | No |

Each image has a sidecar with the file, the title, the author, the page of the source, the licence, the date of the check, and whether it was changed. `bhb` writes the list of credits of each book from the sidecars. The build fails when a field is missing, when a licence with ND or a CC BY-SA image is marked as changed, or when a micrograph has no scale bar.

| Order | Sources |
| --- | --- |
| 1 | Our own scripted figures |
| 2 | One set of terms: Health Icons, the paintings of David Goodsell at PDB-101, Servier Medical Art, NIH BioArt, BodyParts3D (the archive copy), NASA |
| 3 | The same licence as ours: figures of OpenStax, the NIGMS gallery, newer works of the Biodiversity Heritage Library |
| 4 | With a filter on each file: old plates of the Biodiversity Heritage Library, CDC PHIL, PhyloPic, Bioicons, SciDraw, iNaturalist, Smithsonian Open Access, EMPIAR, the BioImage Archive, Wikimedia Commons |
| Never | BioRender, KEGG maps, the Allen atlases, scans of textbooks, a picture found by a search engine with no licence page |

A person looks at each image of disease or anatomy before it enters a school volume. OpenStax does not allow its books in language models without permission, so no tool or agent of this project reads OpenStax text. A person may take one of its figures by hand, with the credit.

## Tools that draw data

Every figure comes from a program in the repository with fixed versions. RDKit draws small molecules as SVG. ggtree or ETE draws trees in the build. Mol* and 3Dmol.js show structures in the browser, igv.js genomes and Cytoscape.js networks. Pathway figures use the symbols of SBGN, so that one symbol has one meaning in all volumes. Text in a figure stays text, so that the Vietnamese version needs only a file of labels. Tools with a GPL or AGPL licence run in the build and do not ship with the site.

## Papers that change

Biology corrects itself, and a book must follow. `refs/` keeps the DOI of each paper. Before each release, `bhb` asks Crossref and Europe PMC whether a cited paper was corrected or retracted, and the release stops on a new retraction until a person reads it. A main claim that rests on one paper is marked in its `evidence` block. F20 has a chapter on how biology corrects itself, with real cases.

## Rules

1. No number typed by hand that a registry can give.
2. No measured number without organism, condition and source.
3. No data set and no image without a licence that a person has read.
4. A release number for every database, because most of them change several times a year.
5. All licences are read again once a year. Some became more open and some less in the past two years.
6. A lab works offline from its extract.
