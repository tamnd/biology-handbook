# 5. Data, numbers and images

All checks were made on 2026-12-22. A count with no date is a live count from that day. The mark (x) means that the page itself blocked our script or needs a browser, so the fact comes from a search extract or a second source. Read the page by hand before the first download from any source marked (x).

The book is CC BY-NC-SA. "Extract" below means a small file (under 2 MB, as in the Physics 3.0 data labs) that we store in the repository and give to the reader. The word has four values:

- **Yes**: CC0, public domain, CC BY or CC BY-NC. Name the source and keep the licence note.
- **Own licence**: the file is CC BY-SA. It may sit in its own folder under its own licence, but we may not mix it into a CC BY-NC-SA work.
- **Per record**: each record has its own licence. The fetch script must filter on that field.
- **No**: link to it, or let the reader fetch it. Store nothing.

## 5.1 Sequences, proteins and structures

| Source | What it holds and size | Access | Licence or terms | Extract |
|---|---|---|---|---|
| INSDC (GenBank, ENA, DDBJ) | All public sequence data, over 75 PB, doubles about every 2.5 years. GenBank alone had 34 trillion bases in 4.7 billion sequences (2025 paper) | ENA and NCBI APIs, bulk | INSDC policy: free and unrestricted access, no licence limits on records | Yes |
| SRA | Raw reads. Over 28 million data sets had a taxonomic profile in an October 2026 paper | Cloud copies, ENA | As INSDC. Human reads can be under controlled access | Yes, non-human first |
| RefSeq, Taxonomy | Curated reference sequences; the name tree that the NCBI databases use | NCBI Datasets, E-utilities | US government works are free of copyright in the US; NLM warns that some content belongs to others | Yes |
| GEO | Over 200,000 studies, 6.5 million samples (2024 paper) | E-utilities, bulk | As above, the submitter may hold rights | Per record |
| dbSNP | 1.1 billion unique variants (2025 paper) | API, bulk | As above | Yes |
| ClinVar | Over 3 million variants from over 2,800 organizations (2025 paper) | API, bulk | As above | Yes, with a "not medical advice" note |
| Ensembl | Release 116. The new site has 8,185 genomes, plan 33,317 by the end of 2026 | REST, bulk | No restriction on data or images from Ensembl itself; code is Apache 2.0 | Yes |
| UniProt | Release 2026_04: 576,073 reviewed and 153,646,132 unreviewed entries | REST, bulk | CC BY 4.0 | Yes |
| InterPro with Pfam | InterPro 110.0, 54,922 entries | REST, bulk | CC0 | Yes |
| PDB | 264,843 experimental structures | REST, bulk | CC0 | Yes |
| EMDB | 65,822 maps (16 December 2026) | REST, bulk | Core archive of the wwPDB, whose data policy is CC0 | Yes, but maps are large |
| EMPIAR | Raw electron microscopy images | Bulk, API | CC0 | Yes, crop first |
| AlphaFold DB | Over 260 million predicted structures, model version 6 | API, bulk, Google Cloud | CC BY 4.0. The new kinase predictions (December 2026) are CC BY-NC 4.0 (x) | Yes |
| ESM Atlas | Predicted structures from metagenomes | The old address now leads to a new Biohub page | The original data set is CC BY 4.0. Terms of the new atlas not read | Not at first |

**What this means for Biology 3.0.** Molecular biology is the easy case. The main archives are CC0, CC BY or free of limits, and each has an API that needs no key. We can store one gene, one protein family and one structure for each lab. Pin the release number (for example "UniProt 2026_04") in the data note, because UniProt changes several times a year. www.ncbi.nlm.nih.gov blocked our script address during this check, so the fetch scripts must be slow, must cache, and must have ENA, UniProt or Ensembl as a second route.

## 5.2 Pathways, enzymes and models

| Source | What it holds and size | Licence or terms | Extract |
|---|---|---|---|
| KEGG | 588 pathway maps, 28,669 orthology groups, 12,582 reactions | Copyright. The site is free for academic users to browse. Offering a service needs a paid licence. The owner says that it is "not a public database" | **No** |
| Reactome | Release 99, curated human pathways | Data CC0; icons and illustrations CC BY 4.0 (x) | Yes |
| Rhea | Release 143, 19,005 unique reactions | CC BY 4.0 | Yes |
| BRENDA | Release 2026.1, about 5.8 million data points on 112,288 enzymes | CC BY 4.0 | Yes |
| SABIO-RK | 76,973 kinetic entries from 8,149 papers (September 2026) | Own licence: non-commercial research and academic use (x) | **No** |
| BioModels | 1,096 curated and 1,717 other models | CC0 | Yes |
| BiGG 2026 | 4,881 genome-scale metabolic models | "Freely available"; the old site limits use to non-profit | Not until the new terms are read |
| STRING | Release 12.5, protein networks | CC BY 4.0, images too | Yes |
| BioNumbers | Over 4,500 properties in the 2009 paper; no newer count found | No licence on the site. It asks for a citation with the BNID number | Single numbers with BNID, no bulk copy |

**What this means for Biology 3.0.** Never copy or trace a KEGG map. Draw our own pathway figures from Reactome (structure) and Rhea (balanced equations). Take kinetic constants from BRENDA, and cite the paper behind each constant. BioModels lets us test our Go simulations against published models: entry BIOMD0000000020 is the 1952 Hodgkin-Huxley squid axon.

## 5.3 Human variation, expression and health

| Source | What it holds and size | Licence or terms | Extract |
|---|---|---|---|
| 1000 Genomes | Open genomes, over 80 million variants | No embargo, cite; EMBL-EBI terms | Yes |
| gnomAD | v4.1: 730,947 exomes and 76,215 genomes, frequencies only | CC0 for the primary data (x) | Yes |
| GWAS Catalog | 1,213,683 associations (8 December 2026) | EMBL-EBI terms; summary statistics are CC0 unless stated | Yes |
| UK Biobank | About 500,000 people | Contract. No participant data may leave approved hands (x). Access closed in 2026 after a leak; a reopening was planned in October (x) | **No** |
| dbGaP and controlled TCGA | Genomes and records of named studies | Access by application only | **No** |
| TCGA open tier (GDC) | Cancer data without identity | NIH data sharing policy: no attempt to identify people, acknowledge the source | Summary tables only |
| GTEx | Expression in 54 tissues from 948 donors (v8) | Own terms on the portal. Third-party copies say reuse is free with a notice (x) | Medians only, after a person reads the terms |
| ENCODE | Over 23,000 functional genomics experiments | Free to download, analyze and publish without restriction | Yes |
| Human Cell Atlas | 70.9 million cells, 11,300 donors | CC BY 4.0 for the sets in the current release | Yes |
| CELLxGENE | Single-cell sets with one format | CC BY 4.0; no re-identification | Yes |
| Human Protein Atlas | Version 26, protein maps and images | CC BY 4.0 for its own parts | Yes |
| DepMap | Cancer cell dependencies | Older releases CC BY 4.0; newer ones seem to be limited (x) | Only a release up to 24Q4 |
| NHANES, CDC | US health survey, public files | Said to be public domain; use for statistics only, no re-identification (x) | Yes, after a person reads the agreement |
| WHO | Health statistics, open API | World Health Statistics 2026 is CC BY-NC-SA 3.0 IGO (x). The licence of the API data was not read | Link first |
| Our World in Data | Charts and tables | Own work CC BY; third-party data keep their own licence | Per record |
| FAOSTAT | Food and farming | CC BY 4.0 plus database terms (x) | Yes, after a check |
| Nextstrain | Phylogenies of pathogens | Code AGPL-3.0 or MIT; screenshots CC BY 4.0 | Only builds from open (GenBank) data |
| GISAID | Virus genomes | Registered users only; share only with other registered users | **No** |

**What this means for Biology 3.0.** Use summary data (allele frequencies, associations, medians) and never a file with one row for each patient, except NHANES public files and open genomes such as 1000 Genomes. Virus labs must start from GenBank, not GISAID. A page on data ethics belongs next to the first human data lab. The UK Biobank leak of 2026 is a real case for it.

## 5.4 Ecology, evolution and the living world

| Source | What it holds and size | Licence or terms | Extract |
|---|---|---|---|
| GBIF | 3.92 billion occurrence records; 1,494,223 in Vietnam | 2.76 billion CC BY, 686 million CC BY-NC, 478 million CC0 | Yes |
| iNaturalist | 406 million observations; 40.8 million have a CC BY or CC0 photo | Set by each observer | Per record |
| eBird | Over a billion bird records | Non-commercial; raw data may not be passed on (x) | **No** raw data |
| OBIS | 247 million marine records, 168,941 species | CC0, CC BY or CC BY-NC | Yes |
| Movebank | 12.2 billion locations, 1,728 taxa | Set by each study; many need permission | Per record |
| PREDICTS | 4.3 million measurements of land-use effects in two releases | First 2016 release CC BY 4.0, now replaced; corrected version 1.1 CC BY-NC 4.0; 2022 additions non-commercial (x) | Yes |
| BioTIME 2.0 | 708 studies, 11,989,233 abundance records, 1874 to 2023 (x) | Data licence not confirmed | Not yet |
| TRY | Plant traits, sent on request | Terms not read | **No** |
| COMPADRE and COMADRE | 9,178 plant matrices (812 species) in version 6.26.3.0; 3,548 animal matrices (445 species) in version 4.26.4.0 (x) | CC BY-SA 4.0 | Own licence |
| Paleobiology Database | Fossil occurrences | Site says CC BY 4.0; the API header says CC0. Follow the stricter one | Yes |
| Open Tree of Life | Version 16.1, 2,385,875 tips, 1,931 source studies | CC0 where the source has no older limit | Yes |
| TimeTree 6 | Divergence times, about 208,700 species | Personal research and teaching. No redistribution of the data or of changed versions | **No** |
| TreeBASE | Published trees | The site gave a server error on the day | Not usable now |
| IUCN Red List | 175,909 species assessed, over 49,500 threatened (2026-1) (x) | Non-commercial; no reposting of the data set | **No** bulk; cite totals |
| Dryad | 73,671 data sets | CC0 | Yes |
| Zenodo | 8.1 million records | Set for each record | Per record |

**What this means for Biology 3.0.** GBIF gives a Vietnamese reader data from home: a lab on birds, orchids or insects in one province is possible now. Of the Vietnam records 80 percent are CC BY and 8 percent are CC0. For divergence times, quote the original papers and not TimeTree tables. For population matrices, keep the COMPADRE file in its own folder with its own CC BY-SA notice.

## 5.5 Nervous systems and cells in pictures

| Source | What it holds and size | Licence or terms | Extract |
|---|---|---|---|
| Allen Brain Atlas | Mouse and human brain maps | Own terms: non-commercial use, with a clause on improvements. Not a CC licence | **No**; link |
| FlyWire | Whole adult fly brain, 139,255 neurons, about 50 million synapses | The connectivity release on Zenodo is CC BY 4.0 (10.6 GB). User edits on the site are CC BY-NC 4.0 | Yes, from Zenodo |
| MICrONS | Mouse visual cortex, over 200,000 cells, 0.5 billion synapses | Citation policy found, no data licence found | Not yet |
| NeuroMorpho.Org | 495,348 neuron shapes (version 8.8) | CC BY 4.0 | Yes |
| DANDI | 1,262 sets, 3.6 PB of recordings | CC0 or CC BY 4.0 | Yes |
| WormAtlas | Anatomy of *C. elegans* | Terms not found | **No**; link |
| CeNGEN | Gene expression of all 302 worm neurons | No licence on the pages read | Not yet |
| BioImage Archive | Over 11 PB of biological images | New sets CC0 or CC BY 4.0; imported ones may differ | Per record |

**What this means for Biology 3.0.** The neuroscience part can use real data at once: a neuron from NeuroMorpho, a voltage trace from DANDI, and a small circuit from the FlyWire release. Do not take pictures from the Allen atlases.

## 5.6 Data behind the classic experiments

The numbers in an old paper are facts and we may retype them into our own table with a citation. The page scans and figures are another matter: an old journal can still hold rights. So retype numbers and redraw figures. This is our working rule, not legal advice.

| Experiment | Where the numbers are | Status |
|---|---|---|
| Mendel, peas, 1865 | Full English text at MendelWeb. Seed form: 5,474 round and 1,850 wrinkled (2.96 to 1). Seed colour: 6,022 yellow and 2,001 green (3.01 to 1). The first ten plants of each test are listed | Retype. Rights in the English translation not checked, so translate from the German |
| Michaelis and Menten, 1913 | Full translation by Johnson and Goody, Biochemistry 2011, supporting information | Retype the rate tables. Do not copy the translation |
| Luria and Delbrück, 1943 | Genetics 28:491, free to read in PMC | Not in the open access set. Retype the culture counts |
| Hodgkin and Huxley, 1952 | J Physiol; BioModels BIOMD0000000020 | Model file is CC0 |
| Meselson and Stahl, 1958 | PNAS 44:671, free to read in PMC | Not in the open access set. Redraw the bands as a simulation |
| Lynx and hare pelts | The 1900 to 1920 table is in the Stan case study, which traces it to lecture notes and then to a textbook | Weak chain of sources, see below |
| Peppered moth | Majerus predation experiment, paper CC BY, Dryad 10.5061/dryad.962262h9 | CC0 |
| Darwin's finches | 40 years on Daphne Major, Dryad 10.5061/dryad.g6g3h (102 kB) | CC0 |
| Long-term evolution experiment | Fitness over 50,000 generations, Dryad 10.5061/dryad.0hc2m (752 kB, CSV and R script); to about 60,000 in 10.5061/dryad.gd3dq (x) | CC0 |

**A warning on lynx and hare.** Many books print this curve as a clean count of two populations. It is not. Later papers say that the hare numbers after 1903 come from questionnaires, not pelts, and that sales years were mixed (x). The chapter should teach this. It is a good lesson in asking where a number comes from. A cleaner second set exists: the Dryad set 10.5061/dryad.684s1 (CC0) on the ten-year hare cycle.

**What this means for Biology 3.0.** The finch, moth and evolution sets are small and CC0. They fit the 2 MB rule with no cutting. They should be the first three evolution labs. Mendel's counts are the first statistics lab for a young reader: ten plants, two columns, one ratio.

## 5.7 Is there a "CODATA of biology"?

We found none. CODATA evaluates all measurements of a physical constant and publishes one recommended value with an uncertainty. We found no body that does this for biology in general. That is the result of one search and our reading, not a proof. The nearest things are:

- **BioNumbers**: a hand-made collection. It gives ranges and sources, but no recommended value.
- **ICRP Publication 89** (2002): reference values for the human body at six ages and both sexes, made for radiation protection.
- **JCTLM**: a database of reference materials and methods for clinical laboratories (x).
- **STRENDA**: rules for reporting enzyme data. It improves the reports, it does not choose values.

There is a deeper reason. A biological number depends on species, tissue, age, temperature and method. The count of human cells shows it: a 2016 paper replaced the old "10 bacteria for each human cell" with about 38 trillion bacteria against about 30 trillion human cells for a 70 kg reference man, and its preprint gave a 52 percent spread between people.

**What this means for Biology 3.0.** Physics 3.0 can store a value and an uncertainty. Biology 3.0 needs more fields. In `constants.yaml` each number should have: value, low, high, unit, organism, tissue or cell type, condition, method, year, source DOI, BNID if there is one, and a grade (measured, estimated, rule of thumb). The build should refuse a number without an organism and a source. Physical constants come from the Physics 3.0 file, not from BioNumbers.

## 5.8 Names: who decides and which version

| Subject | Authority and current version | Licence |
|---|---|---|
| Animals | ICZN Code, 4th edition, in force since 1 January 2000, amended up to Declaration 47. We found no fifth edition | All rights reserved on the Code; the ICZN site content is CC BY |
| Algae, fungi, plants | Madrid Code (18th), published 21 July 2025, free online (x) | Cite and link |
| Prokaryotes | ICNP, **2025 Revision**, published in IJSEM in 2026. It replaces the 2022 Revision | Cite and link |
| Uncultured prokaryotes | SeqCode registry, 3,446 names validly published | CC BY 4.0 |
| Viruses | ICTV, MSL41, posted 20 March 2026: 17,554 species, 4,149 genera, 427 families, 10 realms | CC BY 4.0 |
| Human genes | HGNC, over 44,400 symbols, over 19,250 for protein-coding genes | CC0 |
| Enzymes | IUBMB list through ExplorEnz, release 2026.12 | Copyright IUBMB. The Expasy ENZYME file is CC BY 4.0 |
| Species list | Catalogue of Life, Base release of 4 December 2026, 5,470,051 names, just over 85 percent of known living species | CC BY |
| Gene function | Gene Ontology, versioned releases | CC BY 4.0 |
| Human anatomy | Terminologia Anatomica 2 (2019, approved 2020) (x) | **CC BY-ND 4.0** (x) |

**What this means for Biology 3.0.** Fix one version of each list in `nomenclature.yaml` and show it in the colophon. Use the 2025 Revision for bacteria: many pages still cite 2022. For enzymes, build the table from the Expasy file, not from the IUBMB text. By that licence, Terminologia Anatomica does not allow changed versions without consent. So we may use its Latin terms one by one as names, but we must not publish a Vietnamese translation of the list. The Vietnamese anatomy glossary must be our own work, or we must ask for permission.

## 5.9 Images: what we may use

First the rule, from the Creative Commons FAQ and list of compatible licences. **Adapting** an image (crop with labels, redraw, merge into our figure) and **including** it unchanged are different cases.

| Licence of the image | Include unchanged, with its own notice | Adapt into our CC BY-NC-SA figure |
|---|---|---|
| Public domain, CC0 | Yes | Yes |
| CC BY | Yes | Yes |
| CC BY-NC | Yes | Yes |
| CC BY-NC-SA | Yes | Yes |
| CC BY-SA | Yes | **No**. The new figure must be CC BY-SA |
| CC BY-ND, CC BY-NC-ND | Yes | **No** |
| "Free for education", all rights reserved | No, ask first | No |

| Source | What it gives | Licence | Verdict |
|---|---|---|---|
| Wikimedia Commons | 151.7 million files | Free licences only, no NC or ND; many are CC BY-SA | Safe if we filter by file |
| Biodiversity Heritage Library | Old plates of plants and animals | Public domain when marked so (US rule: 95 years); newer works mostly CC BY-NC-SA 4.0 | Safe, both kinds fit |
| PDB-101, Goodsell, Molecule of the Month | Painted cells and molecules | Images CC BY 4.0. The Molecule of the Month text is copyrighted | Safe, images only |
| Servier Medical Art | Medical drawings | CC BY 4.0 | Safe |
| NIH BioArt | Over 2,000 vector drawings | Free for any use; attribution depends on the entry | Safe, keep the entry number |
| NIGMS gallery | Cell and molecule images | CC BY-NC-SA 3.0 | Safe |
| Health Icons | Health icons | CC0 | Safe |
| PhyloPic | 13,370 silhouettes | From public domain to CC BY-NC-SA, for each image | Safe without the CC BY-SA ones |
| Bioicons | 2,829 icons | From CC0 to CC BY-SA, for each icon | Same filter |
| SciDraw | Animal and laboratory drawings | CC BY 4.0 or CC0, for each drawing (x) | Safe after a look at each |
| BodyParts3D | 3D meshes of human organs | **CC BY 4.0** in the archive (page updated 2025-02-27). An older page still says CC BY-SA 2.1 Japan | Safe from the archive copy |
| OpenStax Biology 2e, Anatomy and Physiology 2e | Teaching figures for school and first-year university | CC BY-NC-SA 4.0, the same as ours. Some figures have other owners | Safe with credit |
| CDC PHIL | Pathogens, disease, field work | Each image is marked public domain or copyrighted | Safe if marked public domain |
| iNaturalist | Photos of living things | For each photo | Safe if CC0, CC BY, CC BY-NC or CC BY-NC-SA |
| Smithsonian Open Access | Over 2.8 million images at the 2020 launch | CC0 for the open access set | Safe if marked CC0 |
| NASA | Earth and life from space | In general no US copyright; no logos | Safe |
| EMPIAR, BioImage Archive | Raw micrographs | CC0; CC0 or CC BY 4.0 for new sets | Safe |
| Image Data Resource | Microscopy sets | Site content CC BY 4.0; each study has its own | Check each study |
| Cell Image Library | Micrographs | For each image, from public domain to copyrighted | Check each image |
| BioRender | Ready drawings | No open reuse; readers may not extract or reuse the parts | **Do not use** |
| KEGG maps, Allen atlas, textbook scans | | Own terms | **Do not use** |

Two points need a decision by the owner:

1. OpenStax states that its books may not be put into large language models without written permission. If agents write our text, do not feed them OpenStax chapters. Take single figures by hand, with credit.
2. Our figures under CC BY-NC-SA cannot go to Wikimedia Commons, which refuses NC licences. If we want Vietnamese Wikipedia to use them, release our own drawings under CC BY as well.

**What this means for Biology 3.0.** Draw most figures ourselves and use found images only where a real photograph matters. Keep one `credits.yaml` with a line for each image: file, title, author, source URL, licence, date of check, changed or not. The build must stop when a line is missing, when a licence is ND and "changed" is true, or when a CC BY-SA image is part of a composed figure. For a young reader's page on disease or anatomy, a person must look at each image first; PHIL itself warns that some of its pictures are unsuitable for children.

## 5.10 Programs that draw biology

As a rule, the licence of a program covers the program and not the picture that it makes. It matters when we ship the program inside the website. MIT, BSD and Apache tools are simple to ship. GPL and AGPL tools are better kept as build tools on the server.

| Task | Tool (version, licence) | Use for us |
|---|---|---|
| 3D molecules in the browser | Mol* 5.14.0 (MIT); 3Dmol.js 3.0.0 (BSD-3); NGL (MIT) | Mol* for structures, 3Dmol.js for small widgets |
| 3D molecules, still pictures | PyMOL open source (own permissive licence); Molecular Nodes 520.3.0 for Blender (GPL-3.0) | PyMOL for scripted figures, Blender for a few large plates |
| 3D molecules, desktop | ChimeraX (free for non-commercial use only) | Avoid in the build |
| Sequences and structures in code | Biopython 1.89 (own licence); Biotite 2.0.0 (BSD-3); gemmi 0.7.5 (MPL-2.0) | Data preparation |
| Small molecules | RDKit 2026.09.3 (BSD-3) | All chemical structures, as SVG |
| Trees | ggtree 4.4.0 (Artistic-2.0); ETE 4.4.0 (GPL-3.0); phylotree.js 2.7.1 (MIT); iTOL 7.6.1 (web, saving needs a subscription) | ggtree or ETE in the build, phylotree.js in the browser, not iTOL |
| Genomes | igv.js 3.8.9 (MIT); JBrowse 4.3.0 (Apache-2.0); pyCirclize 1.10.1 (MIT); DnaFeaturesViewer 3.1.5 (MIT) | igv.js for labs, the Python tools for figures |
| Networks and pathways | Cytoscape.js 3.35.1 (MIT); Newt 4.0.0 for SBGN (LGPL-3.0) | Cytoscape.js in pages, SBGN symbols as our pathway style |
| Cells and images | napari 0.10.1 (BSD-3); scanpy 1.13.1 (BSD-3); Neuroglancer (Apache-2.0) | Data labs |
| Plots | matplotlib 3.11.2 (PSF style) | All static plots |
| Pathogen trees | Nextstrain auspice 3.2.1 (AGPL-3.0) | Link only |
| Anatomy | BodyParts3D meshes (CC BY 4.0) rendered in Blender, then traced to SVG | One consistent body for all chapters and both languages |

**What this means for Biology 3.0.** Every figure should come from a script in the repository, with a fixed tool version and a fixed data release. SVG text stays as text, so that the Vietnamese version needs only a label file. Use SBGN symbols for all pathway figures, so that one symbol always has one meaning.

## 5.11 Recommendations

**The twenty data sets to start with.** All twenty can go into the book as a small extract. Numbers 9 and 11 come from a search extract, so read their terms first.

| # | Data set | First lab |
|---|---|---|
| 1 | Mendel's pea counts (retyped) | Ratios and chance, from age 8 |
| 2 | Darwin's finches, Dryad (CC0) | Selection in one lifetime |
| 3 | Long-term evolution experiment, Dryad (CC0) | Fitness curve and power law |
| 4 | Peppered moth, Dryad (CC0) | Predation and selection |
| 5 | GBIF, Vietnam records (CC0 and CC BY) | Species near home, maps, bias |
| 6 | iNaturalist photos (CC0 and CC BY) | Classify and key out |
| 7 | OBIS (CC0, CC BY, CC BY-NC) | Marine diversity by depth |
| 8 | Paleobiology Database (CC BY 4.0) | Diversity through time |
| 9 | PREDICTS 2016 version 1.1 (CC BY-NC 4.0) | Land use and species loss |
| 10 | Open Tree of Life (CC0) | Read and draw a tree |
| 11 | gnomAD frequencies (CC0) | Hardy-Weinberg, rare variants |
| 12 | 1000 Genomes, one region (cite) | Population structure |
| 13 | GenBank or ENA, one gene in many species | Alignment and phylogeny |
| 14 | UniProt reviewed entries (CC BY 4.0) | What proteins do |
| 15 | PDB (CC0) with AlphaFold DB (CC BY 4.0) | Structure, and prediction against experiment |
| 16 | BRENDA (CC BY 4.0) | Enzyme kinetics |
| 17 | BioModels (CC0) | Check our Go simulations |
| 18 | NeuroMorpho.Org (CC BY 4.0) | Neuron shape |
| 19 | DANDI, one recording (CC0 or CC BY) | Spikes and noise |
| 20 | Human Cell Atlas or CELLxGENE, one tissue (CC BY 4.0) | Cell types from expression |

Next in line: FlyWire on Zenodo, InterPro, Rhea, Reactome, STRING, GWAS Catalog, NHANES.

**Do not store:** KEGG, GISAID, TimeTree, raw eBird, raw IUCN Red List, SABIO-RK, TRY, Allen atlases, UK Biobank, and any controlled human data.

**Safe image sources, in the order to try them:**

1. Our own scripted figures.
2. Free or CC BY with one set of terms: Health Icons, PDB-101 and Goodsell, Servier Medical Art, NIH BioArt, BodyParts3D from the archive, NASA.
3. The same licence as ours: OpenStax figures, NIGMS gallery, newer BHL works.
4. Safe with a filter on each file: BHL public domain plates, CDC PHIL, PhyloPic, Bioicons, SciDraw, iNaturalist, Smithsonian, EMPIAR, BioImage Archive, Wikimedia Commons.
5. Never: BioRender, KEGG maps, images found by a search engine without a licence page.

**Rules for the plan:**

- Reuse the Physics 3.0 lab folder (`fetch.py`, `SHA256SUMS`, `LICENSE.md`, `CITATION.md`, `extract/`). Add `release` and `licence_checked_on`.
- Fetch scripts filter on the licence field for GBIF, iNaturalist, Zenodo, Movebank, PhyloPic and Bioicons.
- Give each data lab an offline extract. In one day of checks TreeBASE, BioTIME, IDR and ModelDB did not answer, and many other sites blocked a script.
- Check all licences again once a year. Licences move: BodyParts3D became more open, while PREDICTS (x) and DepMap (x) seem to have become less open.

## Sources

Sequences, proteins, structures

- [INSDC in 2026, NAR](https://doi.org/10.1093/nar/gkag1234): size and growth
- [INSDC policy](https://www.insdc.org/policy/): free and unrestricted access
- [GenBank 2025 update, NAR](https://doi.org/10.1093/nar/gkae1114): bases, sequences
- [NCBI resources in 2027, NAR](https://doi.org/10.1093/nar/gkag1211): access methods
- [SRA profiles paper](https://doi.org/10.1099/mgen.0.001853): 28 million data sets
- [GEO, NAR](https://doi.org/10.1093/nar/gkad965), [dbSNP, NAR](https://doi.org/10.1093/nar/gkae977), [ClinVar, NAR](https://doi.org/10.1093/nar/gkae1090): sizes
- [NLM web policies](https://www.nlm.nih.gov/web_policies.html): US government works and third-party content
- [Ensembl 2027, NAR](https://doi.org/10.1093/nar/gkag1194): genomes on the new site
- [Ensembl image reuse](https://jun2026.archive.ensembl.org/info/about/legal/image_reuse.html) and [disclaimer](https://jun2026.archive.ensembl.org/info/about/legal/disclaimer.html): terms
- [UniProt release notes](https://ftp.uniprot.org/pub/databases/uniprot/current_release/relnotes.txt): release 2026_04 counts and licence
- [InterPro, NAR](https://doi.org/10.1093/nar/gkag1114) and [InterPro licence](https://interpro-documentation.readthedocs.io/en/latest/license.html): entries, CC0
- [RCSB usage policy](https://www.rcsb.org/pages/usage-policy) and [wwPDB policy](https://www.wwpdb.org/about/usage-policies): CC0
- [EMDB](https://www.ebi.ac.uk/emdb/): number of maps
- [EMPIAR FAQ](https://www.ebi.ac.uk/empiar/faq): CC0
- [AlphaFold DB](https://alphafold.ebi.ac.uk/), [licence PDF](https://alphafold.ebi.ac.uk/assets/License-Disclaimer.pdf), [downloads page](https://alphafold.ebi.ac.uk/download) (x): size, CC BY 4.0, kinase exception
- [ESM repository](https://github.com/facebookresearch/esm): licence of the original atlas

Pathways, enzymes, models

- [KEGG copyright page](https://www.kegg.jp/kegg/legal.html) and [KEGG counts](https://rest.kegg.jp/info/kegg): terms and size
- [Reactome licence](https://reactome.org/license/) (x) and [version service](https://reactome.org/ContentService/data/database/version): licence, release 99
- [Rhea statistics](https://www.rhea-db.org/statistics) and [licence](https://www.rhea-db.org/help/license-disclaimer): release 143, CC BY 4.0
- [BRENDA, NAR](https://doi.org/10.1093/nar/gkaf1113): size, licence
- [SABIO-RK in 2027, NAR](https://doi.org/10.1093/nar/gkag1118) and [FAIRsharing record](https://fairsharing.org/FAIRsharing.cwx04e/) (x): size, non-commercial terms
- [BioModels terms](https://www.biomodels.org/termsofuse) and [Hodgkin-Huxley model](https://www.biomodels.org/BIOMD0000000020): CC0
- [BiGG 2026, NAR](https://doi.org/10.1093/nar/gkag1224): size
- [STRING access page](https://string-db.org/cgi/access): CC BY 4.0
- [BioNumbers, NAR 2010](https://doi.org/10.1093/nar/gkp889) and [about page](https://bionumbers.hms.harvard.edu/aboutus.aspx): content, how to cite

Human data

- [IGSR disclaimer](https://www.internationalgenome.org/IGSR_disclaimer) and [1000 Genomes on AWS](https://registry.opendata.aws/1000-genomes/): no embargo, variants
- [gnomAD policies](https://gnomad.broadinstitute.org/policies) (x): CC0
- [GWAS Catalog](https://www.ebi.ac.uk/gwas/) and [EMBL-EBI terms](https://www.ebi.ac.uk/about/terms-of-use/): counts, terms
- [UK Biobank transfer agreement](https://www.ukbiobank.ac.uk/wp-content/uploads/2025/01/Material-Transfer-Agreement.pdf) (x) and [The Register, October 2026](https://www.theregister.com/security/2026/10/26/uk-biobank-back-online-soon-months-after-someone-tried-to-sell-500k-peoples-data-on-alibaba/5305363) (x): limits, leak
- [GDC data access policy](https://gdc.cancer.gov/access-data/data-access-policies): open and controlled tiers
- [GTEx v8 preprint](https://doi.org/10.1101/787903): donors and tissues
- [ENCODE portal paper](https://doi.org/10.1038/s41467-025-64343-9) and [ENCODE on AWS](https://registry.opendata.aws/encode-project/): size, terms
- [Human Cell Atlas data](https://data.humancellatlas.org/): size, licence
- [CELLxGENE Census](https://github.com/chanzuckerberg/cellxgene-census) and [publishing rules](https://cellxgene.cziscience.com/docs/032__Contribute%20and%20Publish%20Data): CC BY
- [Human Protein Atlas licence](https://www.proteinatlas.org/about/licence): CC BY 4.0
- [DepMap forum on licence](https://forum.depmap.org/t/license-for-data-found-in-the-depmap-portal/130) (x) and [BioMCP source licences](https://biomcp.org/reference/source-licensing/) (x): old and new terms
- [NHANES metadata project](https://github.com/AllenDowney/pdt-nhanes) (x): quotes the CDC terms
- [Our World in Data](https://ourworldindata.org/faqs): licence
- [FAO statistical database terms](https://www.fao.org/contact-us/terms/db-terms-of-use/en/) (x): FAOSTAT licence
- [WHO data portal](https://data.who.int/about/data): policy list; the licence text itself was not read
- [Nextstrain](https://nextstrain.org/) and [auspice](https://github.com/nextstrain/auspice): terms, code licence
- [GISAID access agreement](https://gisaid.org/terms-of-use/): limits on sharing

Ecology, evolution, neuroscience

- [GBIF occurrence API](https://api.gbif.org/v1/occurrence/search?country=VN&limit=0&facet=license): counts by licence, Vietnam
- [iNaturalist open data](https://github.com/inaturalist/inaturalist-open-data): licence for each photo
- [eBird data terms](https://www.birds.cornell.edu/home/ebird-data-access-terms-of-use/) (x): no raw redistribution
- [OBIS statistics](https://api.obis.org/v3/statistics) and [OBIS policy](https://manual.obis.org/policy.html): counts, licences
- [Movebank terms](https://www.movebank.org/cms/movebank-content/general-movebank-terms-of-use): size, licence for each study
- [PREDICTS 2016 version 1.1](https://data.nhm.ac.uk/dataset/the-2016-release-of-the-predicts-database-v1-1) (x), [2022 additions](https://data.nhm.ac.uk/dataset/release-of-data-added-to-the-predicts-database-november-2022) (x), [predictsr](https://biodiversity-futures-lab.github.io/predictsr/) (x): size, licence
- [BioTIME 2.0](https://doi.org/10.1111/geb.70003) (x): size
- [TRY paper](https://doi.org/10.1111/gcb.14904): scope
- [COMPADRE user agreement](https://compadre-db.org/Help/UserAgreement) and [download page](https://compadre-db.org/Data/Compadre): CC BY-SA 4.0, version
- [PBDB Navigator](https://paleobiodb.org/navigator/) and [PBDB API](https://paleobiodb.org/data1.2/): the two licence statements
- [Open Tree of Life](https://tree.opentreeoflife.org/about/licenses): size, licence
- [TimeTree FAQ](https://timetree.org/faqs) and [TimeTree 6 preprint](https://doi.org/10.64898/2026.12.13.773679): size, terms
- [IUCN Red List terms](https://www.iucnredlist.org/terms/terms-of-use) (x): no reposting
- [Dryad API](https://datadryad.org/api/v2/datasets) and [Zenodo API](https://zenodo.org/api/records): counts, licences
- [Allen Institute terms](https://alleninstitute.org/legal/terms-of-use/): non-commercial
- [FlyWire paper](https://doi.org/10.1038/s41586-024-07558-y), [FlyWire terms](https://flywire.ai/tos), [connectivity data](https://doi.org/10.5281/zenodo.10676866): size, licences
- [MICrONS paper](https://doi.org/10.1038/s41586-025-08790-w) and [citation policy](https://www.microns-explorer.org/citation-policy): size, how to cite
- [NeuroMorpho.Org](https://neuromorpho.org/useterm.jsp): size, CC BY 4.0
- [DANDI on AWS](https://registry.opendata.aws/dandiarchive/): CC0 or CC BY
- [CeNGEN paper](https://doi.org/10.1016/j.cell.2021.06.023): 302 neurons
- [BioImage Archive, NAR](https://doi.org/10.1093/nar/gkag1108): size, licences

Classic experiments

- [Mendel's paper at MendelWeb](http://www.mendelweb.org/Mendel.html): the counts
- [Johnson and Goody 2011](https://doi.org/10.1021/bi201284u): translation of Michaelis and Menten
- [Luria and Delbrück 1943](https://doi.org/10.1093/genetics/28.6.491), [Hodgkin and Huxley 1952](https://doi.org/10.1113/jphysiol.1952.sp004764), [Meselson and Stahl 1958](https://doi.org/10.1073/pnas.44.7.671): original papers
- [Stan case study on lynx and hare](https://mc-stan.org/learn-stan/case-studies/lotka-volterra-predator-prey.html): origin of the table
- [Zhang and others 2007](https://www.int-res.com/articles/feature/c034p083.pdf) (x): problems in the hare series
- [Hare cycle data](https://doi.org/10.5061/dryad.684s1), [peppered moth data](https://doi.org/10.5061/dryad.962262h9), [finch data](https://doi.org/10.5061/dryad.g6g3h), [evolution experiment data](https://doi.org/10.5061/dryad.0hc2m), [longer fitness data](https://doi.org/10.5061/dryad.gd3dq): CC0 sets

Numbers and names

- [Sender, Fuchs and Milo 2016](https://doi.org/10.1371/journal.pbio.1002533) and [its preprint](https://doi.org/10.1101/036103): cell counts, spread
- [ICRP reference values summary](https://doi.org/10.1093/oxfordjournals.rpd.a006305): six ages, both sexes
- [STRENDA DB](https://doi.org/10.1111/febs.14427): reporting rules
- [CODATA 2022 values](https://physics.nist.gov/cuu/pdf/JPCRD2022CODATA.pdf) (x) and [NIST SP 260-136](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.260-136-2021.pdf) (x): the comparison model, JCTLM
- [ICZN Code online](https://code.iczn.org/): edition, amendments
- [IAPT, Code page](https://www.iaptglobal.org/icn) and [Madrid Code notice](https://www.iaptglobal.org/single-post/the-madrid-code-2025-edition-of-the-international-code-of-nomenclature-for-algae-fungi-and-plant) (x): 18th edition
- [ICSP, Code page](https://www.the-icsp.org/index.php/code-of-nomenclature): 2025 Revision
- [SeqCode registry](https://registry.seqco.de/): names, licence
- [ICTV MSL41](https://ictv.global/news/MSL41) and [archive](https://doi.org/10.5281/zenodo.19154110): counts, licence
- [HGNC licence](https://www.genenames.org/about/license/) and [HGNC, NAR](https://doi.org/10.1093/nar/gkaf1229): CC0, counts
- [ExplorEnz](https://www.enzyme-database.org/) and [Expasy ENZYME file](https://ftp.expasy.org/databases/enzyme/enzyme.dat): the two licences
- [Catalogue of Life record](https://api.checklistbank.org/dataset/3LR) and [site](https://www.catalogueoflife.org/): release, size, licence
- [Gene Ontology licence](https://geneontology.org/docs/go-citation-policy/): CC BY 4.0
- [Terminologia Anatomica 2](https://libraries.dal.ca/Fipat/ta2.html) (x, the page gave a 404 to our script): CC BY-ND 4.0

Images

- [Creative Commons FAQ](https://creativecommons.org/faq/) and [compatible licences](https://creativecommons.org/compatible-licenses/): adapt or include
- [Commons licensing policy](https://commons.wikimedia.org/wiki/Commons:Licensing): no NC
- [BHL copyright and reuse](https://about.biodiversitylibrary.org/help/copyright-and-reuse/): public domain, CC BY-NC-SA
- [RCSB usage policy](https://www.rcsb.org/pages/usage-policy) and [Goodsell gallery](https://pdb101.rcsb.org/sci-art/goodsell-gallery): image and text terms
- [Servier Medical Art](https://smart.servier.com/): CC BY 4.0
- [NIH BioArt terms](https://bioart.niaid.nih.gov/terms): free use
- [NIGMS gallery](https://www.nigms.nih.gov/image-gallery): CC BY-NC-SA 3.0
- [Health Icons](https://healthicons.org/): CC0
- [PhyloPic](https://www.phylopic.org/), [Bioicons](https://bioicons.com/), [SciDraw terms](https://scidraw.io/terms/) (x): licence for each item
- [BodyParts3D archive licence](https://dbarchive.biosciencedbc.jp/en/bodyparts3d/lic.html) and [older page](https://lifesciencedb.jp/bp3d/info/license/index.html): CC BY 4.0, former CC BY-SA
- [OpenStax Biology 2e](https://openstax.org/books/biology-2e/pages/preface) and [Anatomy and Physiology 2e](https://openstax.org/books/anatomy-and-physiology-2e/pages/preface): licence, limit on language models
- [CDC PHIL](https://phil.cdc.gov/) and [its FAQ](https://phil.cdc.gov/faq.aspx): marks for each image, warning on children
- [Smithsonian on AWS](https://registry.opendata.aws/smithsonian-open-access/): CC0
- [NASA media guidelines](https://www.nasa.gov/nasa-brand-center/images-and-media/): terms
- [Cell Image Library licence](http://www.cellimagelibrary.org/pages/license): licence types
- [IDR site repository](https://github.com/IDR/idr.openmicroscopy.org): CC BY 4.0 for site content
- [BioRender licence](https://www.biorender.com/academic-license): limits

Programs

- [Mol*](https://github.com/molstar/molstar), [3Dmol.js](https://github.com/3dmol/3Dmol.js), [NGL](https://github.com/nglviewer/ngl), [PyMOL open source](https://github.com/schrodinger/pymol-open-source), [ChimeraX licence](https://www.cgl.ucsf.edu/chimerax/docs/licensing.html), [Molecular Nodes](https://github.com/BradyAJohnston/MolecularNodes): versions, licences
- [Biopython](https://pypi.org/project/biopython/), [Biotite](https://github.com/biotite-dev/biotite), [gemmi](https://github.com/project-gemmi/gemmi), [RDKit](https://github.com/rdkit/rdkit): versions, licences
- [ggtree](https://bioconductor.org/packages/ggtree/), [ETE](https://github.com/etetoolkit/ete), [phylotree.js](https://github.com/veg/phylotree.js), [iTOL help](https://itol.embl.de/help.cgi): versions, licences, subscription
- [igv.js](https://github.com/igvteam/igv.js), [JBrowse](https://github.com/GMOD/jbrowse-components), [pyCirclize](https://github.com/moshi4/pyCirclize), [DnaFeaturesViewer](https://github.com/Edinburgh-Genome-Foundry/DnaFeaturesViewer): versions, licences
- [Cytoscape.js](https://github.com/cytoscape/cytoscape.js), [Newt](https://github.com/iVis-at-Bilkent/newt), [napari](https://github.com/napari/napari), [scanpy](https://github.com/scverse/scanpy), [Neuroglancer](https://github.com/google/neuroglancer), [matplotlib](https://github.com/matplotlib/matplotlib): versions, licences

## Not confirmed in this section

- **Read only as a search extract or at a second source** (marked (x) above): gnomAD, Terminologia Anatomica 2 and its licence, Madrid Code dates, licence of the WHO report, eBird, IUCN counts and terms, FAOSTAT, UK Biobank agreement and reopening, GTEx terms, DepMap terms, NHANES agreement, Reactome licence, SABIO-RK terms, PREDICTS licences, BioTIME size, COMADRE counts, AlphaFold kinase licence, SciDraw terms, the problems in the hare series.
- **NCBI's own policy pages.** The site blocked our address. The NLM policy page was read in its place.
- **No licence or terms found:** new ESM Atlas, new BiGG site, BioTIME data, MICrONS data, CeNGEN, WormAtlas, BioNumbers, WHO API data, TRY, single studies in IDR.
- **EMDB licence.** Taken from the wwPDB policy, not from an EMDB page.
- **Smithsonian size today.** Third-party pages say about 5 million; no current official count was found.
- **Blender licence.** The page blocked the script. Blender is known as GPL, but we did not read it on the day.
- **Fifth edition of the ICZN Code.** An essay of 2023 says that a draft was in work (x). We found no date.
- **State of the long-term evolution experiment.** A search extract gives 75,000 generations when it moved to Texas. No newer count was found.
- **"No CODATA of biology".** This rests on one search. Ask a metrology expert before the book prints it.
- **Links to journals.** Many journal sites, such as Oxford (NAR), answer a script with 403. We read those abstracts through Europe PMC, not the full papers.
- **Rights in old papers.** We did not check the copyright of the 1943, 1952 and 1958 papers, or of the English translation of Mendel. The rule "retype and redraw" avoids the question.
- **BioNumbers size today** and the terms of the book "Cell Biology by the Numbers".
- **Size of an extract from each data set.** Only the Dryad file sizes were read. No data lab was built or tested.
