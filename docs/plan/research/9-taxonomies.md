# 9. What is all of biology: the taxonomies

Physics 3.0 could use one list: the 18 disciplines of PhySH. Biology has no such list. It has lists of subjects, made by preprint servers, funders, statistics offices and libraries, and it has a second axis that physics does not have: the kinds of living things. A handbook can have a volume for each subject and still never mention archaea, mosses or sponges. So this section gives the exact lists, compares them, recommends one as the machine-checked list, and gives the organism checklist beside it. All lists were read on 22 December 2026 unless a date is given. "Homes" are volume codes in the draft catalogue of the same day (260 volumes), and I judged them from the titles.

## The recommendation, first

| Role | List | How it is checked |
| --- | --- | --- |
| Primary, a program checks it | The 27 subject areas of bioRxiv: 25 open ones, plus Clinical Trials and Epidemiology | Each name has at least one graduate and one research volume whose `fields` names it |
| Second, a program checks it | The organism checklist below: virus realms, bacteria, archaea, eukaryote groups, plant divisions, fungal phyla, animal phyla | Each row has at least one home volume that teaches the group for its own sake |
| Third, a person checks it at the review of a shelf | The 131 keywords of ERC panels LS1 to LS9 | Each keyword in scope has a named chapter. Out of scope is written down |
| Fourth, used only to find gaps | The 98 fields of ANZSRC division 31, and the border groups of divisions 30, 32, 34, 41 and 42 | Once, now, and again when a new edition appears |

Why bioRxiv: the list is short, its names are plain, biologists choose from it each day, a public interface returns it with counts, and it holds what the other lists miss together: neuroscience, immunology, pharmacology, paleontology and education. Why not the others: ANZSRC 31 has no neuroscience, immunology, pharmacology or palaeontology. ERC has only nine panels, and three of them are half medicine. UNESCO 24 is old and has no four-digit code for ecology, evolution or genomics. The four NSF divisions no longer exist. MeSH and the Gene Ontology are vocabularies, not lists of fields.

The exact strings, in the order of the constant `FIELDS` in the draft `tools/catalogue.py` (I compared the two by program, they are equal):

```text
Animal Behavior and Cognition
Biochemistry
Bioengineering
Bioinformatics
Biophysics
Cancer Biology
Cell Biology
Clinical Trials
Developmental Biology
Ecology
Epidemiology
Evolutionary Biology
Genetics
Genomics
Immunology
Microbiology
Molecular Biology
Neuroscience
Paleontology
Pathology
Pharmacology and Toxicology
Physiology
Plant Biology
Scientific Communication and Education
Synthetic Biology
Systems Biology
Zoology
```

What this means for Biology 3.0: the choice already made in the draft is right, keep it. Write next to the constant that the interface of bioRxiv returns 25 names and that two are closed, or a later automatic comparison will fail. A name in `fields` proves only that somebody claimed the subject. The table of the next part says what the claim must mean.

## What each subject must reach

The second column gives the number of new bioRxiv papers in 2026 so far and their share. The last column gives graduate homes, then research homes. The reach is my recommendation, not a quotation.

| Subject | Papers in 2026 | A graduate volume must reach | The research volumes must reach | Likely homes |
| --- | --- | --- | --- | --- |
| Animal Behavior and Cognition | 847, 1.54% | Read an ethogram, a playback or choice experiment and a kin selection argument; fit a model to tracking data | Animal communication decoded with machine learning, collective motion, comparative cognition, and what the evidence does not show about animal minds | N9; N19, N20 |
| Biochemistry | 2,407, 4.38% | Derive steady-state kinetics, read a mechanism from structure and mutants, follow energy through a pathway | Enzyme mechanism at atomic detail, regulation of whole pathways, metabolomics, condensates as reaction places | M5, M8, M9; M12, M14, M16 |
| Bioengineering | 2,390, 4.35% | Design a sensor, a tissue scaffold or a device from measured properties of cells | Engineered tissues, living materials, neural interfaces, delivery of genes and proteins | T3; T9, T10, N18 |
| Bioinformatics | 5,741, 10.46% | Write and test alignment, assembly and variant calling; know the error model of each | Pangenomes, protein and genome language models, single-cell methods, and honest benchmarks of all of them | F15, G10; G14, G19, M10 |
| Biophysics | 2,560, 4.66% | Take a force, a rate or a free energy from single-molecule data; read a cryo-EM map with its resolution | Dynamics of machines in cells, in-cell structure, active matter, membranes, prediction of motion and not only of shape | M6, M7, C3; M12, M13, C9 |
| Cancer Biology | 2,632, 4.79% | Explain driver genes, clones, the tumour environment and why resistance appears | Tumour evolution, immunotherapy, normal tissue that carries driver mutations, early detection with its harms | H8; H13, H14 |
| Cell Biology | 3,196, 5.82% | Explain traffic, signals, skeleton and division from the classic experiments and read modern microscopy | Organelle contacts, quality control, ways of cell death, mechanics, cell atlases | C3, C4, C5, C6; C7 to C13 |
| Clinical Trials | closed | Read a trial: randomization, estimand, power, bias, harms, registration | Adaptive and platform trials, real-world evidence, evidence synthesis, trials of gene and cell therapy | H12; H21 |
| Developmental Biology | 1,283, 2.34% | Explain axes, gradients, gene networks and cell movements in at least five model organisms | Embryo models, lineage tracing, morphogenesis as mechanics, regeneration | D2, D3, D4; D6, D7, D8, D11 |
| Ecology | 2,383, 4.34% | Fit and criticise population, community and ecosystem models with field data | Tipping points, global change, movement data, eDNA, the biodiversity crisis, coupled carbon and nutrient cycles | L6 to L11; L12 to L20 |
| Epidemiology | closed | Design and analyse cohort and case-control studies; derive the reproduction number and its limits | Outbreak modelling, genomic surveillance, causal inference, burden of disease | H9, H12; H18, X4 |
| Evolutionary Biology | 2,140, 3.90% | Derive drift and selection, build and test a tree, date it, detect selection | Adaptation genomics, major transitions, the tree of eukaryotes, ancient DNA, evolution in the laboratory | E6, E7, E8; E10 to E20 |
| Genetics | 1,275, 2.32% | Map a trait, read a cross, estimate heritability and say what it does not mean | Fine mapping, rare variants, polygenic scores across populations, mobile DNA, gene drives | G10, G11; G15, G16, G17, X8 |
| Genomics | 2,259, 4.11% | Plan and analyse sequencing for genome, expression and chromatin | Complete genomes, single-cell and spatial maps, sequence-to-function models, genome writing | G7, G8; G12, G13, G19 |
| Immunology | 2,424, 4.42% | Follow an immune response from sensing to memory and read flow cytometry data | Tolerance, trained and tissue immunity, vaccine design, engineered immune cells, brain and gut links | H7; H15, H16, X7 |
| Microbiology | 5,124, 9.33% | Bacterial, archaeal, viral, fungal and protist biology, growth, genetics, ecology and disease | Phage defence, uncultured lineages, microbiome causation, resistance evolution, emergence of viruses | B5 to B9; B10 to B16 |
| Molecular Biology | 2,137, 3.89% | Explain replication, repair, transcription, splicing and translation from experiments | Regulation in single molecules and single cells, RNA modification, non-coding RNA, genome stability | G6, G8, G9; G18, G20, C10 |
| Neuroscience | 9,957, 18.14% | From ion channel to circuit to behaviour, with recording and imaging data | Connectomes, large recordings, learning rules, disease mechanisms, sleep, neurotechnology, theories of consciousness | N4 to N8; N10 to N18 |
| Paleontology | 64, 0.12% | Read a fossil and a section, use a time scale, correct for a biased record | Origin of animals, mass extinctions, molecules and soft tissue in fossils, dinosaurs and birds, morphology with dated trees | E9; E17, E18, E21 |
| Pathology | 376, 0.68% | Link cause, mechanism and tissue change; read a slide | Spatial maps of diseased tissue, digital pathology and its tests, molecular classes of disease | H6; H22, A17 |
| Pharmacology and Toxicology | 749, 1.36% | Dose and response, kinetics in the body, receptor theory, poison and dose | New kinds of medicine, targeted degradation, prediction of toxicity without animals, resistance | H10, H11; H20 |
| Physiology | 1,073, 1.95% | Explain feedback, transport, exchange and hormones across organ systems and across animals | Whole-body metabolism, clocks, extreme animals, organ cross-talk, ageing | A7 to A10; A12 to A15, A17 |
| Plant Biology | 1,998, 3.64% | Water, light, growth, hormones, immunity and breeding in plants | Photosynthesis engineering, nitrogen fixation, climate response, receptors and signals, plant genomes | P5, P6, P7; P8 to P12, P14 |
| Scientific Communication and Education | 134, 0.24% | How people learn biology, common wrong ideas, how to measure learning, how papers and peer review work | Education trials, reproducibility, preprints and review, public trust, work with communities | F16, F17; F18, F20 |
| Synthetic Biology | 564, 1.03% | Design, build and test a gene circuit, with its model and its safety case | Minimal and synthetic genomes, cell-free systems, engineered consortia, governance | T3, T4; T8, T9, X6 |
| Systems Biology | 926, 1.69% | Model networks, feedback, noise and flux, and test the model | Virtual cells, information in signalling, whole-cell and tissue models, limits of prediction | T4, T5; T6, T7, X2 |
| Zoology | 264, 0.48% | Anatomy, physiology, behaviour and classification of animal groups by hand lens and by sequence | Species discovery, museum genomics, insect decline, phylogeny of animal groups | A11; A16, A18 |

The share says where research is, not what a reader needs. Neuroscience has 18% of the papers and Paleontology 0.12%, but a handbook without the fossil record is not a handbook of biology.

**Thin subjects.** Eight subjects have few papers, are closed on bioRxiv, or have few volumes. They need a named home from the first day, as the six thin disciplines of Physics 3.0 do.

| Subject | Graduate home | Research home | Note |
| --- | --- | --- | --- |
| Paleontology | E9 Palaeobiology and Macroevolution | E17, E18, E21 | Fossil plants and microfossils need chapters too: P14 and E9 |
| Scientific Communication and Education | F17 How People Learn Biology, F16 | F18, F20 | The place where Physics 3.0 had its gap. The draft has it from the start |
| Zoology | A11 Entomology only | A16, A18 | No graduate volume holds the vertebrates. See the gaps below |
| Pathology | H6 Molecular Pathology | H22 | H6 must teach tissue, not only molecules |
| Synthetic Biology | T3 Bioengineering, T4 Gene Circuits and Networks | T8, T9 | T2 is an undergraduate volume, so T3 or T4 must name the subject |
| Clinical Trials | H12 Clinical Trials and Evidence | H21 | Closed on bioRxiv, and medRxiv showed no category with this name |
| Epidemiology | H9 Infectious Disease Dynamics, H12 | H18 | H9 covers infections only. Chronic disease epidemiology needs chapters in H12 |
| Bioinformatics | F15 Machine Learning for Biology | G14, G19, M10 | G5 Bioinformatics Algorithms is an undergraduate volume of year 4, so F15 or G10 must name the subject |

## bioRxiv and medRxiv

**bioRxiv.** The reporting interface shows 25 categories with papers in 2026. They are the 27 names above without Clinical Trials and Epidemiology. The category pages of the site still list all 27. The two closed names have no papers in 2026. New work of that kind goes to medRxiv. The interface writes "And" with a capital and the record interface writes all names in lower case ("cell biology"), so a comparison must ignore case.

**medRxiv.** The interface returned 1,213 records for 1 to 19 December 2026, in 48 categories. It writes the names in lower case. A category with no paper in these 19 days would be missing here.

| Decision | medRxiv categories |
| --- | --- |
| In, as subjects with a home volume | allergy and immunology; epidemiology; genetic and genomic medicine; infectious diseases; hiv aids; nutrition; pathology; pharmacology and therapeutics |
| In for the biology of the organ or disease, out for treatment | addiction medicine; cardiovascular medicine; endocrinology; gastroenterology; geriatric medicine; hematology; nephrology; neurology; obstetrics and gynecology; oncology; ophthalmology; otolaryngology; pain medicine; dermatology; psychiatry and clinical psychology; respiratory medicine; rheumatology; sexual and reproductive health; transplantation; urology; occupational and environmental health; public and global health; sports medicine; pediatrics |
| Out | anesthesia; dentistry and oral medicine; emergency medicine; health economics; health informatics; health policy; health systems and quality improvement; intensive care and critical care medicine; medical education; nursing; orthopedics; palliative medicine; primary care research; radiology and imaging; rehabilitation medicine and physical therapy; surgery |

What this means for Biology 3.0: do not add the medRxiv names to `fields`. Keep them in the table "Clinical and applied fields" of coverage.md, one row for each line of the middle group. Hearing (otolaryngology), skin, blood and the gut have no volume with their name in the draft, so give each a named chapter in A2, A6, A8 or H3.

## ANZSRC 2020, division 31

ANZSRC is the research classification of Australia and New Zealand. The workbook I read is the release of 24 October 2025. Division 31, BIOLOGICAL SCIENCES, has 10 groups and 98 fields. Codes below are the last two digits of the six-digit code.

| Group | Fields |
| --- | --- |
| 3101 Biochemistry and cell biology | 01 Analytical biochemistry; 02 Cell development, proliferation and death; 03 Cell metabolism; 04 Cell neurochemistry; 05 Cellular interactions (incl. adhesion, matrix, cell wall); 06 Enzymes; 07 Glycobiology; 08 Protein trafficking; 09 Proteomics and intermolecular interactions (excl. medical proteomics); 10 Receptors and membrane biology; 11 Signal transduction; 12 Structural biology (incl. macromolecular modelling); 13 Synthetic biology; 14 Systems biology; 99 Biochemistry and cell biology not elsewhere classified |
| 3102 Bioinformatics and computational biology | 01 Bioinformatic methods development; 02 Biological network analysis; 03 Computational ecology and phylogenetics; 04 Genomics and transcriptomics; 05 Proteomics and metabolomics; 06 Sequence analysis; 07 Statistical and quantitative genetics; 08 Translational and applied bioinformatics; 99 Bioinformatics and computational biology not elsewhere classified |
| 3103 Ecology | 01 Behavioural ecology; 02 Community ecology (excl. invasive species ecology); 03 Ecological physiology; 04 Freshwater ecology; 05 Marine and estuarine ecology (incl. marine ichthyology); 06 Palaeoecology; 07 Population ecology; 08 Terrestrial ecology; 99 Ecology not elsewhere classified |
| 3104 Evolutionary biology | 01 Animal systematics and taxonomy; 02 Biogeography and phylogeography; 03 Biological adaptation; 04 Evolution of developmental systems; 05 Evolutionary ecology; 06 Evolutionary impacts of climate change; 07 Host-parasite interactions; 08 Life histories; 09 Microbial taxonomy; 10 Phylogeny and comparative analysis; 11 Plant and fungus systematics and taxonomy; 12 Speciation and extinction; 99 Evolutionary biology not elsewhere classified |
| 3105 Genetics | 01 Anthropological genetics; 02 Cell and nuclear division; 03 Developmental genetics (incl. sex determination); 04 Epigenetics (incl. genome methylation and epigenomics); 05 Gene expression (incl. microarray and other genome-wide approaches); 06 Gene mapping; 07 Genetic immunology; 08 Genome structure and regulation; 09 Genomics; 10 Molecular evolution; 11 Neurogenetics; 99 Genetics not elsewhere classified |
| 3106 Industrial biotechnology | 01 Biocatalysis and enzyme technology; 02 Bioprocessing, bioproduction and bioproducts; 03 Fermentation; 04 Industrial biotechnology diagnostics (incl. biosensors); 05 Industrial microbiology (incl. biofeedstocks); 06 Industrial molecular engineering of nucleic acids and proteins; 07 Nanobiotechnology; 99 Industrial biotechnology not elsewhere classified |
| 3107 Microbiology | 01 Bacteriology; 02 Infectious agents; 03 Microbial ecology; 04 Microbial genetics; 05 Mycology; 06 Virology; 99 Microbiology not elsewhere classified |
| 3108 Plant biology | 01 Phycology (incl. marine grasses); 02 Plant biochemistry; 03 Plant cell and molecular biology; 04 Plant developmental and reproductive biology; 05 Plant pathology; 06 Plant physiology; 99 Plant biology not elsewhere classified |
| 3109 Zoology | 01 Animal behaviour; 02 Animal cell and molecular biology; 03 Animal developmental and reproductive biology; 04 Animal diet and nutrition; 05 Animal immunology; 06 Animal neurobiology; 07 Animal physiological ecology; 08 Animal physiology - biophysics; 09 Animal physiology - cell; 10 Animal physiology - systems; 11 Animal structure and function; 12 Comparative physiology; 13 Invertebrate biology; 14 Vertebrate biology; 99 Zoology not elsewhere classified |
| 3199 Other biological sciences | 01 Forensic biology; 02 Global change biology; 99 Other biological sciences not elsewhere classified |

Three facts about the borders of this list matter. Palaeontology is field 370506, inside Geology. Conservation and biodiversity is field 410401, inside Environmental management. Neurosciences (3209), Immunology (3204) and Pharmacology (3214) are in division 32.

The groups of the neighbour divisions that a biology handbook must decide on:

| Division | Groups |
| --- | --- |
| 30 AGRICULTURAL, VETERINARY AND FOOD SCIENCES | 3001 Agricultural biotechnology; 3002 Agriculture, land and farm management; 3003 Animal production; 3004 Crop and pasture production; 3005 Fisheries sciences; 3006 Food sciences; 3007 Forestry sciences; 3008 Horticultural production; 3009 Veterinary sciences; 3099 Other agricultural, veterinary and food sciences |
| 32 BIOMEDICAL AND CLINICAL SCIENCES | 3201 Cardiovascular medicine and haematology; 3202 Clinical sciences; 3203 Dentistry; 3204 Immunology; 3205 Medical biochemistry and metabolomics; 3206 Medical biotechnology; 3207 Medical microbiology; 3208 Medical physiology; 3209 Neurosciences; 3210 Nutrition and dietetics; 3211 Oncology and carcinogenesis; 3212 Ophthalmology and optometry; 3213 Paediatrics; 3214 Pharmacology and pharmaceutical sciences; 3215 Reproductive medicine; 3299 Other biomedical and clinical sciences |
| 34 CHEMICAL SCIENCES | 3401 Analytical chemistry; 3402 Inorganic chemistry; 3403 Macromolecular and materials chemistry; 3404 Medicinal and biomolecular chemistry; 3405 Organic chemistry; 3406 Physical chemistry; 3407 Theoretical and computational chemistry; 3499 Other chemical sciences |
| 41 ENVIRONMENTAL SCIENCES | 4101 Climate change impacts and adaptation; 4102 Ecological applications; 4103 Environmental biotechnology; 4104 Environmental management; 4105 Pollution and contamination; 4106 Soil sciences; 4199 Other environmental sciences |
| 42 HEALTH SCIENCES | 4201 Allied health and rehabilitation science; 4202 Epidemiology; 4203 Health services and systems; 4204 Midwifery; 4205 Nursing; 4206 Public health; 4207 Sports science and exercise; 4208 Traditional, complementary and integrative medicine; 4299 Other health sciences |

**In:** 3001, 3204, 3205, 3207, 3208, 3209, 3404, 4102 and 4202 in full; the biology part of 3003, 3004, 3005, 3007, 3009, 3206, 3210, 3211, 3214, 3215, 4101 (field 410102), 4103, 4104 (field 410401), 4105 (field 410501), 4106 (field 410603) and 4206. **Bridge only** (the chemistry that biology needs): 3405 with natural products, 3402 with bioinorganic chemistry, 3406. **Out:** 3002, 3008 as a trade, 3203, 3212 beyond the eye, 3401, 3403, 3407, 4201, 4203, 4204, 4205, 4208. Outside these divisions, also in: 370501 Biomineralisation, 370506 Palaeontology, 440103 Biological (physical) anthropology, 490502 Biostatistics, 520202 Behavioural neuroscience.

## ERC panels LS1 to LS9

The current list is in the Information for Applicants for the 2027 calls (Starting and Consolidator Grants, version 11.0, 22 July 2026). I compared it with the list of the 2025 Advanced Grant call: the nine life science panels did not change. The scope column is in my words.

| Panel | Title | Scope in short | Keywords |
| --- | --- | --- | --- |
| LS1 | Molecules of Life: Biological Mechanisms, Structures and Functions | Molecular and structural biology, biochemistry, biophysics, chemical and synthetic biology, drug design, for all organisms | 14 |
| LS2 | Integrative Biology: from Genes and Genomes to Systems | Genetics, epigenetics, genomics and the other omics, bioinformatics, systems biology, gene editing, genetic disease | 16 |
| LS3 | Cell Biology, Development, Stem Cells and Regeneration | The cell, signals between cells, embryo, organs, evolution of development, organoids, stem cells | 17 |
| LS4 | Physiology in Health, Disease and Ageing | Organs, comparative physiology, hormones, metabolism, nutrition, microbiome and host, ageing, cancer and other non-infectious disease | 13 |
| LS5 | Neuroscience and Disorders of the Nervous System | Neurons and glia, development, circuits, senses, behaviour, cognition, disorders, theory, imaging | 18 |
| LS6 | Immunity, Infection and Immunotherapy | Innate and adaptive immunity, pathogens, resistance, vaccines | 11 |
| LS7 | Prevention, Diagnosis and Treatment of Human Diseases | Imaging, medical technology, therapies, pharmacology, public health, care, medical ethics | 15 |
| LS8 | Environmental Biology, Ecology and Evolution | Ecosystems, biodiversity, conservation, population biology, phylogenetics, paleobiology, behaviour, microbes, sea, theory | 15 |
| LS9 | Biotechnology and Biosystems Engineering | Bioengineering, applied genetics, food, marine and environmental biotechnology, plant and animal science, biofuels, ecotoxicology and biosafety | 12 |

What this means for Biology 3.0: use the 131 keywords as the reviewer's list. All of LS1 to LS6 and LS8 is in scope. In LS7, take LS7_4, LS7_5, LS7_7, LS7_8, LS7_9, LS7_11 and LS7_15, and leave LS7_12 (health care) and LS7_13 (palliative medicine) out. In LS9, the keywords with no clear home in the draft are LS9_5 (food), LS9_6 (marine biotechnology), LS9_7 (environmental biotechnology), LS9_10 (veterinary and applied animal sciences) and LS9_11 (biomass and biofuels).

## NSF: the four divisions are gone

Many plans and web pages still quote the divisions DEB, IOS, MCB and DBI. Slides from the NSF Directorate for Biological Sciences of 15 October 2026 show that they were replaced by three thematic areas, and that one core solicitation (NSF 26-517) replaced more than 20 programs.

| Thematic area | Sections |
| --- | --- |
| Foundations of Life | Molecular Biosciences; Cell, Development & Physiology |
| Living Systems | Evolutionary Patterns & Processes; Organismal Interactions & Ecology |
| Bioinnovation and Infrastructure | Informatics & Functional Genomics; Infrastructure, Institutes & Centers |

What this means for Biology 3.0: do not use NSF names in the plan. A list that a reorganisation can remove in one year is a poor base. The six sections are still a fair one-page view of biology without medicine.

## PNAS, Web of Science, UNESCO

**PNAS.** The section Biological Sciences has 22 categories: Agricultural Sciences; Anthropology; Applied Biological Sciences; Biochemistry; Biophysics and Computational Biology; Cell Biology; Developmental Biology; Ecology; Environmental Sciences; Evolution; Genetics; Immunology and Inflammation; Medical Sciences; Microbiology; Neuroscience; Pharmacology; Physiology; Plant Biology; Population Biology; Psychological and Cognitive Sciences; Sustainability Science; Systems Biology. Against bioRxiv it adds agriculture, anthropology, population biology and sustainability. It has no zoology, paleontology or education. I read this list in search results, because the site refused my direct request.

**Web of Science.** It has one broad group, Life Sciences & Biomedicine, among five. Members that I could see: Agriculture; Allergy; Anatomy & Morphology; Anesthesiology; Anthropology; Behavioral Sciences; Biochemistry & Molecular Biology; Biodiversity & Conservation; Biophysics; Biotechnology & Applied Microbiology; Developmental Biology; Evolutionary Biology; Mathematical & Computational Biology; Mycology; Parasitology; Plant Sciences; Zoology. The full list is behind a wall that I did not pass. Mycology, Parasitology and Biodiversity & Conservation are the useful reminders: all three are thin in the draft at graduate level.

**UNESCO nomenclature, field 24 Life Sciences.** 2401 Animal biology (Zoology); 2402 Anthropology (Physical); 2403 Biochemistry; 2404 Biomathematics; 2405 Biometrics; 2406 Biophysics; 2407 Cell biology; 2408 Ethology; 2409 Genetics; 2410 Human biology; 2411 Human physiology; 2412 Immunology; 2413 Insect biology (Entomology); 2414 Microbiology; 2415 Molecular biology; 2416 Palaeontology; 2417 Plant biology (Botany); 2418 Radiobiology; 2419 Symbiosis; 2420 Virology; 2490 Neurosciences; 2499 Other biological specialities. Two of these names are easy to forget: Radiobiology and Symbiosis. Symbiosis has P6 and L20. Radiobiology has only Physics B5 and no home here: give it a chapter in G9 (damage and repair) and a link.

## MeSH and the Gene Ontology: tags, not coverage

**MeSH** has 16 categories of trees. The ones for biology are A (anatomy), B (organisms), C (diseases), D (chemicals and drugs), F (psychiatry and psychology), G (phenomena and processes) and H (disciplines).

| Tree | Top headings |
| --- | --- |
| B | B01 Eukaryota; B02 Archaea; B03 Bacteria; B04 Viruses; B05 Organism Forms |
| A, body systems | A01 Body Regions; A02 Musculoskeletal; A03 Digestive; A04 Respiratory; A05 Urogenital; A06 Endocrine; A07 Cardiovascular; A08 Nervous; A09 Sense Organs; A10 Tissues; A11 Cells; A12 Body Substances; A14 Stomatognathic; A15 Hemic and Immune; A16 Embryonic Structures; A17 Integumentary |
| A, other organisms | A13 Animal Structures; A18 Plant Structures; A19 Fungal Structures; A20 Bacterial Structures; A21 Viral Structures |
| G | G01 Physical Phenomena; G02 Chemical Phenomena; G03 Metabolism; G04 Cell Physiological; G05 Genetic; G06 Microbiological; G07 Physiological; G08 Reproductive and Urinary Physiological; G09 Circulatory and Respiratory Physiological; G10 Digestive System and Oral Physiological; G11 Musculoskeletal and Neural Physiological; G12 Immune System; G13 Integumentary System Physiological; G14 Ocular Physiological; G15 Plant Physiological; G16 Biological Phenomena; G17 Mathematical Concepts |

The 2027 edition is replacing the 2026 edition this month. The table comes from the public query service of the library and shortens the G and A names. The A list is a good test for A2 and S21: a book on the human body must have all its systems.

**Gene Ontology** has three roots: `biological_process` (GO:0008150), `molecular_function` (GO:0003674) and `cellular_component` (GO:0005575). In the release of 26 July 2026 I counted 23,974, 10,041 and 4,077 live terms, 38,092 in all. It describes what gene products do. It has nothing on ecology, evolution or whole organisms. The licence is CC BY 4.0.

What this means for Biology 3.0: use GO identifiers in `molecules.yaml` and MeSH headings as optional search tags on the site. Do not check coverage with either.

## Library classes

| Class | Holds |
| --- | --- |
| QH | Natural history, nature conservation, microscopy, general biology, evolution (QH359-425), genetics (QH426-470), reproduction, ecology (QH540-549.5), cytology (QH573-671) |
| QK | Botany: seed plants, spore plants, anatomy, physiology, ecology |
| QL | Zoology: invertebrates, insects, vertebrates, animal behaviour, anatomy, embryology |
| QM | Human anatomy, with histology and embryology |
| QP | Physiology, neurophysiology, animal biochemistry, experimental pharmacology |
| QR | Microbiology: bacteria, cyanobacteria, microbial ecology, immunology (QR180-189.5), virology (QR355-502) |
| QE701-996.5 and QD415-436 | Paleontology, and biochemistry, outside the biology classes |

The National Library of Medicine uses its own classes for the preclinical sciences: QS Human Anatomy; QT Physiology; QU Biochemistry, Cell Biology and Genetics; QV Pharmacology; QW Microbiology and Immunology; QX Parasitology and Disease Vectors; QY Clinical Laboratory Pathology; QZ Pathology.

What this means for Biology 3.0: a librarian will shelve the volumes by these classes, so an optional `lcc` field in the metadata of a release is useful. The classes also show the old half of biology, natural history by organism, that bioRxiv shares no longer show.

## The organism axis

Two warnings come before the tables. First, no single source gives both the current tree and the counts. The Catalogue of Life gives counts but still sorts eukaryotes into five old kingdoms. Second, the tables give accepted, described, living species. They do not estimate the unknown ones (section 8 does). For eukaryotes the source is the base release of 4 December 2026, and the number is all accepted species minus those marked extinct. The Catalogue says that it holds just over 85% of about 2.4 million known living species.

| Group in the Catalogue of Life | Accepted species | Marked extinct |
| --- | --- | --- |
| Animalia | 1,622,524 | 131,203 |
| Plantae | 390,881 | 1,661 |
| Fungi | 157,091 | 153 |
| Chromista | 61,525 | 40,017 |
| Protozoa | 1,435 | not counted |
| Bacteria | 26,618 | not counted |
| Archaea | 800 | not counted |
| Viruses | 17,553 | not counted |

**A trap in the data.** The base release has no species at all for the red, green and glaucophyte algae, the euglenids or the metamonads. The phylum names are there with a count of 0. The extended release of 20 November 2026 has some. A figure made from the base release would show a world without algae.

**Viruses.** ICTV master species list 41 (first issued 20 March 2026, corrected 14 October 2026) has 17,554 species in 10 realms, 22 phyla and 427 families. The list before it had 7 realms, so most textbooks and most web pages are out of date. Monodnaviria is now Floreoviria, and three realms were split off.

| Realm | Species | What the reader meets |
| --- | --- | --- |
| Riboviria | 7,485 | RNA viruses and viruses that use reverse transcriptase: influenza, coronaviruses, HIV |
| Duplodnaviria | 6,522 | Tailed phages and herpesviruses |
| Floreoviria | 2,351 | Small DNA viruses, such as papillomaviruses and parvoviruses |
| Varidnaviria | 346 | Adenoviruses, poxviruses and giant viruses |
| Volvereviria | 131 | Small phages of the phiX174 kind |
| Efunaviria | 110 | Filamentous phages |
| Adnaviria | 34 | Rod-shaped and thread-shaped viruses of archaea |
| Pleomoviria | 23 | Viruses of archaea with an envelope and changing shape |
| Ribozyviria | 21 | Hepatitis delta virus and its relatives |
| Singelaviria | 11 | Phages and archaeal viruses with single jelly-roll coat proteins |
| No realm yet | 520 | |

Homes: B2, B9, B10, B12. Viroids and satellites go to B2, prions to N14.

**Bacteria and archaea.** Two systems count different things. LPSN lists names published by the rules: 23,008 species in 48 phyla (21 December 2026). GTDB groups genomes: release 232 of 15 April 2026 has 189,801 bacterial species clusters in 162 phyla and 10,122 archaeal clusters in 24 phyla. The gap between 23,008 names and about 200,000 clusters is itself a lesson for B1 and B15.

| Group | Accepted species in the Catalogue of Life | Home |
| --- | --- | --- |
| Pseudomonadota | 8,441 | B1, B3, B6 |
| Actinomycetota | 4,899 | B1, B7 |
| Cyanobacteriota | 4,829 | B1, P3, L14 |
| Bacillota | 3,878 | B1, B3, B6 |
| Bacteroidota | 2,956 | B1, B11 |
| Thermodesulfobacteriota | 312 | B5 |
| Mycoplasmatota | 235 | B1, T8 |
| Spirochaetota | 204 | B6 |
| Deinococcota | 143 | B8 |
| Planctomycetota, Verrucomicrobiota and Chlamydiota | 142, 83 and 20 | B5, B6 |
| Acidobacteriota | 83 | L11 |
| Chloroflexota, Aquificota and Thermotogota | 57, 32 and 54 | B8 |
| Minisyncoccota (the group long called CPR or Patescibacteria) | 2 | B15 |
| Archaea: Methanobacteriati | 714 | B8 |
| Archaea: Thermoproteati | 83 | B8 |
| Archaea: Nanobdellati (tiny archaea long called DPANN) | 2 | B8, B15 |
| Archaea: Promethearchaeati (the Asgard archaea) | 1 | E11 |

The last two rows show why a count is a bad measure of importance. The closest known relatives of our own cells have one named species in this list.

**Eukaryotes.** The baseline is the review of Burki and colleagues (2019). A review of August 2025 draws nine large groups and leaves several lineages without a place. A paper of November 2025 added the supergroup Disparia, and a preprint of April 2026 tests its limits again and finds that the place of Provora is still disputed. So the plan must hold this list as data with a date.

| Group | Contains | Home |
| --- | --- | --- |
| Opisthokonta (in Obazoa, in Amorphea) | Animals, fungi, choanoflagellates | A and P shelves, B4, E17 |
| Amoebozoa (in Amorphea) | Amoebae, slime moulds | B4, E19 |
| Archaeplastida | Red algae, glaucophytes, green algae, land plants | P3 |
| Stramenopiles (in SAR) | Diatoms, brown algae, water moulds | B4, P3, P6 |
| Alveolata (in SAR) | Ciliates, dinoflagellates, apicomplexans such as *Plasmodium* | B4, B16 |
| Rhizaria (in SAR) | Foraminifera, radiolarians, cercozoans | B4, E9 |
| Haptista | Haptophytes such as coccolithophores, centrohelids | B4, L14 |
| Pancryptista | Cryptophyte algae and relatives | B4 |
| Discoba | Euglenids, trypanosomes, jakobids | B4, B16 |
| Metamonada | *Giardia*, *Trichomonas* and other cells without ordinary mitochondria | B4, E11 |
| CRuMs | Small free-living flagellates and relatives | E15 |
| Disparia (proposed 2025) | Provora, Hemimastigophora, *Solarion*, *Meteora* | E15 |
| No agreed place | Telonemia, Ancyromonadida, Malawimonadida | E15 |

Described species for the algae and protists, from the two releases of the Catalogue of Life. The extended release merges other sources by program and includes fossils and units known only from DNA, so read these as orders of size: Foraminifera 9,327 living and 39,984 extinct (base); Ciliophora 8,609 (base); Ochrophyta 8,846, Rhodophyta 3,529, Chlorophyta 3,130, Charophyta 1,832, Oomycota 1,826, Euglenozoa 589, Haptophyta 292, Cryptophyta 158, Glaucophyta 13 (extended).

**Plants.** Accepted living species, base release.

| Division or class | Living species | Home |
| --- | --- | --- |
| Marchantiophyta, liverworts | 7,376 | P3, P14 |
| Bryophyta, mosses | 11,954 | P3, P14 |
| Anthocerotophyta, hornworts | 227 | P3, P14 |
| Lycopodiopsida, clubmosses, spikemosses and quillworts | 1,521 | P3 |
| Polypodiopsida, ferns with horsetails | 12,524 | P3 |
| Cycadopsida, cycads | 376 | P3 |
| Ginkgoopsida, *Ginkgo* | 1 (and 387 extinct) | P3 |
| Pinopsida, conifers | 836 | P3, L11 |
| Gnetophytes | The Catalogue gives them no class of their own | P3 |
| Magnoliopsida and Liliopsida, flowering plants | 269,291 and 85,112 | P1, P3, P14 |

**Fungi.** The 2024 Outline of Fungi has 19 phyla. All 19 are headings in the published text. In brackets is the number of living species in the base release, and "none" means that the Catalogue has no phylum of that name: Ascomycota (99,204); Basidiomycota (53,286); Aphelidiomycota (none); Basidiobolomycota (none); Blastocladiomycota (213); Calcarisporiellomycota (none); Chytridiomycota (1,008); Entomophthoromycota (332); Entorrhizomycota (13); Glomeromycota (357); Kickxellomycota (none); Monoblepharomycota (none); Mortierellomycota (none); Mucoromycota (1,022); Neocallimastigomycota (47); Olpidiomycota (none); Rozellomycota (1,222); Sanchytriomycota (2); Zoopagomycota (222). Ascomycota and Basidiomycota hold 97% of the species in this list. The microsporidia, parasites that live inside cells, are close to Rozellomycota, and their exact place is debated. Homes: P4 and P13, and B4 for the parasites.

**Animals.** There is no agreed number of phyla. The much quoted survey of Zhang counts 40. The Catalogue of Life uses 34, listed here. The order follows the usual textbook order, not a claim about the tree.

| Phylum | What it is | Living species | Home |
| --- | --- | --- | --- |
| Porifera | sponges | 9,880 | A1, E17 |
| Ctenophora | comb jellies | 182 | A1, E17 |
| Placozoa | placozoans | 4 | A1, E17 |
| Cnidaria | corals, jellyfish, anemones, myxozoan parasites | 14,620 | A1, L4, L17 |
| Xenacoelomorpha | simple flat marine worms, position disputed | 446 | A1, E17 |
| Dicyemida | parasites in the kidneys of octopus and squid | 122 | A1 |
| Orthonectida | parasites of marine invertebrates | 25 | A1 |
| Platyhelminthes | flatworms, flukes, tapeworms | 27,153 | A5, B16 |
| Gastrotricha | gastrotrichs | 905 | A5 |
| Rotifera | rotifers | 2,467 | A5 |
| Acanthocephala | thorny-headed worms, inside Rotifera in many trees | 1,330 | A5 |
| Gnathostomulida | jaw worms | 100 | A5 |
| Micrognathozoa | one species | 1 | A5 |
| Cycliophora | live on the mouthparts of lobsters | 2 | A5 |
| Entoprocta | goblet worms | 171 | A5 |
| Bryozoa | moss animals | 5,442 | A5 |
| Brachiopoda | lamp shells, large fossil record | 413 | A5, E4, E9 |
| Phoronida | horseshoe worms | 19 | A5 |
| Nemertea | ribbon worms | 1,372 | A5 |
| Annelida | segmented worms | 17,594 | A5, L11 |
| Sipuncula | peanut worms, inside Annelida in many trees | 205 | A5 |
| Mollusca | snails, bivalves, squid, octopus | 90,029 | A5, L4 |
| Chaetognatha | arrow worms | 132 | A5, L14 |
| Nematoda | roundworms | 19,669 | A5, B4, L11 |
| Nematomorpha | horsehair worms | 356 | A5 |
| Tardigrada | water bears | 1,458 | A5, A15 |
| Onychophora | velvet worms | 235 | A5 |
| Priapulida | penis worms | 23 | A5 |
| Kinorhyncha | mud dragons | 360 | A5 |
| Loricifera | loriciferans | 47 | A5 |
| Arthropoda | insects, spiders, crustaceans, centipedes and millipedes | 1,208,759 | A5, A11, A16 |
| Echinodermata | starfish, sea urchins, sea cucumbers | 7,762 | A5, L4 |
| Hemichordata | acorn worms and pterobranchs | 139 | A1, E17 |
| Chordata | lancelets, tunicates, vertebrates | 79,897 | A4, E17 |

Arthropods are 81% of the living animal species in this list. Chordates are 5%. A handbook that follows the interest of readers will do the reverse. That is allowed, but A1 and A5 must say it.

What this means for Biology 3.0: the draft constant `BRANCHES` has 31 branches and no large group is missing. Its phrases "and their relatives" hide groups that a program cannot see. Add these strings:

```text
Viroids, satellites and prions
Cyanobacteria
Water moulds and downy mildews
Foraminifera and radiolarians
Dinoflagellates, haptophytes and cryptophytes
Euglenids, trypanosomes and metamonads
Deep eukaryote branches with no settled place
Microsporidia, chytrids and other early fungi
Moss animals, lamp shells and horseshoe worms
Arrow worms
Velvet worms
Acorn worms
Xenacoelomorphs, dicyemids and orthonectids
```

Their homes are B2 and N14; B1 and P3; P4 and P6; B4 and E9; B4 and L14; B4 and B16; E15; P4; and A1 or A5 for the last five, with E17 for the last two. Store the full tables as one data file, `data/clades.yaml`, with the fields name, parent, source, release, date, living species and home. Fix the releases: MSL41, GTDB 232, Catalogue of Life base release of 4 December 2026. A yearly task compares them with the new releases. The 34 phyla can then also be the plate list of A1.

## The scale axis

No taxonomy above gives this axis as a list, but every one mixes it in. I recommend a tag `scale` on each volume and each chapter, with one to three of these eleven values: `molecule`, `complex`, `organelle`, `cell`, `tissue`, `organ`, `organism`, `population`, `community`, `ecosystem`, `biosphere`.

| Scale | Main shelf | The question at this scale |
| --- | --- | --- |
| molecule, complex | M, G | What shape is it, what does it bind, how fast does it act |
| organelle, cell | C, B, T | How do parts make a unit that lives, grows and divides |
| tissue, organ | D, A, H | How do cells build a form and share the work |
| organism | A, P, N | How does the whole keep itself going, move and choose |
| population | E, G, H | How do numbers and gene frequencies change |
| community, ecosystem | L, B | Who eats, helps or replaces whom, and where do energy and matter go |
| biosphere | L, X | How does life change the planet, and the planet life |

What this means for Biology 3.0: use the tag for three checks. Each level from middle school up has every scale at least once. Each undergraduate volume joins at least two neighbouring scales, because the explanation in biology usually sits one scale below the thing explained. Each scale has a plate that shows it beside the scale above and below. Time is a second ruler, from a bond that moves to a lineage that splits. Show it as a scale bar on figures and not as a tag.

## The way-of-working axis

Four values are enough: `observation`, `experiment`, `theory`, `computation`. bioRxiv, ERC and ANZSRC mark theory and computation in separate names (Systems Biology, LS8_15, group 3102), and they hide observation, which is the oldest way and the one a child can do.

| Way | Example homes | What the reader does |
| --- | --- | --- |
| observation | S1 to S8, L5, A18, E9, F13 | Counts, draws, sorts, keeps a field book, reads a slide |
| experiment | F4, F7, N2, E12 | Changes one thing, keeps a control, repeats |
| theory | F5, E2, E8, L7, T5 | Writes a model, proves a step, tests its prediction |
| computation | F6, F15, G5, M10, L9 | Analyses open data, simulates, checks against a known result |

What this means for Biology 3.0: add the tag to each lab and each `evidence` block, not to volumes. The check is by shelf: a shelf with no observation, or no theory, gets a note from the reviewer. Shelves M, C and G will lack observation at home, and shelves S and A will lack theory.

## The borders: in or out

| Border | Decision | Reason |
| --- | --- | --- |
| Biochemistry, chemical biology | In (shelf M) | Every biology list has them |
| General, organic and physical chemistry | Bridge only: F2, F3, F8 | There is no sibling handbook for chemistry, and M1 cannot start without it |
| Biology of disease, pathology, immunology, pharmacology, epidemiology | In (shelf H) | Three of them are open bioRxiv subjects and epidemiology is a closed one |
| Clinical practice, surgery, nursing, dentistry, doses, care | Out | Another profession with other evidence and a duty of care. The handbook gives no medical advice |
| Neuroscience, animal behaviour, biology of cognition and of mental illness | In (shelf N) | The largest subject of bioRxiv. PNAS and ERC LS5 include cognition |
| Social, educational and clinical psychology | Out, except F17 on learning biology | ERC puts them in the social sciences |
| Crop genetics, plant disease, soil biology, fish stocks, forests | In: P6, P7, P11, L4, L11 | ERC LS9_8 and LS9_9, and most people meet biology through food |
| Farm management, food law, timber and fleet economics | Out | Not questions about living things |
| Veterinary science | Comparative biology and shared diseases in (A4, X4), practice out | The same rule as for medicine |
| Human evolution, ancient DNA, physical anthropology | In: E5, E13, E14 | ANZSRC 440103 and 310501, UNESCO 2402 |
| Social and cultural anthropology, archaeology | Out, link only | Their methods and evidence are of another kind |
| Paleontology, biogeochemistry, global change biology | In: E9, L6, L12 | bioRxiv has Paleontology. The cycles are made by organisms |
| Rocks, oceans and climate as physics | Out: Physics B4, B6, B11 | Physics 3.0 plans them. L6, L12 and L14 link to them |
| Astrobiology | In: X1, with Physics A9 and A17 for planets and spectra | The question is about life, the data are astronomy |
| Biotechnology and bioengineering | In up to the design of the biological part (shelf T) | bioRxiv and ERC LS9. Factory design is out |
| Ethics, history, philosophy, education | In: F9, F10, F11, F17, F18 | bioRxiv has an education subject, ERC has LS7_15 |

**Biophysics.** Physics 3.0 plans B3 Biological Physics (undergraduate), B5 Medical Physics and B8 Molecular and Cellular Biophysics (graduate), and B12 Physics of the Brain (research), with T10 Active Matter and M12 Pattern Formation beside them. B8 there has chapters on single molecules, folding, structure from physics, fluctuation theorems, motors, membranes and noise. That overlaps with M6, M7, C3, T5 and T7 here. Decision: the derivation from physics lives there, and the molecule, its partners, its mutants and its disease live here. The subject "Biophysics" still needs graduate and research volumes in Biology 3.0 that name it, and M6 or M7, and M12, are the right ones. Hodgkin and Huxley is the test case, because Physics B3, Math C23 and N1 all want it: one home for the derivation (Physics B3), one for the theorem (Math C23), and in N1 and N4 the squid, the voltage clamp and the channel.

**Mathematical biology.** Math 3.0 plans C23 Mathematical Biology (graduate: Lotka-Volterra, Leslie matrices, SIR, branching processes, Fisher waves, Turing patterns) and C36 Mathematics of Evolution (research: Wright-Fisher, Moran, Kimura, the Kingman coalescent). Decision: proofs live there. F5, E2, E8, L7, H9 and T1 state the result, link to the proof, and spend their pages on data, assumptions and failures. Do not add a volume called Mathematical Biology here.

## Gaps that the secondary lists find in the draft

I read the titles of the 260 volumes against ANZSRC, ERC, Web of Science and UNESCO. Every bioRxiv subject can be covered. The lists show these thinner places:

| Missing or thin | Which list asks for it | What I recommend |
| --- | --- | --- |
| Fungi at graduate level: P4 is year 3, P13 is research | ANZSRC 310705, Web of Science Mycology | Candidate new graduate volume, "Fungal Biology". It also closes the jump from P4 to P13 |
| Marine biology at graduate level: L4 is year 3, L14 and L17 are research | ANZSRC 310305, LS8_13 | Candidate new graduate volume, "Marine Ecology", or a third part in L6 |
| Parasitology at graduate level: B4 is year 3, B16 is research | ANZSRC 320704, NLM QX | Chapters in L10 and B6, or widen B16 |
| Conservation at graduate level: L3 is year 3, L13 and L19 are research | ANZSRC 410401, LS8_3 | A named part in L9 |
| Vertebrate zoology above year 3 | ANZSRC 310914, bioRxiv Zoology | Chapters in A9 and A10, and let A18 cover vertebrates as well as insects |
| Freshwater ecology | ANZSRC 310304 | One part of L4 and a chapter in L6 |
| Industrial microbiology, fermentation, biofuels, food biotechnology | ANZSRC 3106, LS9_5, LS9_11 | A named part in T3. The home lab with yeast and food microbes is already allowed |
| Biological control, bioremediation, biosensors | ANZSRC 4103, LS9_7 | Chapters in L11 and T9 |
| Invasive species and fire ecology | ANZSRC 410202, 410205 | Chapters in L2, L8 and L13 |
| Ecotoxicology | LS9_12, ANZSRC 410201 | A chapter in H11 |
| Radiobiology | UNESCO 2418 | A chapter in G9, link to Physics B5 |
| Biomineralisation: bone, shell, coral | ANZSRC 370501 | A chapter in A9, link to L17 |
| Forensic biology | ANZSRC 319901 | Already in the coverage table: G4, G10 |
| Indigenous knowledge of living things | ANZSRC division 45 | A chapter in F9 or L3, written with sources from the communities |

The gaps are chapters in most cases. Only fungi and marine life have a good case for a new graduate volume. Both have an undergraduate and a research volume with nothing between them.

## The name

No book, handbook, journal or project with the title "Biology 3.0" came up in several searches. The nearest use is a Chinese review of 2022 in Scientia Sinica Vitae that calls the biology of the age of artificial intelligence "biology V3.0". The nearest repository to `biology-handbook` is Subhadeep998/Open-Biology-Handbook, ten chapters of examination notes under CC BY 4.0. Other open textbooks on GitHub have different names: the OpenStax biology books, docxology/biology_textbook and bvirrion/one-biology-book. The last one also wants to run from primary school to university.

What this means for Biology 3.0: both names are usable. "Biology 3.0" looks like "third edition" to a search engine, and the results fill with third editions of school books. So use "Biology 3.0, an open handbook" as the full title on the site and the covers.

## What this section means for the plan, in short

1. Keep the 27 bioRxiv names as the checked list. Note in the code that two are closed.
2. Add 13 strings to `BRANCHES`, and keep the full organism tables as a dated data file.
3. Fix the homes of the eight thin subjects before the shelf files are written.
4. Decide on two graduate volumes, for fungi and for marine life. Turn the other gaps into named chapters.
5. Use the ERC keywords in the review of a shelf, and record each keyword that is out of scope with the reason.
6. Teach the ten virus realms of 2026, and give the old name Monodnaviria once, since readers will meet it.

## Sources

- bioRxiv reporting interface, categories with counts for 2026: https://api.biorxiv.org/reporting/biorxiv/category_summary
- bioRxiv category pages, spelling of the 27 names (read in a search result): https://www.biorxiv.org/category/new-results-22
- medRxiv records, 1 to 19 December 2026: https://api.biorxiv.org/details/medrxiv/2026-12-01/2026-12-19
- ANZSRC 2020, Fields of Research, structure and definitions, workbook `anzsrc2020_for.xlsx` of 24 October 2025: https://www.abs.gov.au/statistics/classifications/australian-and-new-zealand-standard-research-classification-anzsrc/2020/anzsrc2020_for.xlsx
- ERC, Information for Applicants, Starting and Consolidator Grants, version 11.0, panels and keywords: https://ec.europa.eu/info/funding-tenders/opportunities/docs/2021-2027/horizon/guidance/information-for-applicants_he-erc-stg-cog_en.pdf
- ERC, Information for Applicants, Advanced Grants, version 5.0, for the comparison: https://ec.europa.eu/info/funding-tenders/opportunities/docs/2021-2027/horizon/guidance/information-for-applicants_he-erc-adg_v5.0_en.pdf
- NSF Directorate for Biological Sciences, slides of 15 October 2026, new structure: https://nsf-gov-resources.nsf.gov/files/BIO-VOH-Oct15-26-slides.pdf
- PNAS, author pages with the classifications (read in search results): https://www.pnas.org/author-center/submitting-your-manuscript
- PNAS, feeds by classification (read in search results): https://www.pnas.org/page/about/rss-classification
- Web of Science, research areas (read in search results): https://webofscience.zendesk.com/hc/en-us/articles/38543541713169-Research-Areas
- UNESCO nomenclature, codes in Spanish: https://auip.org/images/stories/DATOS/PDF/codigos_unesco.pdf
- MeSH, tree structure: https://www.nlm.nih.gov/mesh/intro_trees.html
- MeSH, linked data and query service, top headings: https://id.nlm.nih.gov/mesh/
- Gene Ontology, file of release 2026-07-26, roots and counts: https://current.geneontology.org/ontology/go-basic.obo
- Gene Ontology, licence: https://geneontology.org/docs/go-citation-policy/
- Library of Congress Classification, outline of class Q: https://www.loc.gov/aba/cataloging/classification/lcco/lcco_q.pdf
- NLM Classification, classes QS to QZ: https://classification.nlm.nih.gov/
- ICTV master species list 41, realms and counts: https://ictv.global/msl
- ICTV master species list 41, archived files: https://doi.org/10.5281/zenodo.19154110 and https://doi.org/10.5281/zenodo.23376199
- GTDB release 232, counts: https://gtdb.ecogenomic.org/stats/r232
- LPSN, counts of published names: https://lpsn.dsmz.de/text/numbers
- Catalogue of Life, base release of 4 December 2026, CC BY, counts by group: https://api.checklistbank.org/dataset/3LR and https://doi.org/10.48580/dgzzv
- Catalogue of Life, extended release of 20 November 2026, algae and protists: https://api.checklistbank.org/dataset/3LXR and https://doi.org/10.48580/dgzzc
- Burki and colleagues, The New Tree of Eukaryotes, 2019, baseline of supergroups: https://doi.org/10.1016/j.tree.2019.08.008
- Review of protists without a certain place, August 2025, nine large groups: https://pmc.ncbi.nlm.nih.gov/articles/PMC12388492/
- Valt and colleagues, November 2025, Disparia: https://doi.org/10.1038/s41586-025-09750-0
- Preprint of April 2026 on the deep eukaryote tree: https://doi.org/10.64898/2026.04.08.717153
- The 2024 Outline of Fungi, headings of the 19 phyla: https://pure.aber.ac.uk/ws/files/95865320/MYCOSPHERE_15_1_25.pdf
- Wijayawardene and colleagues, 2024, classes and phyla of Fungi: https://link.springer.com/article/10.1007/s13225-024-00540-z
- Zhang, 2013, animal biodiversity, 40 phyla: https://mapress.com/zootaxa/2013/f/zt03703p011.pdf
- "Biology V3.0" review, 2022 (title read in a search result): https://www.sciengine.com/SSV/doi/10.1360/SSV-2021-0298
- Nearest repository name: https://github.com/Subhadeep998/Open-Biology-Handbook
- Other open textbooks: https://github.com/docxology/biology_textbook, https://github.com/bvirrion/one-biology-book, https://github.com/openstax/osbooks-biology-bundle
- Physics 3.0 and Math 3.0 borders: the files `B-life-earth-technology.md` and `C-computation.md` of the two roadmaps

## Not confirmed in this section

- The live category menus of bioRxiv and medRxiv. Both sites refused my requests. The bioRxiv names come from the interface and from a search result. medRxiv may have more categories than the 48 that I saw, and its display spelling can differ from the lower-case strings.
- The present lists of PNAS and Web of Science at their own pages. The Web of Science list here is not complete.
- The English labels of the UNESCO codes. The server of the vocabulary was down, so I read the codes in Spanish and took the English labels from search results.
- The text of solicitation NSF 26-517. The page refused my request. The structure comes from the slides.
- The names of the clusters inside the four old NSF divisions. I did not list them, since the divisions are gone.
- The reuse licence of the ANZSRC workbook, of the ERC list, and of the GTDB and LPSN data. Check each one before the plan stores a copy (section 5 covers data licences).
- The number of headings in MeSH 2027.
- A current species count from AlgaeBase for the algae. The site did not show the numbers, so the algae counts here are from the Catalogue of Life and are too low.
- A single agreed number of animal phyla, and the exact nine groups of the 2025 protist review, which its figure shows and its text does not list.
- Trade marks and domain names for "Biology 3.0". I made only web searches, and the search budget of the session ended before a last round.
- The homes and gaps. I judged them from the titles of the draft catalogue, before the shelf files existed.
