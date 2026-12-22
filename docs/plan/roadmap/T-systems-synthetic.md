# Shelf T: Systems and synthetic biology

Shelf T holds two ways to understand a living system: to describe it with models, and to build parts of it and test what we think we know. It starts in year 3 with T2 Synthetic Biology, which explains how people design and build genetic parts and why the field has rules, and in year 4 with T1 Systems Biology, which teaches networks, feedback and flux. Three graduate volumes follow: the engineering of the field and its industry (T3), circuits of genes (T4), and chance inside cells (T5). Five research volumes go to the open questions of 2026: models of metabolism (T6), the limits that noise puts on what a cell can know (T7), minimal cells and genomes made by people (T8), engineered organisms that work in the world (T9), and tissues and materials made for the body (T10). The borders are these. F5 owns the first equations of growth, feedback, switches and rhythms, and F8 the physics of chance; this shelf uses them and does not teach them again. Shelf M owns the single enzyme and its rate laws (M1, M5), and M14 the control of metabolism measured with tracers. C12 owns the information in a signalling path, B3 the growth laws of bacteria, C5 the mitotic switch, D7 organoids, G11 and G21 genome editing, and H14 and H19 cell and gene therapies. The governance of biosecurity is in X6, gene drives in X8, the virtual cell in X2, and the question of what life is in X3; F11 gives the first ethics. On this shelf, every topic on pathogens, synthetic genomes, gene drives and mirror life stays at the level of concepts, history, public debate and rules, and every lab with an engineered organism is a data lab or a reading lab. math3:N4, math3:N10, math3:P4, math3:P5 and math3:C4 give the mathematics, and math3:C23 holds the proofs of the models; physics3:B3, physics3:B8, physics3:T5, physics3:T6, physics3:T9 and physics3:M12 give the physics of networks, noise and patterns. Lean checks the small models of the shelf, such as a conserved total, a switch or a linear program, and the reader checks the cells.

## Summary

| Code | Title | Level | Year | Pages | Milestone |
| --- | --- | --- | --- | --- | --- |
| T1 | Systems Biology | undergraduate | 4 | 430 | A BioModels network built again and one published figure reproduced |
| T2 | Synthetic Biology | undergraduate | 3 | 410 | A published circuit modelled, tested against its data, and judged under the rules |
| T3 | Bioengineering | graduate |  | 420 | Carbon balance and best yield of a published producer strain |
| T4 | Gene Circuits and Networks | graduate |  | 420 | Steady states and bifurcations of a circuit, compared with data |
| T5 | Stochastic Living Systems | graduate |  | 420 | Burst size and rate fitted to open single-molecule counts |
| T6 | Metabolic Modelling | research |  | 360 | Essential genes of a genome-scale model tested against a screen |
| T7 | Information and Noise in Cells | research |  | 360 | Bits through one sensing system, compared with the physical limit |
| T8 | Minimal Cells and Synthetic Genomes | research |  | 370 | Genes of the minimal cell sorted by job, with a plan for one unknown gene |
| T9 | Engineered Living Systems | research |  | 370 | How long an engineered function lasts, and what a regulator asks |
| T10 | Tissue Engineering and Biomaterials | research |  | 370 | The oxygen limit of a published engineered tissue |

Totals: 10 volumes, 3,930 pages. Undergraduate: 2 volumes, 840 pages. Graduate: 3 volumes, 1,260 pages. Research: 5 volumes, 1,830 pages.

## Undergraduate

### T1 Systems Biology

```yaml
code: T1
title: Systems Biology
slug: systems-biology
shelf: T
level: undergraduate
year: 4
prereqs: [G2, F5]
math3: [math3:N4]
physics3: []
pages: 430
fields: ["Systems Biology"]
status: planned
```

**Why read it.** A complete list of the parts of a cell does not tell you what the cell will do. This volume teaches you to draw a network, to write its equations, and to ask which behaviour comes from the wiring and which comes from the parts.

**Milestone.** You take one small published network from BioModels, build it again in your own program, reproduce one figure of the paper, and say which parameters the result depends on and which it does not.

**Chapters.** 1 Parts and wholes: why does a list of parts not explain a cell? Von Bertalanffy, Kacser and Burns, and the field after the genome projects. 2 A model you can trust: what makes a model of a cell useful? Units, assumptions, parameters that data cannot fix, and the shared formats SBML and BioModels. 3 Make and remove: how fast does a protein reach its level? Production, decay and dilution by growth, and a response time of ln 2 divided by the removal rate. 4 Networks as graphs: what do the maps of a cell show, and what do they hide? Transcription, protein and metabolic networks, degree, and the errors of large maps. 5 Motifs: why do some small patterns occur more often than chance? Random networks with the same degrees as the control, and the motifs of *Escherichia coli* and yeast. 6 A gene that controls itself: what does autoregulation give? Negative feedback makes the response faster and the spread smaller, and positive feedback gives memory. 7 Feedforward loops: how does a cell ignore a short signal? Delays and pulses, with the arabinose and galactose systems as tests. 8 Switches in real cells: how does a cell make an all-or-none choice? Ultrasensitivity and positive feedback from F5, tested on the *lac* system. 9 Clocks: what does a network need to oscillate? Negative feedback with delay, and the KaiA, KaiB and KaiC proteins that keep time in a tube; the clock genes of animals are in A13. 10 Robust by design: why does the chemotaxis of *E. coli* adapt exactly? Integral feedback, and the question "robust against what?". 11 Flux balance: how can we predict growth without rate constants? The stoichiometric matrix, steady state, bounds and one linear program; more in T6. 12 The whole cell: what did the model of *Mycoplasma genitalium* in 2012 add, and what did it leave out? 13 Wiring from data: what can expression and perturbation data say about a network? Correlation against cause, and the public contests of network inference. 14 How networks evolved: how do we know whether a motif was selected? Feedforward loops that evolved many times, the argument that duplication and drift alone make motifs, and the tuning of the *lac* level in a test of evolution.

**Pictures.** 1 Opening plate: the transcription network of *E. coli*, each motif in its own colour. 2 A simple gene and a self-repressed gene after the same start. 3 The feedforward loop and its delay. 4 Green and dark *lac* cells at one inducer level. 5 KaiC as a ring of six, with its phosphate marks through one day. 6 The chemotaxis path with the integral loop marked. 7 Flux cone: the allowed region and the optimum at a corner. 8 The parts of the whole-cell model of 2012 as boxes that share a state. 9 A hairball map and the same data cut to its motifs. 10 Tree of species with the independent origins of one motif.

**Labs.** Home: yeast gas against four sugar levels, with a balloon (lab 14 at undergraduate depth), fit by a saturating curve; a yeast growth curve by photos (lab 40); a slime mould network between oat flakes against the shortest path (lab 43). Data labs: models from BioModels (CC0), run and changed; pathways from Reactome (CC0) as graphs; protein networks from STRING (CC BY) against a random control with the same degrees; expression after a sugar shift from GEO; flux balance on the *E. coli* core model of Orth and others (2010) after a licence check, since BiGG files wait for its new terms. Work with engineered bacteria stays a data lab.

**Simulations.** This volume starts the shared package `sims/lib/net`. `response`: production β, removal α; check: the level reaches half of β/α at t = ln 2/α. `ffl`: a coherent feedforward loop with an AND gate and step functions; check: the output starts T = (1/α) ln(Y/(Y − K)) after the input and stops without delay. `adapt`: integral feedback; check: the steady output is the same, to 1e-9, after every step of input. `fba-toy`: six reactions in Gonum lp.Simplex; check: growth equals the hand solution, and the dual price of the uptake bound equals the yield. `conserve`: check: each total given by a left null vector stays constant to 1e-9. Reference programs: COPASI, Tellurium, COBRApy.

**Sources.** Alon, *An Introduction to Systems Biology* (2nd edition, 2019). Palsson, *Systems Biology: Constraint-based Reconstruction and Analysis* (2015). Orth, Thiele and Palsson, What is flux balance analysis?, Nature Biotechnology 28 (2010). Karr and others, A whole-cell computational model predicts phenotype from genotype, Cell 150 (2012).

**Lean.** Mass action keeps every concentration at zero or above (Th60). A left null vector of the stoichiometric matrix gives a total that never changes (Th61). A bounded flux region that is not empty has an optimum, and every feasible dual gives an upper bound on growth (Th104, Th103). Positive feedback with a Hill term has two stable states in a stated range (Th63). Lean checks these statements about the models, not that a cell follows them.

**Links.** Needs G2 and F5. Uses math3:N4 for the equations and math3:C4 for linear programs; physics3:T6 for networks. B3 has growth laws, C12 information in signals, A13 the animal clock. Opens T3, T4, T5, T6, X2.

### T2 Synthetic Biology

```yaml
code: T2
title: Synthetic Biology
slug: synthetic-biology
shelf: T
level: undergraduate
year: 3
prereqs: [G2, F7, F11]
math3: []
physics3: []
pages: 410
fields: ["Synthetic Biology", "Molecular Biology"]
status: planned
```

**Why read it.** People now design genetic parts and put them into cells, and the results are in medicines, foods, sensors and court cases. This volume explains how the design works, why it often fails, and who decides what may be built.

**Milestone.** You take one published genetic circuit, model it, predict its output from the measured parts, compare the prediction with the data of the paper, and write one page on how the circuit breaks down over generations and what rules apply to its use.

**Chapters.** 1 From reading to writing: what does it mean to engineer biology? Recombinant DNA in 1973, the Asilomar meeting of 1975, human insulin made by bacteria, and the first circuits of 2000. 2 Parts: what counts as a biological part? Promoters, ribosome binding sites, coding parts and terminators, and why a part does not act the same in every context. 3 Measure a part: how do we describe what a part does? Transfer functions, units relative to a standard, and why two labs get different numbers for the same part. 4 Design, build, test, learn: how does an engineering cycle work in biology? Design by model and by trial, the cost of each turn, and robots in the loop, in general words. 5 Logic in cells: can a cell compute? Gates from repressors, the toggle switch and the repressilator as first examples, and design automation in 2016; the theory is in T4. 6 The host: why does one circuit act differently in two cells? Burden, shared ribosomes, feedback through growth, and the choice of a host cell. 7 Making molecules: how did yeast come to make the precursor of artemisinin? Metabolic engineering, its long costs, and the market that decided what happened to it. 8 Cells as sensors: how can a bacterium report a chemical? Sensors for arsenic and other pollutants, and the gap between the bench and the field; more in T9. 9 Without cells: what can cell-free systems do? Cell extracts and purified sets of enzymes as a test bed, sensors on paper, and teaching kits. 10 Evolution as a tool and a limit: why do engineered cells change? Directed evolution, recognised by the Nobel Prize in Chemistry of 2018, and the mutations that switch off a costly circuit. 11 Containment: how do we keep an engineered organism where it belongs? Physical and biological barriers as ideas, and why no single barrier is enough. 12 Who decides: what rules govern synthetic biology? F11 is recalled; laws on engineered organisms, the screening of DNA orders as a practice that exists and why, and the debates on synthetic genomes and mirror life, which are in T8 and X6. 13 Who does it: where does synthetic biology happen? iGEM since 2004, community labs and their codes of conduct, industry, and safe ways to train.

**Pictures.** 1 Opening plate: the toggle switch as a circuit and as two valleys. 2 Timeline from 1973 to 2026, with the rules beside the science. 3 The standard symbols for promoter, ribosome binding site, coding part and terminator. 4 A transfer function with floor, top and slope marked. 5 TetR on its operator DNA (PDB 1QPI). 6 Green fluorescent protein (PDB 1EMA) cut open to show the light-making group. 7 Three repressilator traces out of phase. 8 The path from sugar to artemisinic acid in yeast, beside the steps in the plant. 9 Layers of containment as nested boxes, each with its known way to fail.

**Labs.** Home: the transfer function of a red cabbage indicator, with kitchen liquids of known pH and a phone colorimeter (labs 67 and 29). Paper lab: design a circuit with cards, predict its output, then test the prediction in `toggle`. Data labs: gate data from the supplements of Nielsen and others (2016) after a licence check; part records in SynBioHub; burden data from GEO. Reading lab: transformation (lab 50) is read here and done only in a recognised laboratory. No change to the genes of a living thing is made at home.

**Simulations.** `transfer`: a repressor with a Hill curve; check: input at 90 percent of the response divided by input at 10 percent is 81^(1/n). `toggle`: two repressors that repress each other, du/dt = a/(1 + v²) − u and the same for v; check: two stable states for a > 2, one for a < 2. `repressilator`: three repressors in a ring with equal parameters; check: oscillations start when the slope of the loop at the fixed point passes 2. `breakdown`: broken cells grow faster by s; check: their share follows x0 e^(st) / (1 − x0 + x0 e^(st)). All use `sims/lib/net` from T1.

**Sources.** Kitney and Freemont, Synthetic biology: the state of play, FEBS Letters 586 (2012). Gardner, Cantor and Collins (2000) and Elowitz and Leibler (2000), the first two circuits, Nature 403. Nielsen and others, Genetic circuit design automation, Science 352 (2016). Presidential Commission for the Study of Bioethical Issues, *New Directions: The Ethics of Synthetic Biology and Emerging Technologies* (2010).

**Lean.** The Hill curve rises strictly and EC90/EC10 = 81^(1/n) (Th57). Positive feedback with a Hill term has two stable states in a stated range (Th63). Mass action keeps concentrations at zero or above (Th60). The threshold a = 2 of the symmetric toggle is a short new proof. Lean does not say that a circuit works in a cell.

**Links.** Needs G2, F7 and F11. Uses math3:N4 and math3:N10. G11 has genome editing, T4 the theory of circuits, X6 the governance of biosecurity. Opens T3, T4, T8, T9.

## Graduate

### T3 Bioengineering

```yaml
code: T3
title: Bioengineering
slug: bioengineering
shelf: T
level: graduate
prereqs: [T1, T2]
math3: []
physics3: []
pages: 420
fields: ["Bioengineering", "Synthetic Biology"]
status: planned
state: 2026-12
```

**Why read it.** Cells make bread, cheese, insulin, enzymes for washing powder and the antibodies of modern medicine. This volume shows how engineers turn a cell into a reliable producer, where the numbers on yield, rate and cost come from, and why most designs fail on the way from the flask to the tank.

**Milestone.** You take one published case of metabolic engineering, rebuild its balance of carbon from the data of the paper, compute the best yield that the chemistry allows, and say how far the strain is from it and why.

**Chapters.** Part one, the cell as a producer. 1 Old and new: what did people make with microbes before genes were known? From bread and cheese to penicillin in deep tanks during the Second World War. 2 Growth and product: how do yield, rate and titre limit a process? Monod growth, the yield of biomass on sugar, and the chemostat as a tool of measurement. 3 Oxygen, heat and mixing: why does a process change when the tank grows? Transfer of oxygen, the time to mix, and gradients that the cells feel. Part two, design of the biological part. 4 Metabolic engineering: how do you send carbon to one product? Paths, balances of cofactors, and the cases of 1,3-propanediol and 1,4-butanediol. 5 The best yield: what does the chemistry allow? Flux balance from T1 used for design, and the gap to real strains. 6 Enzymes as products and as parts: why did glucose isomerase and washing enzymes come first? Stability and cost; protein design is in M11. 7 Evolution in the tank and on purpose: why do producers lose their power, and how does adaptive evolution in the lab help? Selection against the cost of a product, with the long experiments of E12 as the base. Part three, industrial microbiology and food. 8 Food enzymes and precision fermentation: how did chymosin made by microbes replace most calf rennet? Approval in 1990, labels, and proteins of milk and egg made by fungi and yeast. 9 Cultivated meat: what does it take to grow animal cells for food? Media, scaffolds and cost, and the approvals in Singapore (2020) and the United States (2023). 10 Medicines from cells: how are insulin and antibodies made? Hosts from bacteria to hamster cells, and why the process is part of the product. Part four, measure and judge. 11 Standards: how do two plants know they make the same thing? Reference materials and data that others can use. 12 Is it worth it? Life-cycle analysis, cost against oil and farms, and claims that did not survive. 13 Rules for products: who approves a product of an engineered cell? Food, medicine and environment laws in general terms, and the history of the debate on engineered food.

**Pictures.** 1 Opening plate: a stirred tank cut open, with flows of sugar, air, heat and product. 2 Penicillin from flasks to deep tanks, 1941 to 1945. 3 Chemostat: substrate and biomass against dilution rate, with washout. 4 The path to 1,4-butanediol over the native metabolism of *E. coli*. 5 The designed protein Top7 (PDB 1QYS). 6 Life-cycle map from field to product to waste.

**Labs.** Home: the pH of yoghurt or sauerkraut against time, fit by a growth model (lab 38); a yeast growth curve at three sugar levels for a Monod fit (lab 40). Data labs: enzyme constants from BRENDA (CC BY 4.0) and Rhea (CC BY); designed proteins in the PDB (CC0); carbon balances from published supplements after a licence check; single numbers from BioNumbers with their BNID. Work with engineered organisms stays a data lab or a reading lab.

**Simulations.** `monod`: chemostat with Monod growth; check: steady substrate is Ks D/(μmax − D), and washout comes when D passes μmax S0/(Ks + S0). `kla`: oxygen with transfer coefficient kLa and uptake rate q; check: the steady level is C* − q/kLa. `max-yield`: a small network in Gonum lp.Simplex; check: the yield equals the balance of electrons computed by hand. `cost-loss`: non-producers grow faster by s and start at share x0; check: they reach half of the tank at t = ln((1 − x0)/x0)/s.

**Recent research.** The Nobel Prize in Chemistry of 2024 went to computational protein design and structure prediction (Baker, Hassabis and Jumper). Designed enzymes improved, but a claim that a designed enzyme matches natural ones holds for binding and some steps, not for turnover. Open: whether design by model cuts the number of turns of the cycle, and when bulk chemicals made by cells can compete with oil.

**Sources.** Stephanopoulos, Aristidou and Nielsen, *Metabolic Engineering: Principles and Methodologies* (1998). Doran, *Bioprocess Engineering Principles* (2nd edition, 2013). Nielsen and Keasling, Engineering cellular metabolism, Cell 164 (2016).

**Lean.** In a chemostat, substrate plus biomass divided by yield tends to the inflow level at rate D (Th70). Michaelis-Menten reaches half of its top rate at the Michaelis constant (Th55). A bounded flux region that is not empty has an optimum (Th104). Lean does not say that a strain reaches it.

**Links.** Needs T1 and T2. Uses math3:N4 and math3:C4. M5 has rate laws, M11 protein design, B3 growth laws, E12 experimental evolution, H20 new medicines. Opens T9 and T10.

### T4 Gene Circuits and Networks

```yaml
code: T4
title: Gene Circuits and Networks
slug: gene-circuits-and-networks
shelf: T
level: graduate
prereqs: [T1, G6]
math3: [math3:N10]
physics3: []
pages: 420
fields: ["Systems Biology", "Synthetic Biology"]
status: planned
state: 2026-12
```

**Why read it.** A few genes that control each other can make a switch, a clock, a pulse, a counter or a stripe. This volume gives the mathematics that tells which wiring can do what, and tests each claim against circuits found in nature and circuits built in the lab.

**Milestone.** You take one published circuit, find its steady states and bifurcations by hand and by program, predict the parameter range where it switches or oscillates, and compare the prediction with the published data.

**Chapters.** 1 From wiring to behaviour: what does a phase plane show? Nullclines, steady states, stability and bifurcations, recalled from math3:N10 with gene examples. 2 How a promoter reads its inputs: can we compute expression from binding? Thermodynamic models of regulation, cooperativity and logic; the molecules are in G6. 3 Steep responses: where does ultrasensitivity come from? Cooperativity, enzymes near saturation, many sites, and titration of one protein by another. 4 Two stable states: how do we prove that a cell has a switch? Fold bifurcations, hysteresis, the toggle and the *lac* system. 5 Clocks: what makes a network oscillate, and how well? The Goodwin loop, the repressilator and its improved form of 2016, and oscillators that join positive and negative feedback. 6 One pulse: how does a cell make a short excursion and come back? Excitable circuits and the competence of *Bacillus subtilis*. 7 Exact adaptation: which wiring returns the output to its old level? Incoherent feedforward, integral feedback, the antithetic controller, and fold-change detection. 8 Stripes from circuits: how do circuits make patterns? Band-pass circuits, the Turing condition in its linear form, and links to lateral inhibition in D1 and to morphogenesis in D6. 9 Talk between cells: how do cells count each other? Quorum circuits and clocks kept in step across a colony. 10 Memory and counting: how does a circuit remember an event? Feedback memory against memory written in DNA by recombinases. 11 Modularity and load: why does a circuit change when you connect it? Retroactivity, insulation, and competition for shared machines. 12 Prediction and its limits: how often does a designed circuit work the first time? Design automation and the parts of the error that we can explain. 13 How natural circuits evolved: how do we know? Rewired networks of *E. coli* that survive, the same circuit found in distant species, and circuits that drift without selection. 14 Circuits in human cells: what changes in a mammalian cell? Control circuits in cell therapies as ideas; the therapies are in H14 and H19.

**Pictures.** 1 Opening plate: phase plane of the toggle with nullclines and two basins. 2 A fold bifurcation with its hysteresis loop. 3 Repressilator traces in a mother machine over many generations. 4 The competence excursion as a loop in a phase plane. 5 A map of the three-node wiring that can adapt. 6 A bacterial lawn with a ring made by a band-pass circuit. 7 Retroactivity: one module before and after a load.

**Labs.** Data labs: circuit models from BioModels (CC0), run in your own code and in COPASI; flow and time-lapse data published with circuit papers, after a licence check; expression data in GEO. Work with engineered cells stays a data lab.

**Simulations.** `goodwin`: three stages with equal removal and a Hill term; check: the steady state loses stability only for n > 8. `titrate`: free activator after a sequestering partner; check: as the binding constant goes to zero, the free level tends to max(A − B, 0). `fold-change`: an incoherent feedforward loop; check: a step from 1 to 2 gives the same response as a step from 5 to 10. `antithetic`: check: the steady output is μ/θ for any parameters of the controlled network. `turing2`: two species with diffusion; check: the growth rate at wave number k equals the larger eigenvalue of J − k²D, to 1e-9.

**Recent research.** The repressilator kept time over hundreds of generations once its noise sources were removed (Potvin-Trottier and others, 2016). An antithetic integral controller gave exact adaptation in *E. coli* (Aoki and others, 2019). Design automation produced most but not all of its circuits correctly the first time (Nielsen and others, 2016). Open: how to predict a circuit in a new host, and how to keep it working against evolution.

**Sources.** Alon, *An Introduction to Systems Biology* (2nd edition, 2019). Del Vecchio and Murray, *Biomolecular Feedback Systems* (2014). Strogatz, *Nonlinear Dynamics and Chaos* (2nd edition, 2015).

**Lean.** Positive feedback with a Hill term has two stable states in a stated range (Th63). Sites that switch together give a Hill slope of at most n (Th58). The linear Turing condition holds as stated (Th96), but the nonlinear pattern is not possible to prove now (Th98). The existence of a limit cycle needs a theorem that Mathlib lacks (Th94). Lean checks the models, not the cells.

**Links.** Needs T1 and G6. Uses math3:N10 and math3:N4; physics3:M12 for patterns. C5 has the mitotic switch, C12 signal dynamics, D1 lateral inhibition, D6 morphogenesis, H19 therapies. Opens T7, T9 and C12.

### T5 Stochastic Living Systems

```yaml
code: T5
title: Stochastic Living Systems
slug: stochastic-living-systems
shelf: T
level: graduate
prereqs: [T1, F8]
math3: [math3:P4]
physics3: []
pages: 420
fields: ["Systems Biology", "Biophysics"]
status: planned
state: 2026-12
```

**Why read it.** A cell often holds only a few copies of a messenger RNA, so two cells with the same genes in the same dish differ by chance. This volume gives the mathematics of that chance, the experiments that measured it, and the ways in which living things suppress it, survive it, or use it.

**Milestone.** You take open single-molecule counts of messenger RNA for several genes, fit a model of bursts to each, report burst size and burst rate with their uncertainty, and say which genes the model does not fit and why.

**Chapters.** 1 Small numbers: how many copies of a molecule does a cell hold? Counts from single-molecule methods, and why a mean of a million cells hides them. 2 The master equation: how do we write chance in a reaction network? States, rates, the chemical master equation, and the exact simulation of Gillespie; F5 gave the first example. 3 Birth and death of molecules: what does the simplest gene give? Poisson counts, the Fano factor, and what a departure from Poisson tells you. 4 Bursts: why are messenger RNAs made in groups? The telegraph model, gamma distributions of protein, and live counts in bacteria and human cells. 5 Two kinds of noise: is the difference between cells in the gene or around it? Two reporters in one cell, intrinsic and extrinsic noise, and the mistakes in reading the plot. 6 Noise through a network: how does noise pass from gene to gene? The linear noise approximation, feedback that lowers noise, and its limits. 7 Division as a source of noise: what happens when a cell splits its contents? Binomial sharing, and how to tell it from noise in synthesis. 8 Waiting times: when does a stochastic event happen? First passage, timers in cells, and the timing of lysis by a phage. 9 Chance choices: how does a cell pick one fate by chance? Switches driven by noise, rates of switching, and the lysis or lysogeny choice of phage lambda as a case to read with care. 10 Bet hedging: when does it pay for a population to vary? Growth in a changing world, dormant cells (B7 has persisters), and the bet hedging that evolved in a test tube. 11 Accuracy at a cost: how does a cell read with fewer errors than binding allows? Kinetic proofreading in general; the T cell case is in H7. 12 Few cells: what does chance do to a lineage? Branching processes, extinction of new mutants and new clones, and the Luria and Delbrück test recalled from B3. 13 How noise evolved: is noise a cost, a tool, or both? Low noise in essential genes, and noise in single-cell count tables read with care.

**Pictures.** 1 Opening plate: identical *E. coli* cells in red, green and yellow, two reporters of one promoter. 2 A live trace of one gene with its bursts. 3 Protein counts with a gamma fit. 4 The plane of two reporters with intrinsic and extrinsic noise marked. 5 A Gillespie path beside the mean of the equations. 6 Kinetic proofreading as a ladder with exits. 7 Noise against mean for thousands of yeast proteins, essential genes coloured.

**Labs.** Home: the spread of grey values against light in dim phone photos, a test of Poisson counts (lab 80); a die changed with clay as a model of a biased chance event (lab 61). Data labs: single-molecule counts published with their papers, after a licence check; single-cell RNA counts from CELLxGENE (CC BY); films from the BioImage Archive with each entry's licence; copy numbers from BioNumbers with their BNID.

**Simulations.** Shared `sims/lib/kinetics` gives the Gillespie step. `two-stage`: messenger RNA and protein; check: the protein Fano factor is 1 + b/(1 + η), with b the burst size and η the ratio of protein to messenger removal rates. `telegraph`: a gene that switches on and off; check: the mean count is r/γ times k_on/(k_on + k_off). `dual`: two reporters with a shared factor; check: the intrinsic estimate matches the set value within its interval. `share`: binomial division of N molecules; check: the added variance is N/4. `founder`: a Poisson branching process with mean 2; check: the extinction probability is the least root of q = e^(2(q − 1)), about 0.2032.

**Recent research.** The copy numbers of about 1,000 proteins and their messengers were counted in single *E. coli* cells (Taniguchi and others, 2010). In control data, droplet single-cell counts show no more zeros than sampling gives (Svensson, 2020). Bet hedging evolved in a test tube under changing selection (Beaumont and others, 2009). Open: how to separate chance from hidden states such as size and stage of the cell cycle.

**Sources.** Raj and van Oudenaarden, Nature, nurture, or chance: stochastic gene expression and its consequences, Cell 135 (2008). Paulsson, Summing up the noise in gene networks, Nature 427 (2004). Bressloff, *Stochastic Processes in Cell Biology* (2014).

**Lean.** The mean squared displacement of Brownian motion grows in proportion to time (Th99). A finite chain with reachable absorbing states is absorbed with probability one (Th10). The extinction probability of a branching process is the least fixed point of its generating function (Th80). Kinetic proofreading has a sharp bound on its error (Th59). Data decide whether a cell follows them.

**Links.** Needs T1 and F8. Uses math3:P4; physics3:T5 and physics3:T9. C1 has the random walk, B3 the Luria and Delbrück test, B7 persisters, H7 proofreading in T cells, G12 single-cell data. Opens T7.

## Research

### T6 Metabolic Modelling

```yaml
code: T6
title: Metabolic Modelling
slug: metabolic-modelling
shelf: T
level: research
prereqs: [T1, M5]
math3: [math3:C4]
physics3: []
pages: 360
fields: ["Systems Biology", "Biochemistry"]
status: planned
state: 2026-12
```

**Why read it.** A genome lists the enzymes of an organism, and a model of thousands of reactions can turn that list into predictions of growth, waste and essential genes. This volume teaches how such models are built, what they predict well, where they fail, and how to test them.

**Milestone.** You take a published genome-scale model, test its predictions of essential genes against an open knockout screen, find the reactions that cause the largest errors, and write what a better model would need.

**Chapters.** 1 The matrix: what does the stoichiometry of a network contain? Null spaces, conserved totals, dead ends, and the history of the method. 2 From genome to model: how is a reconstruction built? Rules that join genes to reactions, gaps, manual curation, and shared tests of quality. 3 Flux balance in depth: why should a cell maximize growth? Objectives, the range of each flux at the optimum, solutions with the least total flux, and loops that break the laws of energy. 4 Pathways as geometry: what are the smallest routes through a network? Elementary flux modes and extreme rays of the flux cone. 5 Knockouts: can a model say which genes a cell needs? Predictions against knockout collections, and the minimal change of fluxes after a loss. 6 Energy and direction: which way can a reaction go? Estimates of free energy, and models with constraints from thermodynamics. 7 Kinetic models: when do we need rate laws, and can enzyme constants measured in a tube explain a cell? Yeast glycolysis as the test, and ensembles of parameters. 8 Control of flux: which step controls a pathway? Metabolic control analysis, its summation theorem, and why there is rarely one rate-limiting step; tracer measurements are in M14. 9 Growth and allocation: why do fast-growing cells waste carbon? Overflow metabolism explained by the cost of proteins, and models that include the making of enzymes; growth laws are in B3. 10 Communities: how do species share a metabolism? Models of cross-feeding and of the gut community, and what they leave out. 11 Human tissues: what can a model of a human cell say? Context-specific models from expression data, inborn errors, and the limits of claims about cancer. 12 Evolution of metabolic networks: how do we know? Bacteria that evolved toward the growth that a model predicted, the gain of citrate use in the long experiment, and the origin of paths by recruitment of enzymes. 13 Learned models: can machine learning fill the missing enzyme constants? Predictions of turnover numbers and how far they are from measured values.

**Pictures.** 1 Opening plate: central metabolism of *E. coli* with fluxes as line widths at two growth rates. 2 The flux cone with its extreme rays and one optimum. 3 A model's essential genes against a knockout screen, as a table of four boxes. 4 Control coefficients along a pathway, summed to one. 5 Overflow: acetate against growth rate, model and data. 6 Turnover numbers predicted against measured, on log axes.

**Labs.** Data labs: kinetic models from BioModels (CC0); reactions from Rhea (CC BY) and enzyme constants from BRENDA (CC BY 4.0); published genome-scale models and knockout data after a licence check, with BiGG files waiting for its new terms; single numbers from BioNumbers with their BNID. KEGG and SABIO-RK are not used. Reference programs: COBRApy 0.32.1 and HiGHS; the Go programs stay at textbook size.

**Simulations.** `efm`: elementary modes of a network of eight reactions; check: the program finds the hand list, and each mode is an extreme ray. `fva`: check: at the optimum, the range of each flux contains the solution with the least total flux. `duality`: check: the primal and dual optima agree to 1e-9. `mca`: a chain of three enzymes with linear rate laws; check: the flux control coefficients sum to one to 1e-9. `overflow`: two paths to energy with different protein costs and one limit on protein; check: the switch growth rate equals the hand solution of the two constraints.

**Recent research.** Overflow metabolism in *E. coli* follows from the cost of proteins (Basan and others, 2015). Shared tests now score the quality of genome-scale models (Lieven and others, 2020). A curated model of human metabolism, Human1, joined earlier lines of work (Robinson and others, 2020). Open: the objective of a human cell, the missing enzyme constants, and predictions in conditions that the model never saw.

**Sources.** Palsson, *Systems Biology: Constraint-based Reconstruction and Analysis* (2015). Fell, *Understanding the Control of Metabolism* (1997). O'Brien, Monk and Palsson, Using genome-scale models to predict biological capabilities, Cell 161 (2015).

**Lean.** Each left null vector of the stoichiometric matrix gives a conserved total (Th61). Each dual feasible point bounds the growth objective (Th103), and a bounded flux region that is not empty has an optimum (Th104). Elementary flux modes are the extreme rays of the flux cone (Th106). Strong duality (Th105) is cited, not proved. A short new proof can check the summation theorem for a chain. No proof says that a cell maximizes growth.

**Links.** Needs T1 and M5. Uses math3:C4 for linear programs and cones. M2 has metabolism, M14 tracers and metabolomics, B3 growth laws, B5 microbial communities, E12 experimental evolution. Opens X2.

### T7 Information and Noise in Cells

```yaml
code: T7
title: Information and Noise in Cells
slug: information-and-noise-in-cells
shelf: T
level: research
prereqs: [T4, T5]
math3: [math3:P5]
physics3: []
pages: 360
fields: ["Systems Biology", "Biophysics"]
status: planned
state: 2026-12
```

**Why read it.** A cell must sense its world with a few molecules, copy its genome with few errors, and act before it is too late. This volume asks what physics and information theory allow, how close real cells come to those limits, and what the word "information" means and does not mean in biology.

**Milestone.** You take open data from one sensing system, estimate how many bits pass from input to output with a corrected estimator, compare the result with the physical limit, and state what would change your number.

**Chapters.** 1 Bits in biology: what does information mean for a cell? Entropy and mutual information, and the metaphors of "genetic information" that mislead. 2 Measure a bit: why do estimates from data go wrong? Bias in small samples, binning, and corrections. 3 Limits to sensing: how precisely can a cell measure a concentration? The limit of Berg and Purcell, its later forms, and chemotaxis near the limit. 4 Bits through a gene: how much can a promoter pass from input to output? Capacity of transcription and the shape of the best response. 5 Optimal codes: does a network use its capacity? The gap genes of the fly embryo as a test; position as a biological fact is in D6. 6 The cost of a bit: what does sensing and memory cost in energy? Landauer's bound, and the trade of energy, speed and accuracy in adaptation. 7 Copy with few errors: how do cells reach error rates far below binding? Proofreading from T5, and the measured error rates of replication, transcription and translation. 8 The worth of a bit: how much faster does a population grow when it knows its world? Betting in a changing world and the value of a cue. 9 Prediction: can a microbe anticipate the next change? Learned order of stresses in bacteria and yeast, and predictive information. 10 The genome as a store: how much can DNA hold, and how much of it is used? Two bits per base, and why capacity is not function. 11 How sensing systems evolved: how do we know? The chemotaxis system traced across bacteria and archaea by comparison of genomes. 12 The limits of the frame: what does information theory not say about meaning, cause and function?

**Pictures.** 1 Opening plate: a cell as a channel, with noise added at each step. 3 A receptor that counts molecules in a time window. 4 Gap gene profiles along the fly embryo, with the error of position. 5 Energy, speed and accuracy as three axes. 6 Growth with and without a cue in a changing world. 7 Error rates of copying from DNA to protein on one log axis.

**Labs.** Home: treat the phone camera in dim light as a channel and count how many grey levels you can tell apart (lab 80). Data labs: single-cell response data published with sensing papers, after a licence check; expression profiles of embryos from published sources with their licence; error rates from BioNumbers with their BNID; traces from the BioImage Archive with each entry's licence.

**Simulations.** `bits`: two Gaussian variables with correlation ρ; check: the corrected estimate tends to −(1/2) log₂(1 − ρ²) as samples grow. `blahut`: the Blahut-Arimoto algorithm for a discrete channel; check: for a Z channel with error 1/2 the capacity is log₂(1.25), about 0.3219 bits. `dpi`: a chain of two noisy steps; check: the information at the end never exceeds the information after the first step. `count`: arrivals at rate kc over time T; check: the relative error of the estimate of c is 1/√(kcT). `kelly`: a population bets on two environments; check: a cue raises long-run growth by exactly the mutual information in the proportional betting model.

**Recent research.** The gap genes of the fly embryo carry enough information to fix position to about one cell, and a decoder of their levels predicts the pattern in mutants (Petkova and others, 2019). Chemotaxis in *E. coli* is limited by the information that the cell gets (Mattingly and others, 2021). Open: whether cells in tissues work near these limits, and what a bit costs inside a real cell.

**Sources.** Bialek, *Biophysics: Searching for Principles* (2012). Cover and Thomas, *Elements of Information Theory* (2nd edition, 2006). Tkačik and Bialek, Information processing in living systems, Annual Review of Condensed Matter Physics 7 (2016).

**Lean.** Four bases carry at most two bits per position, with equality only at equal frequencies (Th112). Processing cannot raise the relative entropy between two hypotheses (Th113). A cue raises the long-run growth of a betting population by at most the mutual information (Th114). Kinetic proofreading has a sharp bound on its error (Th59). Lean does not say what a cell knows.

**Links.** Needs T4 and T5. Uses math3:P5; physics3:T9 for the cost of information. C12 has information in signalling paths, D6 position in the embryo, F10 the philosophy of information in biology. Opens X2.

### T8 Minimal Cells and Synthetic Genomes

```yaml
code: T8
title: Minimal Cells and Synthetic Genomes
slug: minimal-cells-and-synthetic-genomes
shelf: T
level: research
prereqs: [T2, G9]
math3: []
physics3: []
pages: 370
fields: ["Synthetic Biology", "Genomics"]
status: planned
state: 2026-12
```

**Why read it.** What is the smallest set of genes that lets a cell live and divide, and what do we learn when people write a genome instead of reading one? This volume follows the minimal cell from an idea to a computer model of its whole cycle, and it gives the debates and rules that came with each step.

**Milestone.** You take the published gene list of the minimal cell JCVI-syn3A, sort its genes by known job, find the genes whose job is still unknown, and write how you would use the public whole-cell model and the published data to propose a job for one of them.

**Chapters.** 1 The least a cell needs: how small can life be? Ideas from Morowitz to the gene lists of the 1990s that compared the first small genomes. 2 Essential genes: how do we find which genes a cell needs? Screens of gene loss in general words, and why "essential" depends on the food and on the other genes. 3 A genome written by people: what did the cell of 2010 show? A chemically made bacterial genome that ran a cell, what was new, and what was not. 4 Smaller: what did JCVI-syn3.0 teach in 2016? A genome of 531 kbp with 473 genes, 149 of them of unknown job, and a later form, syn3A, that divides normally. 5 The whole-cell model: can a computer follow one minimal cell through its cycle? The model of 2022 and the spatial model of 2026, and what they still leave out. 6 Evolution of a minimal cell: does a cell with no spare genes still adapt? Fitness regained over 2,000 generations, and what changed. 7 Yeast with written chromosomes: what does Sc2.0 test? Redesigned chromosomes, a built-in way to shuffle genes, and the step that is left: all chromosomes in one strain. 8 A changed genetic code: what does it mean to free a codon? Syn61 in 2019 and Syn57 in 2025 as ideas, resistance to viruses, and, as a barrier, dependence on an amino acid that nature does not make. 9 Cells from parts: can we build a cell from the bottom up? Vesicles, expression without cells, and the 2026 preprint of a vesicle with a 90 kb genome that still needs purified ribosomes. 10 Writing human DNA: what is the Synthetic Human Genome project? Its start in 2025, its programme on ethics and society, and the transfer of whole human chromosomes as a first step. 11 Mirror life: why did scientists ask in 2024 that nobody build a mirror bacterium? Chirality, the reasons for the warning, the meetings that followed, and why there was still no binding rule in December 2026. 12 Who decides: what rules apply to synthetic genomes? The screening of DNA orders as a practice that exists and why, the United States framework of 2026, and the international debate; governance in full is in X6.

**Pictures.** 1 Opening plate: JCVI-syn3A as a cell drawn to scale, with every gene in a colour for its job. 2 Circular gene maps of *Mycoplasma mycoides*, syn1.0 and syn3.0 side by side. 3 Pie of known and unknown jobs in the minimal genome. 4 One frame of the spatial whole-cell model. 5 A codon table with the freed codons greyed out. 6 Timeline from 1995 to 2026 with science and rules on two lines.

**Labs.** Home: clay models of molecules and their mirror images (lab 70). Data labs: the genome of syn3A and its annotation from public archives; published essential-gene data after a licence check; the public code and outputs of the whole-cell model; protein structures of unknown genes predicted in open databases. Reading labs: the 2024 policy paper on mirror life, the project texts of the Synthetic Human Genome project, and the public summary of the 2026 United States framework on DNA screening. All work on genomes and cells stays a data lab or a reading lab. The volume gives no sequences, no protocols and no sources of material, and an outside biosecurity reader checks it before release.

**Simulations.** `minimal`: a genome with core genes and two redundant pairs; check: the program finds exactly four minimal sets of equal size, so "the" minimal genome is not unique. `fixation`: a Moran population of size N and one mutant with fitness r; check: it takes over with probability (1 − 1/r)/(1 − 1/r^N). `codons`: a codon table; check: a table that frees seven codons keeps 57 codons in use and still codes 20 amino acids.

**Recent research.** Thornburg and others (Cell, 2026) followed the full cycle of JCVI-syn3A in a spatial model, with a cycle of about 100 minutes and public code. Robertson and others (Science, 2025) made *E. coli* Syn57, which uses 55 codons for 20 amino acids. Gaut, Adamala, Engelhart and others put a 90 kb genome in a vesicle in July 2026 (preprint), and the authors do not call it alive. Moger-Reischer and others (2023) showed that the minimal cell can evolve. Open: the job of every gene in the minimal cell, and a made cell that makes its own ribosomes.

**Sources.** Hutchison and others, Design and synthesis of a minimal bacterial genome, Science 351 (2016). Glass and others, Minimal cells: real and imagined, Cold Spring Harbor Perspectives in Biology 9 (2017). Adamala and others, Confronting risks of mirror life, Science 386 (2024).

**Lean.** Little support, because a genome is not a theorem. Four bases carry at most two bits per position (Th112). Surface over volume scales as one over size (Th100). The Moran fixation formula is a short new proof by a sum of a geometric series. Lean says nothing about what is alive.

**Links.** Needs T2 and G9. E10 has the origin of life, F11 the first ethics, G21 the frontiers of genome engineering. X3 asks what life is, and X6 holds the governance of biosecurity. Opens X3 and X6.

### T9 Engineered Living Systems

```yaml
code: T9
title: Engineered Living Systems
slug: engineered-living-systems
shelf: T
level: research
prereqs: [T3, T4]
math3: []
physics3: []
pages: 370
fields: ["Synthetic Biology", "Bioengineering"]
status: planned
state: 2026-12
```

**Why read it.** Engineered cells that work in a flask often stop working in soil, in water or in a gut. This volume asks what it takes for an engineered organism to do a job in the world, how long the job lasts, how it is kept in place, and who decides whether it may leave the lab.

**Milestone.** You take one published field or clinical study of an engineered organism, list what was measured and what was not, model how long its engineered function lasts under mutation and competition, and write the questions that a regulator and a public meeting would ask.

**Chapters.** 1 Out of the lab: what changes when an engineered organism leaves the flask? The first approved field test of engineered bacteria in 1987, the rules that followed, and the Cartagena Protocol of 2000. 2 Sensors in the field: what makes a living sensor useful outside? Arsenic in well water as a case, sensors with and without cells, and the gap to an approved test. 3 Cleaning soil and water: can engineered microbes do better than natural ones? Bioremediation with and without engineering, and why natural communities often win. 4 Microbes on farms: what do engineered soil microbes add? Supply of nitrogen by microbes as a case; engineered crops are in P11. 5 Living medicines: can a bacterium in the gut treat a disease? Strains for phenylketonuria in trials, a late trial that stopped in 2024, and what such trials must show; cell therapies are in H19. 6 Living materials: can cells make a material and keep it working? Biofilms with designed proteins, fungal materials, and the line between results and claims. 7 Many strains together: why split a task between strains? Communities, division of labour, and the stability of mixed cultures. 8 Shape and pattern: how do engineered cells form tissues and patterns? Contact signals that sort cells into layers; development itself is in D6. 9 Keeping it in place: how do engineers limit where an organism lives? Layers of containment as ideas, escape frequency as a design target, and why evolution wears down every barrier. 10 Evolution in the world: what happens to an engineered function outside? Loss by mutation, gene transfer to other species, and how monitoring finds it. 11 Who decides about a release? Risk assessment, staged trials, public consultation, and cases where trust was gained and lost; gene drives are in X8 and biosecurity in X6.

**Pictures.** 1 Opening plate: a living material beside its cells under the microscope. 2 Timeline of releases and rules from 1987 to 2026. 3 A sensor dose curve with the guideline value of 10 µg/L for arsenic in water. 4 Layers of containment, each with its measured escape frequency on a log axis. 5 Two strains that feed each other, as a map of a colony. 6 A ball of cells sorted into layers by contact signals.

**Labs.** Home: buried tea bags as the baseline of natural decay in soil (lab 23); a sensor curve with the phone colorimeter (lab 29). Data labs: trial records of engineered strains in ClinicalTrials.gov; public registers of field releases; genome data in public archives. Reading labs: the Cartagena Protocol and one national law on release. All work with engineered organisms stays a data lab or a reading lab, and the volume gives no method for a release or for getting round containment.

**Simulations.** `loss`: a circuit lost with probability μ at each division, with no selection; check: the working share after t generations is (1 − μ)^t. `pair`: two strains that feed each other; check: the stability of the shared state matches the eigenvalues of the 2 by 2 matrix. `fade`: a released population that falls at rate d; check: it falls below one cell at t = ln(N0)/d. `detect`: a sensor with a noisy blank; check: the limit of detection is the dose whose mean response exceeds the blank by three standard deviations.

**Recent research.** An engineered strain lowered blood phenylalanine in mice and monkeys (Isabella and others, 2018), and in February 2024 a phase 3 trial of a related strain stopped because it was unlikely to meet its main goal, not because of safety. Contact signals built into cells made layered shapes (Toda and others, 2018). Open: function that lasts months outside the lab, containment that holds under evolution, and measures of public trust.

**Sources.** Riglar and Silver, Engineering bacteria for diagnostic and therapeutic applications, Nature Reviews Microbiology 16 (2018). Nguyen and others, Engineered living materials, Advanced Materials 30 (2018). Cartagena Protocol on Biosafety (2000).

**Lean.** Little support, because a field is not a model. The extinction probability of a branching process is the least fixed point of its generating function, so a strain with mean offspring below one dies out (Th80). In a chemostat, substrate plus biomass over yield tends to the inflow level (Th70). Lean does not say that an organism stays where it is put.

**Links.** Needs T3 and T4. L11 has biological control and soils, P11 engineered crops, B5 microbial communities, H19 cell therapies, X8 gene drives, X6 governance. Opens X8.

### T10 Tissue Engineering and Biomaterials

```yaml
code: T10
title: Tissue Engineering and Biomaterials
slug: tissue-engineering-and-biomaterials
shelf: T
level: research
prereqs: [T3, D2]
math3: []
physics3: []
pages: 370
fields: ["Bioengineering", "Cell Biology"]
status: planned
state: 2026-12
```

**Why read it.** Skin, cartilage and bladder grown from cells have reached patients, but a thick organ made in a lab has not. This volume explains how cells, materials and flow are put together into tissues, why oxygen and the immune system set the hardest limits, and how to tell a working product from a promise.

**Milestone.** You take one published engineered tissue, compute from its size and its cell density whether oxygen can reach every cell without vessels, compare your answer with the survival that the paper reports, and propose the change that the numbers ask for.

**Chapters.** 1 Replace a part: what did people try before tissue engineering? Implants and grafts, and the definition of the field by Langer and Vacanti in 1993. 2 A material meets the body: what happens in the first minutes and months? Proteins on the surface, the foreign body response, and the capsule round an implant. 3 Scaffolds: what should a scaffold give a cell? Pores, rate of breakdown, natural and synthetic polymers, and tissues with their cells washed out. 4 Stiffness as a signal: why does a stem cell care how hard its dish is? Matrix stiffness and fate; mechanosensing itself is in C9. 5 Gels: how does a soft network of water hold cells? Swelling, mesh size and gels that change on a signal. 6 Oxygen: why does a thick tissue die without vessels? Diffusion against use, the limit of a few hundred micrometres, and ways to grow vessels. 7 Printing tissues: what can printing with cells do today? Methods in general words, survival of cells, and the gap between shape and function. 8 Organs on chips: can a chip replace an animal test? The lung on a chip of 2010, the change in United States law in 2022, and what chips still miss; organoids are in D7. 9 Products in clinics: what reached patients, and what failed? Skin substitutes, cartilage cell implants and bladders from cells; and the synthetic windpipes of Macchiarini, with the deaths of patients, retractions, and his conviction in Sweden in 2023. 10 Grafts made from stem cells: how can materials help islets and neurons survive? Capsules and devices for immune protection, with the clinical results recalled from D2 and H19. 11 Organs from pigs: what does it take to use an animal organ? Donor pigs edited for the human immune system as a concept, the pig heart of 2022, pig kidneys since 2024, a pig liver in a brain-dead person for 11 days in 2026, and a kidney trial with no results by December 2026. 12 Materials made by evolution: how did bone, nacre and silk become so tough, and how do we know? Comparison of living species and fossils; the safety factor of bone is in A9. 13 Rules and fairness: how is an engineered tissue judged safe? Regulation of products that join cells and devices, clinics that sell unproven treatments, and access and cost.

**Pictures.** 1 Opening plate: a porous scaffold before and after cells fill it, at the same scale. 2 Strip: the foreign body response from first hour to capsule. 3 Oxygen against depth in a slab of tissue, with the dead zone marked. 4 Stem cells on soft, medium and stiff gels. 5 A lung on a chip, cut open to show air, membrane and flow. 6 A branched vessel network that obeys Murray's law. 7 Timeline from 1993 to 2026 of products, failures and rules.

**Labs.** Home: dye that spreads in water and in gelatine (lab 74), and how far a coin sinks into gelatine of three strengths, as a measure of stiffness (lab 81; hazard 1, an adult pours the hot water). Data labs: mechanical and composition data from published supplements after a licence check; structures of collagen and silk proteins in the PDB (CC0); trial records in ClinicalTrials.gov; atlases of human tissues from CELLxGENE (CC BY). Work with human cells and animal tissue stays a data lab or a reading lab.

**Simulations.** `oxygen-slab`: diffusion with constant use q, supplied on one face at C0; check: the deepest layer that keeps oxygen is at √(2DC0/q). `scaffold-loss`: breakdown at rate k; check: half of the mass is gone at ln 2/k. `composite`: two materials in a mix; check: the computed stiffness lies between the bounds of springs in series and in parallel. `gel-dye`: a random walk in a gel; check: the mean squared distance grows as 2Dt in one dimension.

**Recent research.** Stem-cell islets freed 10 of 12 people with type 1 diabetes from insulin at one year, with drugs against rejection (Reichman and others, 2025). A pig liver replaced the liver of a brain-dead person for 11 days (Tao and others, 2026). The EXPAND trial of pig kidneys (NCT06878560) had no published results by December 2026. Open: thick tissues with vessels that last, and grafts that need no drugs against rejection.

**Sources.** Langer and Vacanti, Tissue engineering, Science 260 (1993). Ratner and others, *Biomaterials Science: An Introduction to Materials in Medicine* (4th edition, 2020). Lanza, Langer, Vacanti and Atala, *Principles of Tissue Engineering* (5th edition, 2020).

**Lean.** The mean squared displacement grows in proportion to time (Th99). Surface over volume scales as one over size (Th100), which is why large tissues need vessels. Murray's law follows from the least cost of a branch (Th101). The oxygen depth is a short new proof by solving a quadratic. Little support for the response of the body, which is a question for data.

**Links.** Needs T3 and D2. Uses physics3:C4 for gels. C9 has mechanosensing, D6 tissue mechanics, D7 organoids, D8 regeneration, A9 the safety factor of bone, H19 cell therapy.

## Concept homes

| Concept | Home | Also used in |
| --- | --- | --- |
| Networks as graphs; motifs against a random control | T1 | T4, G6, C12 |
| Response time of make and remove; dilution by growth | T1 | T4, T5, B3 |
| Robustness and integral feedback | T1 | C4, T4, C12 |
| Flux balance analysis, first form | T1 | T3, T6, M2 |
| Shared program package `sims/lib/net` | T1 | T2, T4, T6, X2 |
| Design, build, test, learn | T2 | T3, T9, M11 |
| Biological parts and their measurement | T2 | T3, T4 |
| Toggle switch and repressilator as built circuits | T2 | T4, F5 |
| Burden and the host of a circuit | T2 | T3, T4 |
| Expression without cells (cell-free systems) | T2 | T8, T9 |
| Industrial microbiology and food biotechnology | T3 | P4, B1 |
| Yield, titre, rate and oxygen transfer | T3 | T9, T10 |
| Metabolic engineering | T3 | T6, M2 |
| Bifurcations, two stable states and oscillation in gene circuits | T4 | C5, C12, D6, A13 |
| Exact adaptation by wiring: incoherent feedforward, antithetic control | T4 | C12 |
| Retroactivity and modularity | T4 | T9 |
| Chemical master equation; Gillespie in depth (first form in F5) | T5 | T7, C12, H7 |
| Bursts; intrinsic and extrinsic noise | T5 | T7, G12, C12 |
| Bet hedging | T5 | T7, B7, E12 |
| Kinetic proofreading in general (T cell case: H7) | T5 | H7, T7 |
| Genome-scale metabolic reconstruction | T6 | M2, B5, X2 |
| Elementary flux modes | T6 | M14 |
| Metabolic control analysis, theory | T6 | M14 |
| Overflow metabolism and the cost of proteins | T6 | B3 |
| Physical limits to sensing | T7 | C12, B3 |
| Fitness value of information | T7 | C12, E12 |
| Energy cost of sensing and memory | T7 | C12 |
| The minimal cell and its gene list | T8 | E10, X3, B1 |
| Synthetic genomes: concepts and history | T8 | X6, G21 |
| Recoded genomes and changed genetic codes | T8 | G21, T9 |
| Bottom-up synthetic cells | T8 | X3, E10 |
| Mirror life: the science of the 2024 warning (chirality: F3; governance: X6) | T8 | F11, X3, X6 |
| Release of engineered organisms: history and rules | T9 | X8, X6 |
| Containment of engineered organisms | T9 | T2, X8 |
| Living medicines and living materials | T9 | H19, T10 |
| Biomaterials and the foreign body response | T10 | H19, A9 |
| Scaffolds, gels and printing of tissues | T10 | D7, D8 |
| Oxygen limit of a thick tissue | T10 | D7 |
| Organs on chips | T10 | H10, D7 |
| Organs from pigs | T10 | H19 |

## Notes for the writers

T1 recalls the switches, rhythms and first Gillespie runs of F5 and uses them on real systems; it does not teach them again. T2 shows the toggle switch and the repressilator as built objects, and T4 gives their theory. T1 starts the shared package `sims/lib/net`; the Gillespie step stays in `sims/lib/kinetics` from F5 and M1.

C12 needs T4: T4 gives bifurcations and adaptation by wiring in general, and C12 applies them to signalling paths. T7 treats the limits of information in general (sensing, gene regulation, cost, fitness), and C12 keeps information in signalling paths. Position in the embryo stays in D6.

T6 holds the theory of metabolic control analysis, and M14 holds its measurement with tracers and metabolomics. 

Safety. T2 chapters 11 and 12, all of T8 and T9 chapter 9 stay at concepts, history, public debate and rules. They give no sequences, no protocols, no sources of material, and no ways round containment or screening. Genome language models that designed phage genomes (King and others, 2025, preprint) are left out of T8; they belong to X6 and X10 as a policy topic, and so does the history of synthetic virus genomes. T8 has an outside biosecurity reader before release (Q8).

Dated facts: the United States screening framework of November 2026 (compliance due 16 January 2027), the Synthetic Human Genome project, Sc2.0, the EXPAND trial and the mirror life debate change fast; the writer checks each against its source at the time of writing and states the date.

BiGG files wait for the new terms of BiGG; the flux labs of T1 and T6 use the core model and BioModels until then. KEGG and SABIO-RK are never used.

Check before print: the claim of Nielsen (2016) on how many circuits worked as designed, and the count of proteins in Taniguchi (2010).
