# Shelf M: Molecules of life

This shelf shows how the molecules of living things are built, how they move, and how they do work. It starts with three undergraduate volumes: proteins and enzymes (M1), the reactions that feed and build a cell (M2), and the shapes of molecules in three dimensions (M3). Six graduate volumes then go deep into one question each: chemistry as a tool to study life (M4), the speed of enzymes (M5), how a chain folds and moves (M6), how a structure is measured (M7), how cells turn food and light into ATP (M8), and the two families of molecules that genes do not spell out, lipids and glycans (M9). Seven research volumes reach the open problems of 2026: prediction and simulation (M10), design (M11), machines (M12), proteins without a fixed shape (M13), the control of metabolism (M14), natural products (M15), and metals and redox chemistry (M16). The borders are these. F2, F3 and F8 teach the chemistry and the thermodynamics, and this shelf uses them. F7 and F13 teach laboratory work and light microscopy. Shelf C takes the molecules into the cell: membranes and transport (C2), the skeleton (C3), signals (C4), traffic (C6), chaperones and degradation (C7), and mitochondria as organelles (C8). Shelf G owns the path from gene to protein, RNA (G8) and proteomics (G20). Shelf T owns gene circuits and genome-scale models of metabolism (T6). Medicines have their homes in H2, H10 and H20. Physics 3.0 has the physics of folding, motors and membranes in physics3:B3 and physics3:B8, and Math 3.0 has the Fourier transform and the theory of random processes. This shelf links to them and does not teach them again.

**State of this file.** M10 and M11 have no plan yet. Question Q13 in [51-open-questions.md](../51-open-questions.md) asks who writes them.

| Code | Title | Level | Year or grades | Pages | Milestone |
| --- | --- | --- | --- | --- | --- |
| M1 | Proteins and Enzymes | undergraduate | 2 | 460 | From a sequence and a rate table to what a protein does and how fast |
| M2 | Metabolism | undergraduate | 2 | 440 | Follow every carbon atom and every ATP from glucose to carbon dioxide |
| M3 | Structural Biology | undergraduate | 4 | 420 | Read a structure, judge its quality and explain a function from it |
| M4 | Chemical Biology | graduate | | 400 | Plan a chemical probe experiment with the right controls |
| M5 | Enzymology | graduate | | 400 | Find a mechanism from rates, isotopes and inhibitors |
| M6 | Protein Folding and Dynamics | graduate | | 430 | Stability, folding rates and motions from real data |
| M7 | Methods of Structure Determination | graduate | | 440 | From raw images or spots to a map and a checked model |
| M8 | Bioenergetics | graduate | | 400 | The full energy account of a membrane that makes ATP |
| M9 | Lipids and Glycans | graduate | | 400 | Read the mass, the structure and the function of a lipid or a glycan |
| M10 | Structure Prediction and Molecular Simulation | research | | 400 | Test a prediction and a simulation against experiment |
| M11 | Protein Design | research | | 380 | A design plan with its tests, its controls and its limits |
| M12 | Molecular Machines | research | | 380 | Link the structures, steps and forces of one machine |
| M13 | Disordered Proteins and Condensates | research | | 360 | Decide if a condensate matters for a function |
| M14 | Metabolic Regulation and Metabolomics | research | | 380 | Find which step controls a flux, with tracer data |
| M15 | Natural Products and Biosynthesis | research | | 360 | From a gene cluster to a predicted molecule |
| M16 | Metals and Redox Biology | research | | 350 | Follow one metal from the soil or the food to its protein |

Totals: 16 volumes, 6,400 pages; 3 undergraduate (1,320 pages), 6 graduate (2,470 pages), 7 research (2,610 pages).

### M1 Proteins and Enzymes

```yaml
code: M1
title: Proteins and Enzymes
slug: proteins-and-enzymes
shelf: M
level: undergraduate
year: 2
prereqs: [C1, F3]
math3: []
physics3: []
pages: 460
fields: ["Biochemistry", "Molecular Biology"]
status: planned
```

**Why read it.** Proteins carry oxygen in your blood, digest your lunch and copy your DNA. After this volume you can look at the sequence, the shape and the rate of a protein and say what it does, how fast it works and what can stop it.

**Milestone.** The reader takes the original rate table of Michaelis and Menten (1913), fits the maximum rate and the Michaelis constant with error bars, and predicts from pH and oxygen pressure how much oxygen human haemoglobin gives up in a working muscle.

**Chapters.** 1 Proteins do most of the work: what do hair, haemoglobin and the enzyme of saliva have in common? Each is a chain with a shape that fits its job. 2 Twenty side chains: why does the same chain have oily and charged parts? The 20 amino acids, their charge at each pH, and the isoelectric point. 3 Reading a sequence: how do you know the order of the links? Purify, cut and read; Sanger showed with insulin that a protein has one exact sequence. 4 Helices, sheets and turns: why does a chain coil? The flat peptide bond and backbone hydrogen bonds allow few regular shapes. 5 Folds and partners: how does one chain become a machine part? Domains, and subunits that join. 6 The sequence holds the fold: how does a chain find its shape? Anfinsen unfolded ribonuclease A and it folded again; water and oily side chains explain most of the stability. 7 Strong fibres: why is a tendon stronger than jelly? Collagen, keratin and silk, and why a lack of vitamin C weakens collagen. 8 Holding on: how tightly does a protein hold its partner? Binding curves, the dissociation constant, and myoglobin. 9 Haemoglobin takes turns: why does blood load oxygen in the lung and release it in muscle? Four subunits change together; acid, 2,3-bisphosphoglycerate, and sickle cell disease. 10 How enzymes speed up reactions: what does an enzyme change, and what does it not change? It binds the transition state best and lowers the barrier; the equilibrium stays. 11 Measuring speed: what do Vmax and Km mean? The Michaelis-Menten model, turnover, efficiency, and the errors of straight-line plots. 12 Inside the active site: what do the side chains do? Chymotrypsin, lysozyme and carbonic anhydrase step by step, with the evidence for each step. 13 Helpers: why do we need vitamins and metals? Cofactors do the chemistry that side chains cannot do. 14 Blocking an enzyme: how do aspirin and HIV medicines work? Reversible, irreversible and transition-state inhibitors. 15 Switching enzymes on and off: why does the stomach not digest itself at once? Feedback, allosteric control, phosphates and inactive precursors. 16 Families of proteins: where do new proteins come from? Gene duplication, the globins, and why the same catalytic triad arose more than once.

**Pictures.** The twenty side chains as one plate, grouped by charge and size. Myoglobin (PDB 1MBN), the first protein structure. Strip of four panels: chain, helix, domain, four subunits. Human haemoglobin without oxygen (2DN2) and with oxygen (2DN1), one over the other. Sickle cells and round cells in a blood smear, and the contact in the fibre (2HBS). The collagen triple helix (1CAG). Hen lysozyme with a sugar chain in its cleft (1HEW). Mechanism strip of six panels: chymotrypsin (4CHA) cuts a peptide bond. HIV protease with indinavir (1HSG). One reaction with and without its enzyme, with equal ends. The oxygen curves of myoglobin and haemoglobin.

**Labs.** Home: catalase in potato, raw against cooked, with drugstore 3% hydrogen peroxide, foam height against amount (goggles, open cup, no closed bottle). Home: fresh and cooked pineapple on gelatin, which shows a protease and its loss by heat. Home: egg white with heat, salt and lemon juice. Data labs: refit the 1913 rate tables; draw a histogram of turnover numbers from BRENDA (CC BY 4.0); compare globin sequences from UniProt; open the structures from the Protein Data Bank (CC0). Strong acids, stains and acrylamide stay in a supervised laboratory (F7).

**Simulations.** `titrate`: charge of a peptide against pH; check: glycine with pKa values 2.34 and 9.60 has its isoelectric point at 5.97. `helix`: atoms on a helix; check: 3.6 residues of 1.5 Å rise give a pitch of 5.4 Å. `bind`: the exact quadratic equation for binding; check: with very little protein the curve becomes a hyperbola with its half point at the dissociation constant. `mwc`: two-state allosteric model; check: when the tense state is absent, the curve is a hyperbola, and the Hill slope never exceeds the number of sites. `mm`: enzyme, substrate, complex and product in time; check: total enzyme and total substrate plus product stay constant to rounding error.

**Sources.** Berg, Tymoczko, Gatto and Stryer, *Biochemistry*; Nelson and Cox, *Lehninger Principles of Biochemistry* (8th edition, 2021); Ahern, Rajagopal and Tan, *Biochemistry Free For All* (open text); Johnson and Goody, "The original Michaelis constant", Biochemistry (2011), with a translation of the 1913 paper.

**Lean.** The steady-state rate law gives half of Vmax when the substrate equals Km (Th55). The Hill function rises with concentration, and EC90 divided by EC10 is 81^(1/n) (Th57). The Hill slope of the two-state allosteric model is at most n (Th58). The quadratic binding equation has exactly one root between zero and the smaller total. Lean checks the models, and the rate tables check that the models fit an enzyme.

**Links.** Uses C1 and F3, with the kinetics of F5 beside it. Links to math3:N4 Ordinary Differential Equations. Opens M2 Metabolism, F7 Laboratory Methods, F8 Physical Chemistry for Biology and G2 Molecular Biology.

### M2 Metabolism

```yaml
code: M2
title: Metabolism
slug: metabolism
shelf: M
level: undergraduate
year: 2
prereqs: [M1]
math3: []
physics3: []
pages: 440
fields: ["Biochemistry", "Physiology"]
status: planned
```

**Why read it.** A yeast cell, an oak and you break down sugar with almost the same steps. This volume gives you the map: where food goes, where ATP comes from, and why a change in one enzyme can make a child ill and a diet can help.

**Milestone.** The reader follows each carbon atom of glucose to carbon dioxide, counts the ATP with stated assumptions (30 to 32 for each glucose in animal cells, not 38), and explains from one map what changes in a person after one night and after one week without food.

**Chapters.** 1 The map: how can thousands of reactions make sense? A few hubs, a few carriers, and paths that break down or build up; Buchner showed in 1897 that yeast juice without cells ferments sugar. 2 ATP pays for work: does the breaking of a bond give energy? No, a bond costs energy to break; ATP hydrolysis releases energy because the products with water are more stable and the cell keeps ATP far from equilibrium. 3 Carriers of electrons: how does food give up its electrons? NAD, FAD and reduction potentials. 4 Splitting sugar: how does a cell get ATP without oxygen? The ten steps of glycolysis, with the steps that control it. 5 When oxygen is short: why does bread rise? Fermentation to ethanol or lactate returns NAD to glycolysis; lactate is a fuel and not a waste. 6 The citric acid cycle: where does the carbon dioxide in your breath come from? Eight steps strip electrons from acetyl groups and supply building parts. 7 The respiratory chain: how does oxygen make most of the ATP? Electron flow moves protons, and protons turn ATP synthase; M8 gives the mechanism. 8 Sugar from air: how does a leaf make sugar? The Calvin cycle and its costs; P2 and P8 give the plant side. 9 Making and storing glucose: what feeds the brain at night? Gluconeogenesis and glycogen, and why each direction has its own enzymes. 10 The other path for sugar: why do some people get anaemia after fava beans? The pentose phosphate path makes NADPH and ribose, and some forms of *G6PD* make red cells sensitive. 11 Burning fat: where does the fat go in weight loss? Most of its mass leaves as carbon dioxide; beta oxidation and ketone bodies. 12 Building fats and cholesterol: how do two-carbon units become a membrane? Fatty acid synthase, and HMG-CoA reductase as the target of statins. 13 Nitrogen in and out: why do mammals make urea and birds make uric acid? Amino groups, the urea cycle and the cost of each waste. 14 Amino acids and nucleotides: what can your body not make? Essential amino acids, one-carbon units, purines and pyrimidines, and gout. 15 One body, many organs: how do liver, muscle, fat and brain share fuel? Insulin and glucagon, the fed state, the fast, and hard exercise. 16 When one step fails, and how paths evolved: what do rare diseases teach? Phenylketonuria and McArdle disease, newborn tests, and why the central paths are shared by almost all life.

**Pictures.** The map of metabolism, with the same colours in each chapter. Strip of ten panels: glycolysis, one carbon colour for each atom. Yeast hexokinase (PDB 1HKG) and chicken citrate synthase, open (5CSC) and closed (5CTS). The carbon atoms of one acetyl group through three turns of the cycle. A mitochondrion with its folds. The respiratory chain and ATP synthase to scale in one membrane. Pig fatty acid synthase (2VZ8), with the path of the growing chain. Nitrogen waste of a fish, a bird and a mammal, with the water that each needs. Fuel use in a long fast, from published values. A newborn heel-prick card.

**Labs.** Home: yeast in a bottle with a balloon, fed with table sugar, glucose, milk sugar or a sweetener; the gas volume shows which sugars it can use (vent the bottle). Home: germinating peas and boiled peas in two vacuum flasks for two days, with thermometers. Home: starch, iodine and your own saliva at three temperatures. Data labs: check that each step balances in Rhea (CC BY 4.0); compare pathways in Reactome (CC0); read BioNumbers entries for ATP use, each with its entry number. Fasting stays a data lab.

**Simulations.** `balance`: the matrix of glycolysis; check: the sum of all steps balances each element and the charge. `carbon`: labelled acetyl groups in the citric acid cycle; check: a label on the carbonyl carbon is lost completely in the second turn, and a label on the methyl carbon stays for two turns and then halves in each turn. `yield`: ATP from proton counts; check: 10 protons for each NADH, 6 for each FADH2 and 4 for each ATP give 2.5 and 1.5 ATP, and 30 or 32 for each glucose. `atpday`: ATP turnover of a person; check: 100 W, 40% efficiency and 50 kJ for each mole give about 69 moles, or 35 kg, in a day. `fatloss`: atoms of a typical fat; check: 10 kg of fat plus 29 kg of oxygen give 28 kg of carbon dioxide and 11 kg of water.

**Sources.** Nelson and Cox, *Lehninger Principles of Biochemistry* (8th edition, 2021); Ahern, Rajagopal and Tan, *Biochemistry Free For All* (open text); Milo and Phillips, *Cell Biology by the Numbers* (2015, free online); Meerman and Brown, "When somebody loses weight, where does the fat go?", BMJ (2014, with a correction).

**Lean.** Each row vector that the stoichiometric matrix sends to zero gives a total that stays constant in time (Th61), and Lean checks the element and charge balance of glycolysis by calculation. The control of metabolism in a body has little support, because it rests on measured values.

**Links.** Uses M1 and the thermodynamics of F2. Opens M5 Enzymology, M8 Bioenergetics, M9 Lipids and Glycans, B3 Microbial Physiology and Genetics, P2 Plant Physiology, A3 Animal Physiology and H5 Nutrition. T6 turns the map into a genome-scale model.

### M3 Structural Biology

```yaml
code: M3
title: Structural Biology
slug: structural-biology
shelf: M
level: undergraduate
year: 4
prereqs: [F8]
math3: []
physics3: []
pages: 420
fields: ["Biochemistry", "Biophysics", "Molecular Biology"]
status: planned
```

**Why read it.** You can open more than 260,000 measured structures of molecules for free, on a telephone. This volume teaches you to read them: what is measured, what is guessed, and what a shape does and does not tell you about a function.

**Milestone.** The reader takes one protein that is new to the reader, finds its measured and its predicted structures, judges the quality of each, and writes a two-page account of how the shape explains the function, with one test that could prove the account wrong.

**Chapters.** 1 Reading a structure: what is in a structure file? Atoms, coordinates, chains and waters, and the ways to draw them. 2 How we see atoms: how can you picture a thing smaller than a wave of light? X-ray crystals, cryo-electron microscopy and NMR in outline; M7 gives the details. 3 The shapes that a chain allows: why are most angles forbidden? Atoms cannot overlap, and the Ramachandran plot shows what is left. 4 Folds: how many shapes do proteins have? Motifs, domains and classes, and why few folds serve many sequences. 5 Is this structure good? What do resolution and R-free tell you? How to look at the map behind the model, and at the parts with no data. 6 Predicted structures: when can you trust a computed model? Confidence colours, the error matrix between domains, and what one model does not show. 7 Proteins that read DNA: how does a protein find its sequence? Shape, water and contacts in the grooves, from repressors to the nucleosome. 8 RNA and the ribosome: how can RNA be a machine? Helices, loops and the ribosome, where RNA joins the amino acids. 9 Proteins in membranes: how does a protein live in oil? Helix bundles and barrels, rhodopsin, a water channel and a potassium channel. 10 Pockets and partners: why does a drug fit one protein and not its cousin? Surface, charge, water and induced fit. 11 Large assemblies: how do few genes build a big shell? Symmetry, icosahedral viruses and rings. 12 Proteins move: what does one still picture hide? Hinges, open and closed states, and allosteric changes. 13 Signals in three dimensions: how does a hormone outside change an enzyme inside? Receptors, kinases and calcium switches. 14 A change of one residue: how does a small change cause disease or resistance? Haemoglobin S, KRAS and medicines. 15 Evolution written in shapes: why do proteins with different sequences look alike? Structure changes more slowly than sequence.

**Pictures.** One protein (hen lysozyme, PDB 1LYZ) as sticks, ribbon, surface and electron density. The same loop with a clear map and with no map. Twelve common folds on one plate. The nucleosome (1KX5). The *Thermus thermophilus* ribosome (4V5D), two subunits in two colours and the tRNA molecules in the three sites. Rhodopsin (1F88), aquaporin-1 (1FQY) and the KcsA potassium channel (1BL8) in one membrane. An icosahedral shell with its axes and its twelve five-fold points. Adenylate kinase open (4AKE) and closed (1AKE). Calmodulin without calcium (1CFD) and with calcium (1CLL). The insulin receptor kinase before (1IRK) and after (1IR3) it gains phosphates. KRAS G12C with sotorasib (6OIM). An AlphaFold model with its confidence colours next to the measured structure. Each caption says if the reader sees a map, a model fitted to a map, or a prediction.

**Labs.** Home: diffraction with a weak laser pointer (class 2, below 1 mW) and a fine cloth, with the thread spacing worked out from the spots (never into eyes or onto a mirror). Home: a paper icosahedron with 20 faces and 12 corners. Home: salt crystals from a kitchen solution. Data labs: Protein Data Bank and Electron Microscopy Data Bank (both CC0) for maps and models; AlphaFold Protein Structure Database (CC BY 4.0) for predictions of the same proteins; InterPro (CC0) for families; ClinVar for variants placed on a structure. The Goodsell images at PDB-101 (CC BY 4.0) are models for drawing. Growth of protein crystals stays in a course laboratory.

**Simulations.** `diffract`: scattering from a set of atoms; check: spots appear where the Bragg condition holds, and opposite spots have equal intensity. `superpose`: best fit of two structures; check: a rotated and shifted copy gives a distance of zero. `rama`: hard atoms on a backbone; check: the map of glycine is symmetric about its centre. `surface`: a water ball rolls on a molecule; check: a single atom of radius r gives the area 4π(r + 1.4)² in square angstroms. `capsid`: shells with number T = h² + hk + k²; check: each has 60T proteins, 12 pentamers and 10(T - 1) hexamers.

**Sources.** Branden and Tooze, *Introduction to Protein Structure* (2nd edition, 1999); Liljas and coauthors, *Textbook of Structural Biology* (2nd edition, 2017); Kuriyan, Konforti and Wemmer, *The Molecules of Life* (2012); PDB-101, the open teaching site of the Protein Data Bank.

**Lean.** The number h² + hk + k² never leaves the remainder 2 after division by 3, so T = 2, 5 and 8 do not exist. A closed shell of pentamers and hexamers with three edges at each corner has exactly 12 pentamers, from the formula of Euler. The root-mean-square distance does not change when both structures turn together. Whether a model is right is a question for the map, and Lean has no part in it.

**Links.** Uses F8, and recalls math3:N8 Fourier Analysis and physics3:E3 Optics in words only. Opens M6 Protein Folding and Dynamics, M7 Methods of Structure Determination and M8 Bioenergetics, and prepares H10 Drug Discovery. G2 and G8 own the work of the ribosome.

### M4 Chemical Biology

```yaml
code: M4
title: Chemical Biology
slug: chemical-biology
shelf: M
level: graduate
prereqs: [F7, F8]
math3: []
physics3: []
pages: 400
fields: ["Biochemistry", "Pharmacology and Toxicology"]
status: planned
state: 2026-12
```

**Why read it.** A gene knockout removes a protein for good. A small molecule can stop it in one minute, in one place, and then be washed away. This volume shows how chemists make such tools, and how to know that a tool hits what its label says.

**Milestone.** The reader plans an experiment with one chemical probe for one human protein: the dose from its affinity in cells, an inactive twin molecule, a second probe with a different structure, and a resistant mutant of the target, and says which result would prove the probe wrong.

**Chapters.** 1 A molecule as a question: what makes a chemical a good probe? Potency, selectivity, action in cells, and controls. 2 Finding a molecule: how do you search a million compounds? Screens, fragments, DNA-tagged libraries, and false hits from molecules that clump or glow. 3 Finding the target: a compound changes a cell, but which protein does it touch? Pull-down, thermal shift and resistance mutants. 4 Chemistry inside a cell: how can one reaction ignore everything else in a cell? Azides, alkynes and tetrazines (Nobel Prize in Chemistry 2022). 5 Labels on demand: how do you colour one protein? Self-labelling tags and dyes. 6 New letters for proteins: can a cell use a twenty-first amino acid? Reassigned codons and engineered enzymes, first in *Escherichia coli* (Wang and coauthors, 2001). 7 Proteins made by chemists: why build a protein without a cell? Joined peptides that carry one exact modification. 8 Seeing active enzymes: how do you find the enzymes that work now? Activity-based probes, first for serine hydrolases (Liu, Patricelli and Cravatt, 1999). 9 Molecules that stay: when is a bond with the target a good idea? Covalent inhibitors, and the pocket of KRAS G12C (Ostrem and coauthors, 2013). 10 Who is near whom: how do you map the neighbours of a protein? Proximity labelling with peroxidases, biotin ligases and light. 11 Glue: can a molecule join two proteins that never met? Rapamycin, thalidomide with cereblon, and molecular glues found by chance and then on purpose. 12 Remove, do not block: what can a degrader do that an inhibitor cannot? PROTAC molecules, their ternary complex and the fall in effect at a high dose.

**Pictures.** Strip of five panels: azide and alkyne meet on a cell surface and one colour appears. BTK with ibrutinib and the covalent bond (PDB 5P9J). KRAS G12C with sotorasib (6OIM). The ternary complex of the PROTAC MZ1 with BRD4 and VHL (5T35), three molecules in three colours. A decision tree for a probe experiment. Sugars on a zebrafish embryo, labelled by copper-free click chemistry (Baskin and coauthors, 2007).

**Labs.** Data labs: compare affinity data for probes of one kinase in ChEMBL and BindingDB, after their terms are read; measure the buried surface of 5T35 (Protein Data Bank, CC0); read three papers that use one probe and mark which controls are missing. Bench work with azides, reactive probes and cell lines stays in a supervised laboratory, and no recipe for a toxic compound appears.

**Simulations.** `click`: second-order labelling in time; check: with equal starting concentrations, 1 divided by the concentration rises as a straight line with slope k. `covalent`: binding, then a bond; check: the observed rate is kinact × [I]/(KI + [I]) and reaches half its maximum at KI. `ternary`: a degrader that binds two proteins; check: with no cooperativity and little protein, the ternary complex peaks where the dose equals the square root of the product of the two dissociation constants.

**Recent research.** Proximity labelling reached minutes in living cells with TurboID (Branon and coauthors, 2018) and a few nanometres with light-driven catalysts (Geri and coauthors, 2020). Słabicki and coauthors (2020) showed that a kinase inhibitor, CR8, acts as a glue that removes cyclin K. In May 2026 the United States approved vepdegestrant, the first PROTAC medicine, for a defined group of people with advanced breast cancer; H20 judges the clinical evidence. Open: how to predict a glue from structure, how to reach the many proteins with no known ligand, and how to use more of the human ubiquitin ligases.

**Sources.** Arrowsmith and coauthors, "The promise and peril of chemical probes", Nature Chemical Biology (2015); Van Vranken and Weiss, *Introduction to Bioorganic Chemistry and Chemical Biology* (2013).

**Lean.** The peak of the ternary complex, and its symmetry in the logarithm of the dose, follow in the dilute model. Selectivity in a cell has little support, because it is a question for experiments.

**Links.** Uses F7 and F8. Opens M15 Natural Products and Biosynthesis and H10 Drug Discovery. H2 Pharmacology owns doses in a body, C7 owns ubiquitin and the proteasome, and G20 owns mass spectrometry of proteomes.

### M5 Enzymology

```yaml
code: M5
title: Enzymology
slug: enzymology
shelf: M
level: graduate
prereqs: [M2, F8]
math3: []
physics3: []
pages: 400
fields: ["Biochemistry", "Biophysics"]
status: planned
state: 2026-12
```

**Why read it.** One decarboxylase does in a fraction of a second what water alone does with a half-time of about 78 million years. This volume shows how to find out what an enzyme does in that time, step by step, from numbers that you can measure.

**Milestone.** The reader receives progress curves, inhibition data and isotope effects for one unknown two-substrate enzyme, rules out all but one or two mechanisms, reports constants with errors by the STRENDA rules, and names the experiment that would decide between the rest.

**Chapters.** 1 Honest rates: what does a rate need so that others can use it? Pure enzyme, linear range, temperature, pH and full reports. 2 From scheme to equation: how do you get a rate law from any scheme? The method of King and Altman, net rates, and when the steady state holds. 3 Two substrates: who enters first? Ordered, random and ping-pong mechanisms and their patterns. 4 Inhibitors that tell a story: what does a blocked enzyme reveal? Competitive, mixed, tight and slow inhibitors. 5 The first milliseconds: what happens before the steady state? Bursts, stopped flow and rapid quench. 6 Acid and base: which group gives the proton? pH profiles and the traps in reading them. 7 Heavy atoms: how can a neutron show the slow step? Kinetic isotope effects and commitment. 8 Where the speed comes from: is there one secret? Binding of the transition state, positioning, electric fields and barrier crossing by tunnelling, with the disputes named. 9 Cofactor chemistry: what do flavin, pyridoxal phosphate, thiamine and radical SAM enzymes add? One mechanism strip for each. 10 Cooperative enzymes: how does one site feel another? Concerted and sequential models, tested on phosphofructokinase. 11 One enzyme at a time: do all copies work alike? Waiting times and enzymes that change speed. 12 Teams of enzymes: does a product pass from hand to hand? Tunnels, tethers, and how to test channelling. 13 How enzymes evolve: where does a new activity start? Weak side activities, directed evolution (Nobel Prize 2018), and why most enzymes are not at the speed limit.

**Pictures.** A bar chart of half-times with and without enzyme, from seconds to millions of years, with the reaction and the conditions of each. Lysozyme with its covalent intermediate (PDB 1H6M). Triose phosphate isomerase with its lid (7TIM). Strip of six panels: pyridoxal phosphate moves an amino group. A microfluidic plate that holds more than 1,000 variants of one enzyme. The spread of kcat and kcat/KM for thousands of enzymes.

**Labs.** Data labs: rebuild the distribution of kcat from BRENDA (CC BY 4.0) and test if the values from one enzyme agree between papers; join Rhea reactions (CC BY 4.0) with structures in the Protein Data Bank (CC0). Bench: lactase with a coloured substrate, in a course laboratory.

**Simulations.** `progress`: a full time course; check: the numerical curve equals S = KM W[(S0/KM) exp((S0 - Vmax t)/KM)], where W is the Lambert function. `kingaltman`: rate laws from the spanning trees of a scheme; check: they equal the long-time solution of the differential equations. `haldane`: a reversible enzyme; check: the equilibrium constant equals Vf × KP/(Vr × KS). `kie`: isotope effects; check: with no tunnelling, kH/kT = (kH/kD)^1.44. `single`: one enzyme molecule; check: the mean waiting time gives the Michaelis-Menten rate, and the randomness is at least 1/2 for two steps.

**Recent research.** Bar-Even and coauthors (2011) found that a typical enzyme turns over about 10 times each second, far from the limit of diffusion. Markin and coauthors (2021) measured more than 1,000 variants of one phosphatase at once, and showed effects of residues far from the active site. Fried, Bagchi and Boxer (2014) reported very large electric fields in ketosteroid isomerase; how much of the speed they explain is still disputed. Listov and coauthors (2025) designed enzymes for the Kemp elimination, a simple one-step test reaction, with more than 10⁵ per molar per second. Open: the prediction of kcat from sequence, and the role of motions.

**Sources.** Fersht, *Structure and Mechanism in Protein Science* (1999); Cornish-Bowden, *Fundamentals of Enzyme Kinetics* (4th edition, 2012); Cook and Cleland, *Enzyme Kinetics and Mechanism* (2007); Radzicka and Wolfenden, "A proficient enzyme", Science (1995).

**Lean.** The bounded error of the quasi steady state (Th56) is hard, and the volume cites the FormalChem project. Concentrations under mass action stay at zero or above (Th60). The relation of Haldane is a short proof. A mechanism is never proved by a fit, and Lean does not change that.

**Links.** Uses M2 and F8, and math3:N4 Ordinary Differential Equations. Opens M14, M15 and T6 Metabolic Modelling. G8 owns enzymes made of RNA, and H2 owns the use of inhibitors as medicines.

### M6 Protein Folding and Dynamics

```yaml
code: M6
title: Protein Folding and Dynamics
slug: protein-folding-and-dynamics
shelf: M
level: graduate
prereqs: [M3]
math3: []
physics3: [physics3:T2]
pages: 430
fields: ["Biophysics", "Biochemistry"]
status: planned
state: 2026-12
```

**Why read it.** A chain of 100 amino acids finds its shape in less than a second, although it could never try all its shapes in the age of the universe. This volume explains how it finds the shape, how firmly the shape holds, and how the protein moves while it works.

**Milestone.** The reader takes published stability data for all single changes of one small domain, separates the residues that hold the fold from those that do the work and fits a chevron plot.

**Chapters.** 1 How stable is a protein? The folded state wins by the energy of only a few hydrogen bonds; heat, cold, urea and pressure. 2 What holds the fold: is it oil and water or hydrogen bonds? The hydrophobic effect, packing, charge, and the entropy that the chain loses. 3 The search problem: how can folding be fast? The paradox of Levinthal and the folding funnel. 4 Two states: why do small proteins fold in one step? Chevron plots, rates and barriers. 5 The halfway point: what does the barrier look like? Phi values, contact order and the limits of both. 6 Large proteins: when do parts fold first? Intermediates, domains, and folding on the ribosome. 7 Folding in a membrane: how does a chain fold in oil? Insertion, helix pairing and barrels. 8 Proteins breathe: how do you measure a brief opening? Hydrogen exchange. 9 The clock of motions: what moves in nanoseconds and what in milliseconds? NMR relaxation and exchange with rare states. 10 Many shapes, one protein: is one structure enough? Ensembles, allostery without a shape change, and proteins that switch folds. 11 Helpers: what does a chaperone change? GroEL and Hsp70 in the test tube; C7 has the cell. 12 The wrong stable shape: how does a fibre grow? Amyloid, nucleation and seeds; N14 has the diseases. 13 Stability and evolution: why are proteins only just stable? Most changes cost a little stability, and that limits which changes a protein can bear.

**Pictures.** Barnase (PDB 1A2P), villin (1YRF) and Trp-cage (1L2Y) at one scale, with their folding times and conditions. A folding funnel drawn as a map with several paths and not as a smooth cone. A chevron plot with its two arms. A heat map of stability for each change in one domain. GroEL and GroES with their cage (1AON). Fibrils of alpha-synuclein (2N0A) and tau (5O3L), cut across. Strip of four panels: hydrogen exchange at one residue.

**Labs.** Data labs: the deposited stability data of Tsuboyama and coauthors (2023); relaxation data from the Biological Magnetic Resonance Data Bank, after its terms are read; B factors against crystal contacts in the Protein Data Bank (CC0). Work with amyloid seeds stays a data lab.

**Simulations.** `chevron`: two-state folding against denaturant; check: the observed rate is the sum of both rates, and its two limbs give the same stability as the equilibrium curve. `zimmbragg`: helix and coil; check: the transfer matrix gives the same sum as a list of all states for chains up to 16 residues. `cpmg`: exchange between two states; check: fast pulses give back the relaxation rate without exchange. `hdx`: hydrogen exchange; check: with fast closing, the rate is the opening constant times the free rate. `fibril`: nucleation and growth; check: early growth of fibril mass rises with the square of time.

**Recent research.** Tsuboyama and coauthors (2023) measured folding stability for up to 900,000 sequences in one experiment and published about 776,000 values. Dishman and coauthors (2021) followed the evolution of a protein that switches between two folds. Shi and coauthors (2021) sorted tau diseases by the fold of the fibrils in the brain. BioEmu (Lewis and coauthors, 2025) predicts ensembles by machine learning. Open: which computed ensembles are right, how folding on the ribosome differs from folding in a tube, and how a fibre structure relates to harm.

**Sources.** Fersht, *Structure and Mechanism in Protein Science* (1999); Finkelstein and Ptitsyn, *Protein Physics* (2nd edition, 2016); Dill and Bromberg, *Molecular Driving Forces* (2nd edition, 2010).

**Lean.** The two-state relaxation rate is the sum of the forward and backward rates. The transfer matrix of the helix-coil model equals the sum over all states for each length. Measured stabilities and force fields have little support.

**Links.** Uses M3 and physics3:T2 Statistical Mechanics. physics3:B8 has the single-molecule physics. Opens M10, M12 and M13, and gives C7 and N14 their background.

### M7 Methods of Structure Determination

```yaml
code: M7
title: Methods of Structure Determination
slug: methods-of-structure-determination
shelf: M
level: graduate
prereqs: [M3]
math3: [math3:N8]
physics3: []
pages: 440
fields: ["Biophysics", "Biochemistry", "Bioinformatics"]
status: planned
state: 2026-12
```

**Why read it.** A structure in a paper looks like a photograph, but it is a model that somebody fitted to blurred data. This volume shows the way from the raw data to that model, so you can do it, and so you can doubt it.

**Milestone.** From open raw data, the reader makes a small cryo-electron map and refines a small crystal structure, reports the resolution with its test, lists each region where the model has no support, and shows that pure noise does not pass the same test.

**Chapters.** 1 Which method: what can each method see? Size, order, motion and amount of sample decide. 2 Waves make pictures: how do waves carry a shape? The Fourier transform, amplitude, phase and the slice theorem. 3 Growing order: why does a protein form a crystal? Crystals, lattices and the 65 space groups that proteins can use. 4 Spots to numbers: what does the detector record? Data collection, radiation damage, twinning and the statistics of intensities. 5 The lost phases: how do you get back what the detector cannot see? Heavy atoms, anomalous signals, and a known or predicted model as the start. 6 Building and refining: when does a fit become a lie? Restraints, the free R value and the bias of the starting model. 7 Short flashes and small crystals: can you film a protein? Free-electron lasers, time-resolved work, electron diffraction and neutrons. 8 Frozen in thin ice: how do you photograph one molecule? Vitrified water, few electrons and the contrast transfer function. 9 From noise to a map: how do 100,000 bad pictures make one good map? Alignment, classes, the Fourier shell correlation and the danger of a reference. 10 Many states in one tube: what if the molecules differ? Classification and continuous motion. 11 Inside the cell: how do you see machines in place? Tomography, thinned cells and averages of small volumes. 12 Magnets: how do atoms report their neighbours? NMR in liquids and solids, and spin labels. 13 Joining weak evidence: what do scattering, cross-links and mass spectra add? Integrative models with honest errors. 14 Trust: how do errors get caught? Validation reports, raw data in archives, and the withdrawal in 2006 of three papers on transporter structures after an error in a home-made program.

**Pictures.** One protein by three methods: a density map, a ribbon and a bundle of NMR models. Strip of eight panels: from micrograph to classes to map. Apoferritin at 1.22 Å (PDB 7A4M), with single atoms in the map. The "face from noise", made by the program below. Fourier shell correlation curves, one honest and one with a mask that is too tight. A slice of a cell from the CryoET Data Portal, with ribosomes marked. Each caption separates data, map and model.

**Labs.** Data labs: raw micrographs from EMPIAR (CC0, cropped first), maps from the Electron Microscopy Data Bank (CC0), diffraction data and validation reports from the Protein Data Bank (CC0). Liquid ethane, X-rays and strong magnets stay in facilities with trained staff.

**Simulations.** `slice`: projections of a three-dimensional shape; check: the Fourier transform of a projection equals the central slice. `phase`: two pictures exchange phases; check: total intensity stays the same (Parseval). `ctf`: a microscope with defocus; check: the zeros lie where the formula puts them. `einstein`: noise aligned to a reference; check: the average resembles the reference, and with random alignment it falls to zero as 1/√N. `fsc`: two half maps; check: the correlation is close to SNR/(1 + SNR), and close to 0 for noise. `wilson`: intensities of random atoms; check: ⟨I²⟩/⟨I⟩² is 2 without a centre of symmetry, 3 with one, and 1.5 for a perfect twin.

**Recent research.** Yip and coauthors and Nakane and coauthors (2020) reached true atomic resolution with cryo-electron microscopy on apoferritin. Zhong and coauthors (2021) recovered continuous motion from single particles with cryoDRGN. Xue and coauthors (2022) saw states of translation inside a bacterial cell. ModelAngelo (Jamali and coauthors, 2024) builds chains into maps without a known sequence. Open: to name most proteins in an intact cell, and to agree on one test for maps of moving molecules.

**Sources.** Rupp, *Biomolecular Crystallography* (2009); Cavanagh and coauthors, *Protein NMR Spectroscopy* (2nd edition, 2007); Frank, *Three-Dimensional Electron Microscopy of Macromolecular Assemblies* (2nd edition, 2006); Henderson, "Avoiding the pitfalls of single particle cryo-electron microscopy: Einstein from noise", PNAS (2013).

**Lean.** Lean can check the slice theorem and the identity of Parseval for finite transforms, the fact that a crystal lattice allows only rotations of order 1, 2, 3, 4 and 6, and the moments of the exponential distribution behind the value 2 in `wilson`. The quality of a map has little support, because it depends on data.

**Links.** Uses M3 and math3:N8 Fourier Analysis. Uses ideas of physics3:E3 Optics. Opens M12 Molecular Machines and G20 Translation and Proteomics. F13 and F19 own light microscopy.

### M8 Bioenergetics

```yaml
code: M8
title: Bioenergetics
slug: bioenergetics
shelf: M
level: graduate
prereqs: [M2, M3]
math3: []
physics3: []
pages: 400
fields: ["Biochemistry", "Biophysics", "Physiology"]
status: planned
state: 2026-12
```

**Why read it.** At rest you use about 100 watts, and most of it passes through membranes a few nanometres thick as a flow of electrons and protons. This volume follows that flow through each machine and shows how the idea of Mitchell (1961), at first believed by few, became the core of the subject.

**Milestone.** The reader builds the energy account of one respiring mitochondrion and one bacterium from redox potentials, membrane voltage and proton counts, predicts the ATP yield, and finds the blocked step from oxygen traces with inhibitors.

**Chapters.** 1 Counting energy in a cell: how far is ATP from equilibrium? Free energy at real concentrations, and what an "energy-rich bond" does not mean. 2 The idea of Mitchell: how can a gradient store energy? The proton motive force, and the test with bacteriorhodopsin and ATP synthase in one vesicle. 3 Electrons that hop: how far can an electron jump? Hemes, iron-sulfur clusters, quinones and the theory of Marcus. 4 Complex I: how does an electron push a proton many nanometres away? What the structures show and what is still disputed. 5 The Q cycle: how does one quinone move extra protons? Complex III. 6 Burning oxygen safely: how does complex IV make water and not harmful oxygen forms? 7 The turbine: how does a flow turn a shaft and make ATP? The ring, the shaft and three sites; the ring size sets the proton cost. 8 Gates in the inner membrane: how do ADP, phosphate and fuel get in? Carriers, and the heat of brown fat through UCP1. 9 Light: how does the same plan work with light? Photosystem II, cytochrome b6f and photosystem I in outline; P8 has the research. 10 Life without oxygen: what else can take electrons? Nitrate, sulfate, carbon dioxide, hydrogenases and electron bifurcation. 11 Bacteria and medicines: why is ATP synthase a target against tuberculosis? 12 Leaks and disease: what if the chain is weak or loose? Reactive oxygen, disease of the respiratory chain, and the woman described by Luft in 1962. 13 What life costs: where does the energy go? Budgets of a cell, sodium in place of protons, and hints about the first cells (E10).

**Pictures.** The whole chain to scale in one membrane: human complex I (PDB 5XTD), bovine complex III (1BGY), bovine complex IV (1OCC) and ATP synthase. The human supercomplex (5XTH). Strip of six panels: the Q cycle, one electron at a time. F1 from above with its three sites (1BMF). Rings with 8 and with 14 subunits side by side. Photosystem II (3WU2) with its manganese cluster. Cable bacteria in mud, with the current path.

**Labs.** Home: bubbles from pondweed under a lamp at three distances. Data labs: compute the driving force of each step from published concentrations in *Escherichia coli* (Bennett and coauthors, 2009); compare ring sizes across species in the Protein Data Bank (CC0). Cyanide, azide and other inhibitors of respiration are never used: these experiments are data labs.

**Simulations.** `pmf`: voltage and pH added; check: 150 mV and 0.5 pH units at 37 °C give 181 mV. `redox`: NADH to oxygen; check: a gap of 1.14 V and two electrons give about 219 to 220 kJ for each mole. `qcycle`: complex III; check: two electrons take 2 protons from inside and release 4 outside. `rotary`: ring and shaft; check: a ring of c subunits costs c/3 protons for each ATP, so 2.67 for 8 and 4.67 for 14. `marcus`: electron transfer; check: the rate is highest when the driving force equals the reorganisation energy.

**Recent research.** Murphy and coauthors (2019) separated 13 rotary states of the ATP synthase of the alga *Polytomella*, and Lai and coauthors (2023) solved the human enzyme. Zheng and coauthors (2024) saw respiratory supercomplexes inside pig mitochondria; what these groups are for is an open question. Kampjut and Sazanov (2020) proposed a coupling mechanism for complex I, and other groups propose different ones. Chrétien and coauthors (2018) reported mitochondria near 50 °C, a claim that is disputed on physical grounds. Pfeffer and coauthors (2012) described bacteria that carry electrons over centimetres.

**Sources.** Nicholls and Ferguson, *Bioenergetics* (4th edition, 2013); Lane, *The Vital Question* (2015); Watt and coauthors, "Bioenergetic cost of making an adenosine triphosphate molecule in animal mitochondria", PNAS (2010).

**Lean.** The equilibrium potential of Nernst (Th85) and the value c/3 for a ring that makes three ATP in each turn. The Q cycle as a balance of integers. The Marcus rate has its maximum where the driving force equals the reorganisation energy. The mechanism of coupling has little support.

**Links.** Uses M2 and M3. Opens M16, C8 Mitochondria and Organelle Contacts, P8 Photosynthesis and E10 The Origin of Life. C2 owns the ion pumps of the cell surface, and N4 owns the voltage of neurons.

### M9 Lipids and Glycans

```yaml
code: M9
title: Lipids and Glycans
slug: lipids-and-glycans
shelf: M
level: graduate
prereqs: [M2, C2]
math3: []
physics3: []
pages: 400
fields: ["Biochemistry", "Cell Biology"]
status: planned
state: 2026-12
```

**Why read it.** Genes spell out proteins, but no gene spells out a fat or a sugar chain. Yet lipids wall off every cell, and sugars cover it and set your blood group. This volume teaches the two families that most courses leave out.

**Milestone.** From a mass spectrum with standards, the reader names a lipid or an N-glycan as far as the data allow, writes down what the data cannot tell (double bonds, linkages, branches), draws the molecule in standard symbols, and explains which enzymes made it.

**Chapters.** 1 The molecules that genes do not spell out: how does a cell make a chain without a template? Order comes from the enzymes and their places. 2 The families of lipids: what counts as a lipid? Fatty acids, glycerolipids, sphingolipids, sterols and isoprenoids. 3 Lipids that build themselves: why does soap make balls and lecithin make sheets? Shape, water and curvature. 4 A membrane is a mixture: why does a cell need hundreds of lipids? Fluidity, cholesterol, two unlike leaflets, and the long dispute on rafts. 5 Making and moving lipids: how does a lipid reach the right place? Synthesis, flippases, scramblases and carrier proteins; C6 and C8 own the contacts. 6 Fat in the blood: how does oil travel in water? Lipoproteins, their receptor and apolipoprotein B100. 7 Lipids that speak: how can a fat be a signal? Prostaglandins, sphingosine phosphate, phosphoinositides and steroid parents. 8 Sugar letters: why can three sugars join in so many ways? Linkage, branches and the symbol system. 9 N-glycans: how does a protein get its tree? Transfer in the endoplasmic reticulum, trimming and folding control, then the Golgi. 10 O-glycans and mucus: what makes slime slippery? Mucins, blood groups and O-GlcNAc. 11 Long sugars: what fills the space between cells? Hyaluronan, heparan sulfate, chitin and cellulose. 12 Reading sugars: who binds them? Lectins, the entry of influenza viruses at sialic acid, and immunity. 13 When the sugar is wrong: what happens to people with a fault in one step? Congenital disorders of glycosylation, and lipid storage diseases.

**Pictures.** A plate of lipids at one scale, from cholesterol to cardiolipin. Strip of four shapes: cone, cylinder and what each builds in water. A low-density lipoprotein particle with its one long protein. Strip of seven panels: one N-glycan from the first transfer to the cell surface, in standard glycan symbols. Human oligosaccharyltransferase (PDB 6S7O). Influenza haemagglutinin with a sialic acid analogue (1HGG). The SARS-CoV-2 spike (6VXX) with modelled glycans over the protein. The ABO sugars.

**Labs.** Home: soap films, oil drops and lecithin from the kitchen, and the area that one small drop of oil covers on water. Data labs: assign peaks in open lipid and glycan spectra, from MetaboLights and GlyTouCan after their terms are read; count sequences that carry the N-glycan signal in UniProt (CC BY 4.0) and compare them with sites that were measured. Blood typing stays out: the volume uses photographs of cards.

**Simulations.** `packing`: tail volume, head area and length; check: a ratio below 1/3 gives spheres, 1/3 to 1/2 cylinders, 1/2 to 1 sheets. `glycanmass`: masses of sugar chains; check: Hex5HexNAc4NeuAc2 has the monoisotopic mass 2222.783. `multivalent`: many weak contacts; check: with one site the curve is the simple binding curve. `golgi`: enzymes in a row; check: with all enzymes complete, only one product is left.

**Recent research.** Two groups (Reimund and coauthors, and Berndsen and Cassidy, 2025) showed apolipoprotein B100 around the particle of low-density lipoprotein. Rahfeld and coauthors (2019) found gut bacterial enzymes that remove the A sugar from red cells. Kanagawa and coauthors (2016) found ribitol phosphate in human glycans, linked to forms of muscular dystrophy. Flynn and coauthors (2021, with a correction in 2025) reported RNA that carries sugars; the bond and the amount are under debate. Open: the lipid mixture of each organelle leaflet in a living cell, and a complete method to read glycan structure.

**Sources.** Varki and coauthors, *Essentials of Glycobiology* (4th edition, 2022, open on NCBI Bookshelf); Ridgway and McLeod (editors), *Biochemistry of Lipids, Lipoproteins and Membranes* (6th edition, 2016); Sezgin and coauthors, "The mystery of membrane organization", Nature Reviews Molecular Cell Biology (2017).

**Lean.** The shape limits 1/3, 1/2 and 1 follow from the volume and area of a sphere, a cylinder and a sheet. The balance of Donnan has exactly one positive solution (Th87). The function of a glycan has little support.

**Links.** Uses M2 and C2. C2 owns the bilayer and transport, C6 the Golgi, B2 and H1 the recognition of viruses and of blood groups, and A17 heart disease. Gives background to M13 and H16 Vaccines.

### M12 Molecular Machines

```yaml
code: M12
title: Molecular Machines
slug: molecular-machines
shelf: M
level: research
prereqs: [M6, M7]
math3: []
physics3: []
pages: 380
fields: ["Biophysics", "Biochemistry", "Cell Biology"]
status: planned
state: 2026-12
```

**Why read it.** A kinesin takes about 100 steps of 8 nm each second, in water where every molecule around it is hitting it at random. This volume shows how proteins turn chemical energy into steps, turns and pulls, and how structures, single-molecule traces and forces fit together into one account of a machine.

**Milestone.** For one machine of the reader's choice, the reader joins its structures in different states, its step size and dwell times from single-molecule data, and its stall force into one cycle, and states which link in the cycle the data do not yet fix.

**Chapters.** 1 What makes a machine: when is a protein a machine and not only an enzyme? A chemical cycle coupled to motion, paid for step by step in free energy. 2 Ratchets and power strokes: how can random motion give work in one direction? Both pictures are partly right. 3 Watching one molecule: how do we see a step of 8 nm? Optical traps, magnetic tweezers, single-molecule fluorescence and MINFLUX. 4 Kinesin: how does a walker with two feet stay on its track? Hand over hand, one ATP for each step, with a stall force near 6 pN. 5 Myosins: how does one family serve muscle, cargo and the ear? Lever arms and the duty ratio; A14 has muscle. 6 Dynein: how does a ring of AAA+ domains walk to the minus end? The linker, dynactin and adaptors, and the beat of cilia. 7 Rotors: how does a protein turn a shaft? F1 seen through an attached actin filament (Noji and coauthors, 1997) and the flagellar motor; M8 has the proton cost. 8 Motors on DNA and RNA: how do helicases and the motor that packs a phage head move along a strand? G9 has replication. 9 Unfoldases and gates: how does a ring pull a protein through a pore, and how does the nuclear pore sort traffic? C7 has quality control. 10 Force sensors: how does Piezo1 feel tension in the membrane? N4 has channels in general. 11 Machines in place: what does tomography of whole cells add? Machines counted and classified where they work. 12 Teams of motors: what happens when opposite motors share one cargo? Tug of war, an open problem. 13 Efficiency: how much of one ATP becomes work? The laws of heat for small systems, and artificial molecular machines (Nobel Prize in Chemistry 2016) as a contrast.

**Pictures.** Strip of four panels: kinesin steps hand over hand, with the ATP state of each head. A trace from an optical trap with steps of 8 nm and the fitted staircase. F1 seen from above with an actin filament on its shaft. Dynein with dynactin and an adaptor on a microtubule, to scale. The bacterial flagellar motor in a section from tomography. Piezo1 with three blades that bend the membrane. A plot of force against speed for kinesin, with the stall force marked.

**Labs.** Data labs: compare maps of one rotary machine in several states from the Electron Microscopy Data Bank (CC0) and measure the angle between states; fit a step-finding method first to simulated traces and then to a published single-molecule trace whose data and licence are open; count machines in a public tomogram from EMPIAR (CC0). Home: a toy ratchet made of a gear and a pawl, shaken by hand, to show that a ratchet without an energy source does no work.

**Simulations.** `ratchet`: a flashing ratchet; check: when the potential is always on or always off, the mean drift is zero. `stall`: work against a load; check: 6 pN over 8 nm is 48 pN nm, about 11.7 kT at 298 K. `stepper`: n sequential steps with equal rates; check: the randomness parameter is 1 for one step and 1/n for n steps. `bell`: unbinding under force, k = k0 exp(F x / kT); check: a force of kT/x raises the rate by a factor of e.

**Recent research.** Lai and coauthors (2023) solved human ATP synthase in three rotational states. Chaaban and Carter (2022) showed how dynactin and adaptors switch dynein on. Wirth and coauthors (2024) followed kinesin with MINFLUX at high resolution in space and time. Mosalaganti and coauthors (2022) built a model of the nuclear pore scaffold from AI models and cryo-electron tomography. Saotome and coauthors (2018) and Zhao and coauthors (2018) solved Piezo1. Zheng and coauthors (2024) saw respiratory supercomplexes in mitochondria, and Kelley and coauthors (2026) classified machines in 1,829 tomograms of *Chlamydomonas*. Baumeister received the Kavli Prize in 2026 for cryo-electron tomography. Open: how motors share a cargo, and what supercomplexes are for.

**Sources.** Howard, *Mechanics of Motor Proteins and the Cytoskeleton* (2001); Phillips, Kondev, Theriot and Garcia, *Physical Biology of the Cell* (2nd edition, 2012); Vale and Milligan, "The way things move: looking under the hood of molecular motor proteins", Science (2000).

**Lean.** For n sequential steps with equal exponential waits, the variance of the total wait over the square of its mean is 1/n. The Bell rate grows strictly with force when x is positive. Mass action keeps concentrations nonnegative (Th60). How chemistry is coupled to motion in a real machine has little support.

**Links.** Uses M6 and M7. Recalls M8 for ATP synthase. C3 owns motors in the cell, A14 muscle, N4 ion channels, G9 the replication machines, C7 the unfoldases in quality control, and physics3:B8 the physics of motors.

### M13 Disordered Proteins and Condensates

```yaml
code: M13
title: Disordered Proteins and Condensates
slug: disordered-proteins-and-condensates
shelf: M
level: research
prereqs: [M6, C2]
math3: []
physics3: []
pages: 360
fields: ["Biophysics", "Cell Biology", "Biochemistry"]
status: planned
state: 2026-12
```

**Why read it.** Many proteins have long regions with no fixed shape, and some of them gather into droplets without a membrane. Since 2009 this idea has spread into almost every field of cell biology, and claims have spread faster than tests. This volume teaches the physics, the biology and a strict way to judge a claim.

**Milestone.** For one published condensate, the reader lists the evidence that it forms by phase separation and the evidence that this matters for a function, scores each test against the criteria of the field, and decides what the data show and what they do not.

**Chapters.** 1 Proteins without a fixed shape: how do we know that a region is disordered? Predictors, NMR and low confidence in predicted models. 2 Chains as polymers: what sets the size of a disordered chain? Scaling exponents and the pattern of charges. 3 Binding without folding: how does a disordered region bind? Folding on binding, fuzzy complexes and short linear motifs. 4 Phases: what is phase separation? Flory-Huggins theory, the coexistence curve, the critical point and the lever rule. 5 Stickers and spacers: which residues drive a protein into droplets? Aromatic and charged residues and their valence. 6 Bodies in cells: which bodies behave as liquids? P granules, the nucleolus, stress granules and HP1 on chromatin. 7 Genes and droplets: do condensates control transcription? The claims and the arguments against them; G6 has gene control. 8 Testing a claim: what shows that a body forms by phase separation, and that this matters? Fusion, recovery after bleaching, thresholds, the side effects of 1,6-hexanediol, and mutants that change only the physics. 9 Ageing droplets: why do liquids turn into gels and solids? M6 has amyloid growth. 10 Disease: what happens when condensates go wrong? FUS and TDP-43 as cases, with N14 for the diseases. 11 Chemistry in droplets: can a condensate speed a reaction or damp noise? The evidence so far is thin. 12 Prediction: can we predict condensation from sequence? Coarse-grained models and their tests. 13 Open problems: is a condensate a cause, a by-product, or both?

**Pictures.** A disordered chain as 20 overlapping snapshots. A phase diagram with the coexistence curve, a tie line and the critical point. P granules in a *Caenorhabditis elegans* embryo. Strip of four frames: two droplets fuse and round up. Stickers and spacers marked on one real sequence. A curve of recovery after bleaching, with the half time. The nucleolus with its three layers. A table of tests for one claim, with ticks and gaps.

**Labs.** Home: shake oil and vinegar and time how fast the droplets merge; make droplets from gelatin and gum arabic in vinegar and watch them under a magnifier. Data labs: compare regions of low confidence in the AlphaFold Protein Structure Database (CC BY 4.0) with disorder notes in UniProt (CC BY 4.0) for 100 proteins; score the amino acid content of proteins in a condensate list from a public database after its terms are read.

**Simulations.** `floryhuggins`: free energy of mixing for chains of length N; check: for N = 1 the critical point is χ = 2 at volume fraction 0.5, and for long chains it approaches χ = 1/2. `coil`: an ideal random chain; check: the mean squared end-to-end distance of N bonds of length b is N b². `frap`: recovery after bleaching; check: for one exponential with rate k, half recovery is at ln 2 / k. `lever`: two coexisting phases; check: the two volume fractions from the lever rule add up to 1.

**Recent research.** Brangwynne and coauthors (2009) showed that P granules behave as liquid droplets. Larson and coauthors and Strom and coauthors (2017) showed droplets of HP1, and Sabari and coauthors (2018) proposed condensates of coactivators at genes. McSwiggen and coauthors (2019) and Alberti, Gladfelter and Mittag (2019) set out how such claims can mislead. Görlich and McKnight received the Lasker Basic Award in 2025 for work on low-complexity domains. The Aβ*56 paper of Lesné and coauthors (2006) was retracted on 24 June 2024; this does not remove the wider evidence on amyloid. Weakened claim: "it is a condensate, so phase separation is its function." Open: function in living cells, and drugs that act on condensates.

**Sources.** Rubinstein and Colby, *Polymer Physics* (2003); Banani, Lee, Hyman and Rosen, "Biomolecular condensates: organizers of cellular biochemistry", Nature Reviews Molecular Cell Biology (2017); Wright and Dyson, "Intrinsically disordered proteins in cellular signalling and regulation", Nature Reviews Molecular Cell Biology (2015); Alberti, Gladfelter and Mittag, "Considerations and challenges in studying liquid-liquid phase separation and biomolecular condensates", Cell (2019).

**Lean.** The critical point of Flory-Huggins theory, χc = (1 + 1/√N)² / 2 at φc = 1/(1 + √N). The mean squared end-to-end distance of an ideal random chain is N b². The lever rule gives fractions that add up to 1. Whether a condensate has a function has little support: that is a question for experiment.

**Links.** Uses M6 and C2. Recalls M9. M6 owns amyloid growth, G6 transcription, C7 the removal of stress granules, N14 neurodegeneration, T5 noise in cells, and physics3:C4 polymers and gels.

### M14 Metabolic Regulation and Metabolomics

```yaml
code: M14
title: Metabolic Regulation and Metabolomics
slug: metabolic-regulation-and-metabolomics
shelf: M
level: research
prereqs: [M5, C4]
math3: []
physics3: []
pages: 380
fields: ["Biochemistry", "Systems Biology", "Physiology"]
status: planned
state: 2026-12
```

**Why read it.** Textbooks name one "rate-limiting step" for each pathway, but measurements usually show that control is shared among many steps and changes with conditions. This volume teaches how cells control the flow through their pathways, and how labelled atoms and mass spectrometry let us measure that flow.

**Milestone.** From a published kinetic model and a tracer data set, the reader computes the flux control coefficients of one pathway, finds the steps that carry most of the control, and says whether the labelling data agree.

**Chapters.** 1 Flux and control: what does it mean to control a pathway? The old idea of one slow step, and why it often fails. 2 Metabolic control analysis: how is control shared among steps? Control coefficients, elasticities and the theorems of Kacser and Burns (1973) and of Heinrich and Rapoport (1974). 3 Feedback: how does an end product slow its own pathway? Allosteric enzymes such as phosphofructokinase. 4 Switches made by kinases: how does a phosphate change an enzyme? Glycogen phosphorylase, AMPK and the energy charge. 5 Sensing food and oxygen: how does a cell know that it is fed, or that oxygen is low? mTORC1 as seen from metabolism (C4 has the signalling), and HIF with VHL. 6 Measuring metabolites: how do we measure hundreds of small molecules at once? Mass spectrometry and NMR; naming a peak is the hard part. 7 Seconds matter: why can a measurement be wrong if the sample waits? Fast turnover, quenching and compartments. 8 Labelled atoms: how does a heavy carbon show which route a molecule took? Mass isotopomers and their correction. 9 Flux analysis: how do labels and mass balances give fluxes? 13C flux analysis and its link to T6. 10 Metabolites as signals: can a metabolite change genes? Acetyl-CoA, 2-oxoglutarate and lactylation. 11 Organs share fuel: how does a body move carbon between organs? The Cori cycle, tracers in whole animals, and GDF15. 12 Fermentation in oxygen: why do some cancer and immune cells ferment glucose? H8 has cancer. 13 Open problems: which control points can medicines use, and how can we measure flux in a person?

**Pictures.** A linear pathway with the control coefficient of each step as a bar. A feedback loop drawn on the pathway from aspartate to threonine. Phosphofructokinase with its activator and inhibitor sites. The mass isotopomer pattern of citrate after 13C glucose, as a bar chart. A map of carbon between liver, muscle and tumour. mTORC1 with the Rag proteins on the lysosome. A mass spectrum with one peak named and three unknown.

**Labs.** Home: yeast in warm sugar water under balloons at three temperatures, with the size of each balloon after one hour. Data labs: take a published kinetic model of yeast glycolysis from BioModels (CC0) and compute its control coefficients; fit a 13C tracer data set from MetaboLights, after its terms are read; check reactions in Rhea (CC BY 4.0) and Reactome (CC0). Single values from BioNumbers are quoted with their BNID.

**Simulations.** `mca`: a linear chain of steps; check: the flux control coefficients add up to 1. `elasticity`: one Michaelis-Menten step; check: the elasticity to substrate is KM/(KM + S), which is 0.5 when S equals KM. `isotopomer`: natural 13C at 1.1%; check: a molecule with 3 carbons has a fraction 0.989³ ≈ 0.967 with no heavy carbon. `charge`: the energy charge; check: all ATP gives 1, all AMP gives 0, and equal amounts of the three give 0.5. `hill`: a cooperative enzyme; check: the ratio EC90/EC10 is 81^(1/n), so 81 for n = 1 and 3 for n = 4.

**Recent research.** Cui and coauthors (2023) solved mTORC1 with TFEB, the Rag proteins and Ragulator, and showed how TFEB is chosen for phosphorylation. Several groups (2017) found GFRAL as the receptor of GDF15 in the brainstem. Hui and coauthors (2017) traced labelled lactate in mice and found that much of the carbon in the citric acid cycle comes from lactate in the blood. Zhang and coauthors (2019) described lactylation of histones; whether it is a cause or a consequence is open. Kaelin, Ratcliffe and Semenza received the Nobel Prize in 2019 for oxygen sensing. Open: control in tissues of a person, and the large number of peaks with no name.

**Sources.** Fell, *Understanding the Control of Metabolism* (1997); Cornish-Bowden, *Fundamentals of Enzyme Kinetics* (4th edition, 2012); Jang, Chen and Rabinowitz, "Metabolomics and isotope tracing", Cell (2018).

**Lean.** The summation theorem: when all rates scale with the amount of enzyme, the flux control coefficients add up to 1. The Hill ratio EC90/EC10 = 81^(1/n) (Th57) and the bound of the MWC model on the Hill slope (Th58). Left null vectors of the stoichiometric matrix give conserved totals, such as ATP + ADP + AMP (Th61). Which step controls a pathway in a living cell has little support: that is a question for measurement.

**Links.** Uses M5 and C4. Recalls M1 and M2. T6 owns genome-scale models, C4 the signalling of mTORC1, C8 mitochondria, G20 proteomics by mass spectrometry, H5 nutrition and H8 cancer.

### M15 Natural Products and Biosynthesis

```yaml
code: M15
title: Natural Products and Biosynthesis
slug: natural-products-and-biosynthesis
shelf: M
level: research
prereqs: [M4, M5]
math3: []
physics3: []
pages: 360
fields: ["Biochemistry", "Microbiology", "Pharmacology and Toxicology"]
status: planned
state: 2026-12
```

**Why read it.** Many medicines, from penicillin to artemisinin, came from molecules that moulds, bacteria and plants make. Cells build these complex molecules on enzyme assembly lines, and the order of the genes often tells the order of the steps. This volume teaches the chemical logic of those lines and how to read a gene cluster as a recipe in outline.

**Milestone.** From the sequence of one biosynthetic gene cluster in a public genome, the reader predicts the class and the core skeleton of its product with an open tool, compares the prediction with the known molecule in a curated database, and lists what the prediction cannot tell.

**Chapters.** 1 Why make it: why do organisms make molecules that they do not need to grow? Defence, signals and competition. 2 Building blocks: which small units start most natural products? Acetate, isoprene units, amino acids and shikimate. 3 Polyketide synthases: how does an assembly line add two carbons at a time? Modules in the order of the steps, with erythromycin. 4 Peptides without a ribosome: how do nonribosomal peptide synthetases join amino acids? Domains for choice, carriage and bonding, with vancomycin. 5 Terpenes: how can one enzyme fold one chain into many ring systems? Cations in terpene synthases, with artemisinin and taxol. 6 RiPPs: how are ribosomal peptides changed after translation? Lanthipeptides such as nisin. 7 Plant pathways: how do plants build long routes across cell types? The anticancer alkaloids of the Madagascar periwinkle. 8 Gene clusters: why do the genes for one product sit together, and why are many silent? 9 Genome mining: how do we predict a molecule from a cluster? Tools such as antiSMASH, their rules and their limits. 10 Proof: how is a predicted molecule confirmed? Mass spectra, molecular networks and NMR, in general words. 11 Medicines from nature: how did avermectin, artemisinin and the statins reach people? The long step from a hit to a medicine (H10). 12 Antibiotics now: where do new classes come from? Mining, chemistry and machine learning; B7 has the targets. 13 Evolution and fair use: how do new pathways arise, and who shares the benefit? Duplication and transfer of clusters, and the Nagoya Protocol.

**Pictures.** The polyketide synthase of erythromycin as a line of modules, with the growing chain on each. One module of a nonribosomal peptide synthetase with its three domains. Strip of five panels: a terpene chain folds and closes rings in one enzyme. Nisin with its rings drawn on the peptide. A gene cluster map with arrows coloured by function. A molecular network from mass spectra, with one known molecule as a seed. *Artemisia annua* in flower beside the structure of artemisinin.

**Labs.** Home: extract the colour of red cabbage with hot water and watch it change with vinegar and baking soda. Data labs: run antiSMASH on a public *Streptomyces* genome from the INSDC databases, list the clusters, and compare one prediction with its entry in MIBiG after its terms are read; compute masses of known products and match them to a public spectrum. Microbes are never grown at home, and the volume treats toxins only by what they do in the body.

**Simulations.** `pks`: a chain from an acetyl starter and malonyl extenders; check: n extension modules give a backbone of 2n + 2 carbons. `isoprene`: terpene sizes; check: n units of five carbons give 5n carbons, so 10, 15 and 20 for geranyl, farnesyl and geranylgeranyl diphosphate. `mass`: monoisotopic mass; check: C6H12O6 has 180.0634, and its ion [M+H]+ is at m/z 181.0707. `stereo`: count stereoisomers; check: n independent stereocentres give 2^n isomers, so 8 for three.

**Recent research.** Ōmura and Campbell shared the Nobel Prize of 2015 for avermectin with Tu Youyou for artemisinin. Zampaloni and coauthors (2024) described zosurabalpin, a new class active against carbapenem-resistant *Acinetobacter baumannii*. Wong and coauthors (2024) found a structural class of antibiotics with explainable deep learning, and Krishnan and coauthors (2025) designed antibiotic candidates with generative models; no approved antibiotic began as an AI find. Urquhart and coauthors (December 2026) showed that large mobile elements called Starships move genes between fungi. Open: how to wake silent clusters, and how to predict structure exactly from sequence.

**Sources.** Dewick, *Medicinal Natural Products: A Biosynthetic Approach* (3rd edition, 2009); Walsh and Tang, *Natural Product Biosynthesis: Chemical Logic and Enzymatic Machinery* (2017); Newman and Cragg, "Natural products as sources of new drugs over the nearly four decades from 01/1981 to 09/2019", Journal of Natural Products (2020).

**Lean.** The carbon counts 2n + 2 and 5n as statements about natural numbers. n independent stereocentres give 2^n stereoisomers. Which molecule a cluster makes has little support: that is a question for chemistry.

**Links.** Uses M4 and M5. M5 owns radical SAM chemistry and enzyme evolution, B7 the targets of antibiotics, H10 drug discovery, H11 toxicology, G17 mobile DNA, and P4 the biology of fungi.

### M16 Metals and Redox Biology

```yaml
code: M16
title: Metals and Redox Biology
slug: metals-and-redox-biology
shelf: M
level: research
prereqs: [M8]
math3: []
physics3: []
pages: 350
fields: ["Biochemistry", "Biophysics", "Microbiology"]
status: planned
state: 2026-12
```

**Why read it.** About a third of proteins are often said to need a metal, and a protein that binds the wrong one fails. Cells must take metals from soil or food, carry them, and give each protein the right one, while they keep oxidants under control. This volume teaches that chemistry and how to test claims about it.

**Milestone.** The reader follows one metal, such as iron or zinc, from the soil or the food to one protein in one organism: the uptake, the carriers, the sensors, the storage and the site in the protein, with the evidence for each step and the gaps.

**Chapters.** 1 Why metals: which jobs can only metals do? Catalysis with charge, electron transfer, binding of oxygen and holding a shape. 2 The right metal: how does a protein get the right one? The Irving-Williams order, and a set free level for each metal. 3 Uptake and storage: how does iron get from soil or food into a cell? Siderophores, transporters, transferrin and ferritin, with zinc for comparison. 4 Sensors: how does a cell know that it has too much or too little? Metal-sensing regulators, and hepcidin in people. 5 Hiding metals: how do hosts keep metals from microbes? The chemistry behind nutritional immunity (B6). 6 Iron-sulfur clusters: how are they built, and why does oxygen harm them? 7 Heme and copper: how do metal enzymes bind and split oxygen? P450, catalase and copper oxidases; M1 has haemoglobin. 8 Nitrogenase: how does a metal cluster break the triple bond of N2? The iron-molybdenum cofactor with its central carbon; P12 has the plants. 9 Hydrogen and methane: how do microbes use nickel and iron? Hydrogenases and methyl-coenzyme M reductase. 10 Oxidants as signals: is hydrogen peroxide damage, a signal, or both? Thiol switches, and why trials of antioxidant pills disappointed. 11 The redox state of a cell: what sets it, and how is it measured? Glutathione, NADPH and encoded sensors. 12 Too much or too little: what happens in people? Iron deficiency, haemochromatosis and Wilson disease; not medical advice. 13 New chemistry in life: how do we judge such a claim? Selenocysteine as a true case, arsenic life as a retracted one, and dark oxygen as an open one.

**Pictures.** A periodic table with the elements of life coloured by use. The Irving-Williams order as a plot of binding strength for six metals. One iron atom from soil through a root, a leaf and into a heme, as a map. Ferritin as a cage with its iron core. The iron-molybdenum cofactor with its central carbon. Strip of four panels: a thiol switch from reduced to oxidised and back. A cell with a redox sensor that changes colour in two compartments.

**Labs.** Home: pull iron from crushed breakfast cereal with a strong magnet; let steel wool rust in a closed jar and see the water rise as oxygen is used. Data labs: count metal sites by element in structures from the Protein Data Bank (CC0); list proteins with metal notes in UniProt (CC BY 4.0) for one bacterium and one plant; follow metal reactions in Rhea (CC BY 4.0).

**Simulations.** `nernst`: the potential of a redox couple; check: at 25 °C a tenfold change in the ratio of oxidised to reduced shifts the potential by 59.2 mV for one electron. `glutathione`: two GSH for one GSSG; check: a tenfold rise in [GSH]²/[GSSG] lowers the potential by 29.6 mV at 25 °C. `occupancy`: a metal sensor; check: half full when the free metal equals Kd, and 10% full at Kd/9. `nitrogenase`: the account of one turnover; check: two NH3 and one H2 need 8 electrons and 16 ATP.

**Recent research.** Coale and coauthors (2024) described a nitrogen-fixing organelle in the alga *Braarudosphaera bigelowii*; P12 has the details. Sweetman and coauthors (2024) reported oxygen made in the dark at the deep sea floor near metal nodules; the paper has carried an Editor's Note since April 2026, and the question is open. The arsenic life paper of Wolfe-Simon and coauthors (2011) was retracted on 24 July 2025. Open: the free level of each metal in each compartment of a living cell, and which oxidant signals are real in tissues.

**Sources.** Lippard and Berg, *Principles of Bioinorganic Chemistry* (1994); Fraústo da Silva and Williams, *The Biological Chemistry of the Elements* (2nd edition, 2001); Halliwell and Gutteridge, *Free Radicals in Biology and Medicine* (5th edition, 2015); Sies and coauthors, "Defining roles of specific reactive oxygen species (ROS) in cell biology and physiology", Nature Reviews Molecular Cell Biology (2022).

**Lean.** The Nernst potential and its 59.2 mV for each tenfold step at 25 °C (Th85). The balance of electrons and ATP in one turnover of nitrogenase as integers. The occupancy curve of a sensor. Which metal a protein holds in a living cell has little support: that is a question for measurement.

**Links.** Uses M8. Recalls M1 for haemoglobin. B6 owns nutritional immunity, H5 diet, P8 the manganese cluster of photosystem II, P12 nitrogen fixation in plants, E10 the origin of life, and L6 the cycles of elements.

## Concept homes

This table covers the volumes that have a block in this file, M1 to M9.

| Concept | Home | Also used in |
| --- | --- | --- |
| Amino acids, peptide bond, levels of structure | M1 | M3, M6, G2 |
| Binding curves and the dissociation constant | M1 | F8, M4, H2 |
| Haemoglobin and cooperative binding | M1 | M5, A8, G4 |
| Michaelis-Menten kinetics | M1 | M5, F5, T6 |
| Kinds of enzyme inhibitor | M1 | M4, M5, H2 |
| ATP as the energy carrier of the cell | M2 | M8, C1, A3 |
| Glycolysis and fermentation | M2 | B3, A10 |
| Citric acid cycle | M2 | M8, C8 |
| Fat oxidation and ketone bodies | M2 | A12, H5 |
| Fed state and fasting | M2 | A7, A12, H5 |
| Reading and judging a structure file | M3 | M7, H10 |
| Confidence of a predicted structure | M3 | G5, H10 |
| Symmetry of large assemblies | M3 | B2, B9 |
| Chemical probes and their controls | M4 | H10 |
| Click and bioorthogonal chemistry | M4 | F13, M9 |
| Degraders and molecular glues | M4 | C7, H20 |
| Rate laws of any scheme | M5 | T6 |
| Transition state binding and isotope effects | M5 | H10 |
| Folding stability, chevron plots | M6 | C7, E6 |
| Amyloid growth | M6 | C7, N14 |
| Phase problem and refinement | M7 | M3 |
| Cryo-electron microscopy and tomography | M7 | F19, G20 |
| Proton motive force | M8 | C8, B3, P8, E10 |
| ATP synthase and its proton cost | M8 | C8, P8 |
| Electron transfer in proteins | M8 | P8 |
| Lipid families and lipid shape | M9 | C2, C6 |
| N-glycans, O-glycans and their reading | M9 | C6, B9, H7 |
| The mechanochemical cycle of one motor: steps, dwells and stall force | M12 | C3, A14 |
| Rotary machines and AAA+ rings as machines | M12 | M8, C7 |
| Intrinsically disordered regions and short linear motifs | M13 | C4, G6 |
| Phase separation, Flory-Huggins theory and the tests of a condensate claim | M13 | C7, G6, N14 |
| Metabolic control analysis | M14 | T1, T6 |
| Isotope tracing and metabolic flux analysis | M14 | T6, H8 |
| Metabolomics by mass spectrometry and NMR | M14 | H5, H8 |
| Oxygen sensing by HIF and VHL | M14 | A8, H8 |
| Polyketide and nonribosomal peptide assembly lines, terpenes and RiPPs | M15 | B7, H10 |
| Biosynthetic gene clusters and genome mining | M15 | B5, P4 |
| Choice, uptake and storage of metals; the Irving-Williams order | M16 | B6, H5, P12 |
| The metal cluster of nitrogenase and its chemistry | M16 | P12 |
| Iron-sulfur clusters and their assembly | M16 | C8 |
| Oxidants as signals and thiol switches | M16 | C8, D5 |

## Notes for the writers

The volumes of shelf M teach toxins only by what they do in the body (41.9 in [41-experiments.md](../41-experiments.md)), and M15 gives no route to any toxin. M16 has the chemistry of the metal cluster of nitrogenase, and P12 has the symbiosis, the cost and the global budget. M14 has the control of metabolism measured with tracers, and T6 has its theory. Check before print: Hui and coauthors (2017) in M14, and the Kavli Prize of Baumeister (2026) in M12.
