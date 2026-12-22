# The graph

The volumes and their prerequisites form a directed graph with no cycles. This file gives its shape, the volumes that hold it up, and the edges to the two siblings. The generated blocks come from `python3 tools/regen.py`.

## The spine

A few volumes carry most of the map. They are written first, read twice, and drawn best, because a fault in them is a fault in a hundred others.

| Volume | Volumes that need it | What it gives |
| --- | --- | --- |
| C1 Cell Biology | 226 | The parts of a cell, their sizes, and the habit of looking |
| G1 Genetics | 194 | Genes, inheritance, mutation, the logic of a cross |
| F2 Chemistry for Biology, F3 Organic Chemistry for Biology | 180 and 174 | Bonds, water, acids, energy, and the molecules of life |
| M1 Proteins and Enzymes | 173 | Shape and function, binding, rates |
| G2 Molecular Biology | 141 | From gene to protein and its control |
| F1 Biology by the Numbers, F5 Mathematical Models in Biology | 130 and 129 | Size, rate and growth |
| F4 Experiments and Statistics | 120 | Design, controls, chance |
| E1 Evolution | 84 | The reason that the rest makes sense. Its idea runs through every volume (K10), so its true weight is larger than its count |
| C2 Molecular Biology of the Cell, F6 Programming for Biologists | 82 and 82 | The road to most graduate volumes |
| A2 Human Anatomy and Physiology | 62 | The road to the nervous and the health shelves |
| M2 Metabolism | 55 | Energy and matter in cells |

## Three roads out of the first year

1. **The road of the small:** C1, G1, M1, G2, C2, then the graduate volumes of shelves M, C, G and D.
2. **The road of the whole:** A1, E1, L1, L2, then shelves A, E and L, with F4 for the statistics.
3. **The road of the body:** A2, A3, H1, N1, H3, then shelves N and H.

F5 and F6 join the three roads, because each one now needs models and code. The volumes where the roads meet again are E2 Population Genetics, B5 Microbial Ecology and Microbiomes, G10 Quantitative and Statistical Genetics, H9 Infectious Disease Dynamics and N7 Computational Neuroscience.

## Edges to the siblings

| Sibling | Used for | Rule |
| --- | --- | --- |
| Math 3.0 | Probability, statistics, differential equations, linear algebra, networks, optimisation, machine learning | A volume names the Math 3.0 volume and gives a one-page reminder. It never proves again what Math 3.0 proves |
| Physics 3.0 | Diffusion, fluids, electricity, optics, statistical physics | The same rule. The biology of a physical idea belongs here, the physics there |

An edge to a sibling is a help and not a gate: a reader without the sibling volume can read on after the reminder, at the cost of taking some results as given.

## Shape

<!-- gen:graph -->
- volumes 260; biology edges 484; math3 edges 29; distinct math3 volumes 19
- Math 3.0 volumes used: C12, C23, C4, D12, N1, N10, N4, N8, P1, P15, P16, P2, P4, P5, S13, S15, S18, S21, S22
- Physics 3.0 volumes used: A9, B6, E1, E3, F1, M1, S9, T1, T2
- longest chain 17: S1 -> S3 -> S6 -> S9 -> S12 -> S16 -> S17 -> S18 -> S19 -> S23 -> E1 -> L1 -> L2 -> L6 -> L12 -> X5 -> X11
- sources 3: S1, S2, F12
- sinks 96: S27, F12, H5, A6, M9, N8, H11, L11, F18, F19, M12, M13, M14, M15, M16, C8, C9, C10, C11, C12, C13, G13, G17, G18, G19, G20, D7, D9, D10, D11, B10, B13, B14, B15, B16, P8, P9, P10, P11, P12, P13, P14, A12, A14, A15, A16, A17, A18, N10, N11, N12, N13, N14, N15, N16, N17, N18, N19, N20, H13, H14, H15, H16, H17, H19, H20, H21, H22, E11, E12, E13, E14, E15, E16, E17, E18, E19, E20, E21, L13, L16, L17, L18, L19, L20, T6, T9, T10, X1, X4, X6, X7, X8, X9, X10, X11

| Code | Title | Level | Direct prerequisites | Depth | Dependents (all) |
| --- | --- | --- | --- | --- | --- |
| S1 | Living Things Around Us | elementary | 0 | 1 | 256 |
| S2 | My Body | elementary | 0 | 1 | 252 |
| S3 | Plants and Seeds | elementary | 1 | 2 | 254 |
| S4 | Animals and Their Homes | elementary | 1 | 2 | 254 |
| S5 | Habitats and Food Webs | elementary | 2 | 3 | 104 |
| S6 | Life Cycles and Families | elementary | 2 | 3 | 252 |
| S7 | Staying Healthy | elementary | 1 | 2 | 251 |
| S8 | Life Long Ago | elementary | 2 | 4 | 103 |
| S9 | Cells | middle | 2 | 4 | 250 |
| S10 | The Variety of Life | middle | 2 | 5 | 102 |
| S11 | The Human Body | middle | 1 | 5 | 67 |
| S12 | Plants at Work | middle | 1 | 5 | 245 |
| S13 | Reproduction and Heredity | middle | 1 | 5 | 208 |
| S14 | Ecosystems | middle | 2 | 6 | 2 |
| S15 | Evolution at School | middle | 2 | 6 | 99 |
| S16 | The Chemistry of Life | high | 1 | 6 | 243 |
| S17 | Cells and Energy | high | 1 | 7 | 237 |
| S20 | How Plants Live | high | 1 | 8 | 2 |
| S21 | How Bodies Work | high | 2 | 8 | 66 |
| S24 | Ecology and Conservation | high | 2 | 8 | 1 |
| S25 | Biology Experiments and Data | high | 1 | 7 | 218 |
| S18 | Genes and Inheritance | high | 3 | 8 | 206 |
| S19 | DNA, Proteins and Biotechnology | high | 1 | 9 | 101 |
| S22 | Microbes, Immunity and Disease | high | 2 | 10 | 2 |
| S23 | Evolution and the Tree of Life | high | 2 | 10 | 98 |
| S26 | Olympiad Biology: Cells, Genes and Physiology | high | 2 | 11 | 1 |
| S27 | Olympiad Biology: Organisms, Evolution and Ecology | high | 3 | 12 | 0 |
| F2 | Chemistry for Biology | undergraduate | 1 | 7 | 180 |
| F3 | Organic Chemistry for Biology | undergraduate | 1 | 8 | 174 |
| F4 | Experiments and Statistics | undergraduate | 1 | 8 | 120 |
| F12 | Everyday Biology | undergraduate | 0 | 1 | 0 |
| C1 | Cell Biology | undergraduate | 1 | 8 | 225 |
| F1 | Biology by the Numbers | undergraduate | 1 | 9 | 130 |
| G1 | Genetics | undergraduate | 2 | 9 | 194 |
| A1 | Animal Diversity | undergraduate | 1 | 11 | 42 |
| E1 | Evolution | undergraduate | 2 | 11 | 84 |
| L5 | Field Biology | undergraduate | 1 | 12 | 7 |
| F5 | Mathematical Models in Biology | undergraduate | 1 | 10 | 129 |
| F6 | Programming for Biologists | undergraduate | 1 | 9 | 82 |
| F9 | History of Biology | undergraduate | 1 | 12 | 5 |
| F11 | Bioethics and Biosafety | undergraduate | 1 | 10 | 17 |
| M1 | Proteins and Enzymes | undergraduate | 2 | 9 | 173 |
| F7 | Laboratory Methods | undergraduate | 2 | 10 | 22 |
| M2 | Metabolism | undergraduate | 1 | 10 | 55 |
| G2 | Molecular Biology | undergraduate | 2 | 10 | 141 |
| B1 | Microbiology | undergraduate | 1 | 10 | 41 |
| P1 | Plant Biology | undergraduate | 1 | 9 | 20 |
| A2 | Human Anatomy and Physiology | undergraduate | 2 | 9 | 62 |
| E4 | The History of Life | undergraduate | 2 | 12 | 7 |
| L1 | Ecology | undergraduate | 2 | 12 | 34 |
| F8 | Physical Chemistry for Biology | undergraduate | 2 | 11 | 35 |
| F10 | Philosophy of Biology | undergraduate | 1 | 13 | 4 |
| C2 | Molecular Biology of the Cell | undergraduate | 1 | 11 | 82 |
| G3 | Genomics | undergraduate | 2 | 11 | 37 |
| G4 | Human Genetics | undergraduate | 2 | 11 | 12 |
| D1 | Developmental Biology | undergraduate | 1 | 11 | 15 |
| B2 | Virology | undergraduate | 2 | 11 | 8 |
| B3 | Microbial Physiology and Genetics | undergraduate | 3 | 11 | 23 |
| B4 | Protists and Parasites | undergraduate | 2 | 12 | 1 |
| P2 | Plant Physiology | undergraduate | 2 | 11 | 10 |
| P3 | Plant and Algal Diversity | undergraduate | 2 | 12 | 1 |
| P4 | Fungi | undergraduate | 1 | 11 | 1 |
| A3 | Animal Physiology | undergraduate | 3 | 12 | 13 |
| A4 | Vertebrates | undergraduate | 2 | 12 | 2 |
| A5 | Insects and Other Invertebrates | undergraduate | 2 | 12 | 3 |
| N1 | Neuroscience | undergraduate | 2 | 11 | 19 |
| N2 | Animal Behaviour | undergraduate | 3 | 12 | 6 |
| H1 | Immunology | undergraduate | 2 | 11 | 16 |
| H4 | Epidemiology and Public Health | undergraduate | 2 | 11 | 9 |
| H5 | Nutrition | undergraduate | 2 | 11 | 0 |
| E2 | Population Genetics | undergraduate | 2 | 12 | 35 |
| E3 | Phylogenetics | undergraduate | 2 | 12 | 34 |
| E5 | Human Evolution | undergraduate | 1 | 13 | 2 |
| L2 | Populations and Communities | undergraduate | 2 | 13 | 21 |
| L3 | Conservation Biology | undergraduate | 1 | 13 | 2 |
| L4 | Marine and Freshwater Biology | undergraduate | 2 | 13 | 4 |
| T2 | Synthetic Biology | undergraduate | 3 | 11 | 7 |
| M3 | Structural Biology | undergraduate | 1 | 12 | 16 |
| G5 | Bioinformatics Algorithms | undergraduate | 1 | 12 | 5 |
| A6 | Tissues and Comparative Anatomy | undergraduate | 2 | 13 | 0 |
| N3 | Sensory Biology | undergraduate | 1 | 12 | 10 |
| H2 | Pharmacology | undergraduate | 2 | 12 | 5 |
| H3 | The Mechanisms of Disease | undergraduate | 2 | 12 | 7 |
| T1 | Systems Biology | undergraduate | 2 | 11 | 10 |
| F13 | Microscopy and Imaging | graduate | 2 | 12 | 1 |
| F14 | Statistical Modelling for Biology | graduate | 2 | 11 | 36 |
| F15 | Machine Learning for Biology | graduate | 1 | 12 | 10 |
| F16 | Research Practice in the Life Sciences | graduate | 2 | 11 | 2 |
| F17 | How People Learn Biology | graduate | 2 | 14 | 1 |
| M4 | Chemical Biology | graduate | 2 | 12 | 3 |
| M5 | Enzymology | graduate | 2 | 12 | 3 |
| M6 | Protein Folding and Dynamics | graduate | 1 | 13 | 5 |
| M7 | Methods of Structure Determination | graduate | 1 | 13 | 2 |
| M8 | Bioenergetics | graduate | 2 | 13 | 7 |
| M9 | Lipids and Glycans | graduate | 2 | 12 | 0 |
| C3 | Cytoskeleton and Cell Mechanics | graduate | 2 | 12 | 5 |
| C4 | Cell Signalling | graduate | 2 | 12 | 15 |
| C5 | Cell Cycle, Division and Death | graduate | 1 | 12 | 7 |
| C6 | Organelles and Membrane Traffic | graduate | 1 | 12 | 5 |
| G6 | Transcription and Gene Regulation | graduate | 1 | 12 | 9 |
| G7 | Chromatin and Epigenetics | graduate | 2 | 12 | 7 |
| G8 | RNA Biology | graduate | 1 | 12 | 2 |
| G9 | DNA Replication, Repair and Recombination | graduate | 1 | 12 | 8 |
| G10 | Quantitative and Statistical Genetics | graduate | 3 | 13 | 7 |
| G11 | Genome Editing | graduate | 3 | 12 | 4 |
| D2 | Stem Cells | graduate | 2 | 12 | 5 |
| D3 | Evolution of Development | graduate | 2 | 13 | 1 |
| D4 | Reproductive Biology | graduate | 2 | 12 | 1 |
| D5 | The Biology of Ageing | graduate | 2 | 13 | 1 |
| B5 | Microbial Ecology and Microbiomes | graduate | 3 | 13 | 7 |
| B6 | Bacterial Pathogenesis | graduate | 2 | 12 | 1 |
| B7 | Antibiotics and Resistance | graduate | 1 | 12 | 1 |
| B8 | Archaea and Life at the Extremes | graduate | 2 | 13 | 7 |
| B9 | Molecular Virology | graduate | 2 | 12 | 6 |
| P5 | Plant Development and Genetics | graduate | 2 | 12 | 2 |
| P6 | Plant Immunity and Symbiosis | graduate | 2 | 12 | 2 |
| P7 | Crop Science and Breeding | graduate | 2 | 14 | 1 |
| A7 | Endocrinology | graduate | 2 | 13 | 1 |
| A8 | Heart, Lungs and Kidneys | graduate | 1 | 13 | 1 |
| A9 | Biomechanics | graduate | 1 | 13 | 2 |
| A10 | Environmental and Exercise Physiology | graduate | 1 | 13 | 1 |
| A11 | Entomology | graduate | 3 | 13 | 2 |
| N4 | Cellular and Molecular Neuroscience | graduate | 2 | 12 | 7 |
| N5 | Neural Circuits and Systems | graduate | 1 | 13 | 7 |
| N6 | Cognitive Neuroscience | graduate | 2 | 13 | 2 |
| N7 | Computational Neuroscience | graduate | 3 | 12 | 5 |
| N8 | Neural Development | graduate | 2 | 13 | 0 |
| N9 | Behavioural Ecology | graduate | 3 | 13 | 5 |
| H6 | Molecular Pathology | graduate | 2 | 13 | 3 |
| H7 | Molecular Immunology | graduate | 2 | 13 | 7 |
| H8 | Cancer Biology | graduate | 2 | 13 | 2 |
| H9 | Infectious Disease Dynamics | graduate | 2 | 12 | 5 |
| H10 | Drug Discovery | graduate | 2 | 13 | 1 |
| H11 | Toxicology | graduate | 2 | 13 | 0 |
| H12 | Clinical Trials and Evidence | graduate | 3 | 13 | 1 |
| E6 | Molecular Evolution | graduate | 3 | 13 | 13 |
| E7 | Speciation | graduate | 2 | 13 | 2 |
| E8 | Evolutionary Theory | graduate | 1 | 13 | 7 |
| E9 | Palaeobiology and Macroevolution | graduate | 3 | 13 | 4 |
| L6 | Ecosystems and Biogeochemistry | graduate | 3 | 14 | 8 |
| L7 | Theoretical Ecology | graduate | 1 | 14 | 5 |
| L8 | Biogeography and Macroecology | graduate | 2 | 14 | 2 |
| L9 | Quantitative Field Ecology | graduate | 3 | 14 | 6 |
| L10 | Disease Ecology | graduate | 2 | 14 | 2 |
| L11 | Soils, Forests and Farms | graduate | 1 | 15 | 0 |
| T3 | Bioengineering | graduate | 2 | 12 | 2 |
| T4 | Gene Circuits and Networks | graduate | 2 | 13 | 5 |
| T5 | Stochastic Living Systems | graduate | 2 | 12 | 3 |
| F18 | Research in Biology Education | research | 1 | 15 | 0 |
| F19 | Frontiers of Bioimaging | research | 2 | 13 | 0 |
| F20 | Reproducibility and Causal Inference in the Life Sciences | research | 2 | 12 | 1 |
| M10 | Structure Prediction and Molecular Simulation | research | 2 | 14 | 2 |
| M11 | Protein Design | research | 1 | 15 | 1 |
| M12 | Molecular Machines | research | 2 | 14 | 0 |
| M13 | Disordered Proteins and Condensates | research | 2 | 14 | 0 |
| M14 | Metabolic Regulation and Metabolomics | research | 2 | 13 | 0 |
| M15 | Natural Products and Biosynthesis | research | 2 | 13 | 0 |
| M16 | Metals and Redox Biology | research | 1 | 14 | 0 |
| C7 | Protein Quality Control and Autophagy | research | 1 | 13 | 1 |
| C8 | Mitochondria and Organelle Contacts | research | 2 | 14 | 0 |
| C9 | Mechanobiology and Cell Migration | research | 1 | 13 | 0 |
| C10 | Chromosome Segregation and Genome Stability | research | 2 | 13 | 0 |
| C11 | Senescence and the Ways Cells Die | research | 1 | 13 | 0 |
| C12 | Signalling Dynamics and Cell Decisions | research | 2 | 14 | 0 |
| C13 | Cell Shape, Polarity and Cilia | research | 2 | 13 | 0 |
| G12 | Single-Cell and Spatial Genomics | research | 2 | 13 | 4 |
| G13 | The Genome in Three Dimensions | research | 2 | 13 | 0 |
| G14 | Genome Language Models | research | 3 | 13 | 3 |
| G15 | The Genetics of Complex Traits | research | 1 | 14 | 1 |
| G16 | Rare Variants and Genomic Medicine | research | 1 | 14 | 1 |
| G17 | Mobile DNA and Genome Conflict | research | 2 | 14 | 0 |
| G18 | Non-Coding RNA and RNA Modification | research | 1 | 13 | 0 |
| G19 | Pangenomes and Genome Assembly | research | 1 | 13 | 0 |
| G20 | Translation and Proteomics | research | 2 | 14 | 0 |
| G21 | Frontiers of Genome Engineering | research | 2 | 13 | 1 |
| D6 | Morphogenesis and Pattern Formation | research | 2 | 13 | 1 |
| D7 | Organoids and Embryo Models | research | 2 | 13 | 0 |
| D8 | Regeneration | research | 1 | 13 | 1 |
| D9 | Why We Age | research | 2 | 14 | 0 |
| D10 | Meiosis, Gametes and Fertility | research | 2 | 13 | 0 |
| D11 | Cell Fate and Lineage | research | 2 | 14 | 0 |
| B10 | Phages and Bacterial Immunity | research | 2 | 12 | 0 |
| B11 | The Human Microbiome | research | 3 | 14 | 1 |
| B12 | Virus Evolution and Emergence | research | 2 | 14 | 3 |
| B13 | Biofilms and Microbial Societies | research | 2 | 14 | 0 |
| B14 | The Evolution of Drug Resistance | research | 2 | 14 | 0 |
| B15 | The Uncultured Majority | research | 2 | 14 | 0 |
| B16 | Malaria and Other Parasitic Diseases | research | 2 | 14 | 0 |
| P8 | Photosynthesis | research | 2 | 14 | 0 |
| P9 | Plant Signalling | research | 2 | 13 | 0 |
| P10 | Plants in a Changing Climate | research | 2 | 15 | 0 |
| P11 | Crop Engineering | research | 2 | 15 | 0 |
| P12 | Nitrogen Fixation | research | 1 | 13 | 0 |
| P13 | Fungal Networks and Fungal Disease | research | 2 | 13 | 0 |
| P14 | The Evolution of Plants | research | 3 | 13 | 0 |
| A12 | Metabolic Physiology, Obesity and Diabetes | research | 1 | 14 | 0 |
| A13 | Circadian Clocks | research | 2 | 13 | 1 |
| A14 | Muscle, Locomotion and Flight | research | 2 | 14 | 0 |
| A15 | Animals at the Limits | research | 2 | 14 | 0 |
| A16 | Insect Societies, Vectors and Decline | research | 2 | 14 | 0 |
| A17 | Heart and Vessels in Health and Disease | research | 2 | 14 | 0 |
| A18 | Animal Systematics and Species Discovery | research | 2 | 14 | 0 |
| N10 | Connectomics | research | 2 | 14 | 0 |
| N11 | Learning and Memory | research | 2 | 13 | 0 |
| N12 | Sleep | research | 2 | 14 | 0 |
| N13 | Movement and Decisions | research | 2 | 14 | 0 |
| N14 | Neurodegeneration | research | 2 | 14 | 0 |
| N15 | The Biology of Mental Illness | research | 3 | 15 | 0 |
| N16 | Pain, Touch and the Inner Senses | research | 2 | 14 | 0 |
| N17 | Consciousness | research | 2 | 14 | 0 |
| N18 | Neurotechnology | research | 2 | 14 | 0 |
| N19 | Animal Minds and Communication | research | 2 | 14 | 0 |
| N20 | Collective Behaviour | research | 2 | 14 | 0 |
| H13 | Cancer Genomics and Evolution | research | 2 | 14 | 0 |
| H14 | Cancer Immunotherapy | research | 2 | 14 | 0 |
| H15 | Autoimmunity, Allergy and Inflammation | research | 2 | 14 | 0 |
| H16 | Vaccines | research | 2 | 14 | 0 |
| H17 | HIV, Tuberculosis and Viral Hepatitis | research | 3 | 14 | 0 |
| H18 | Emerging Infections and Pandemics | research | 2 | 15 | 2 |
| H19 | Gene and Cell Therapy | research | 2 | 14 | 0 |
| H20 | New Kinds of Medicine | research | 1 | 14 | 0 |
| H21 | Precision Medicine and Evidence | research | 2 | 15 | 0 |
| H22 | Digital Pathology and Disease Atlases | research | 2 | 14 | 0 |
| E10 | The Origin of Life | research | 2 | 14 | 3 |
| E11 | The Origin of Eukaryotes | research | 3 | 14 | 0 |
| E12 | Experimental Evolution | research | 3 | 14 | 0 |
| E13 | Ancient DNA | research | 2 | 14 | 0 |
| E14 | Human Origins | research | 3 | 14 | 0 |
| E15 | The Tree of Life | research | 2 | 14 | 0 |
| E16 | The Genomics of Adaptation | research | 2 | 14 | 0 |
| E17 | The Origin of Animals | research | 2 | 14 | 0 |
| E18 | Mass Extinctions | research | 2 | 15 | 0 |
| E19 | Major Transitions and Multicellularity | research | 2 | 14 | 0 |
| E20 | Hybrids and the Genomics of Speciation | research | 2 | 14 | 0 |
| E21 | Dinosaurs and the Origin of Birds | research | 2 | 14 | 0 |
| L12 | Global Change Biology | research | 2 | 15 | 2 |
| L13 | The Biodiversity Crisis | research | 3 | 15 | 0 |
| L14 | The Ocean Biosphere | research | 3 | 15 | 2 |
| L15 | Stability, Food Webs and Tipping Points | research | 1 | 15 | 2 |
| L16 | Movement Ecology | research | 2 | 15 | 0 |
| L17 | Rainforests and Coral Reefs | research | 3 | 15 | 0 |
| L18 | Metabolic Theory and Scaling | research | 2 | 15 | 0 |
| L19 | Restoration, Rewilding and De-Extinction | research | 2 | 15 | 0 |
| L20 | Coevolution and Species Interactions | research | 2 | 15 | 0 |
| T6 | Metabolic Modelling | research | 2 | 13 | 0 |
| T7 | Information and Noise in Cells | research | 2 | 14 | 2 |
| T8 | Minimal Cells and Synthetic Genomes | research | 2 | 13 | 3 |
| T9 | Engineered Living Systems | research | 2 | 14 | 0 |
| T10 | Tissue Engineering and Biomaterials | research | 2 | 13 | 0 |
| X1 | Astrobiology | research | 1 | 15 | 0 |
| X2 | The Virtual Cell | research | 3 | 15 | 1 |
| X3 | What Is Life? | research | 3 | 15 | 1 |
| X4 | One Health | research | 2 | 16 | 0 |
| X5 | The Living Planet | research | 3 | 16 | 1 |
| X6 | Biosecurity and the Governance of Biology | research | 2 | 16 | 0 |
| X7 | Brain, Body and Immunity | research | 3 | 15 | 0 |
| X8 | Gene Drives and Engineered Wild Populations | research | 3 | 15 | 0 |
| X9 | Bioelectricity | research | 3 | 14 | 0 |
| X10 | AI and the Practice of Biology | research | 3 | 16 | 0 |
| X11 | Open Problems in Biology | research | 3 | 17 | 0 |
<!-- /gen -->
