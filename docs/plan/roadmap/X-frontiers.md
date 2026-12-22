# Shelf X: Frontiers

Shelf X holds the research volumes at the edge of what biology knows in December 2026. Each volume starts where one or more base volumes stop, and each states the date of its state, because these questions move every year. X1 asks whether life exists elsewhere and borders E10 (origin of life), B8 (limits of life) and the volume on planets in Physics 3.0. X2 asks whether a cell can be predicted by a computer and builds on G12, G14 and T7. X3 asks what life is and builds on E10, T8 and F10. X4 joins the health of people, animals and places, and borders H18, L10 and B7. X5 treats the living planet as one system and builds on L12, L14 and L15. X6 treats the governance of biology and sits beside F11. X7 joins the brain, the body and immunity, after N4, H7 and B11. X8 treats gene drives as a question of population genetics, rules and public choice, after E8, G21 and L10. X9 treats electric signals outside the nervous system, after D6, D8 and N4. X10 asks what artificial intelligence does in the practice of biology, after G14, M11 and F20. X11 gathers the open problems of all shelves. No volume on this shelf holds a method for work with a pathogen, a toxin or an engineered organism: such topics appear as ideas, history, evidence and policy, and every lab that touches them is a data lab or a reading lab.

## Summary

| Code | Title | Level | Year | Pages | Milestone |
| --- | --- | --- | --- | --- | --- |
| X1 | Astrobiology | research |  | 380 | Grade one claim of life beyond Earth on a written scale |
| X2 | The Virtual Cell | research |  | 380 | Run a model of cells against a linear baseline on held-out data |
| X3 | What Is Life? | research |  | 340 | Test one definition of life on ten cases, then improve it |
| X4 | One Health | research |  | 360 | Map one disease across animals, people and places, and judge a policy |
| X5 | The Living Planet | research |  | 380 | Build a carbon budget for one year from open data |
| X6 | Biosecurity and the Governance of Biology | research |  | 340 | Write a committee briefing on one governance question |
| X7 | Brain, Body and Immunity | research |  | 370 | Grade the evidence for one neuroimmune claim in people |
| X8 | Gene Drives and Engineered Wild Populations | research |  | 350 | Model a proposed release, then write the consent process it needs |
| X9 | Bioelectricity | research |  | 340 | Write the causal chain of one bioelectric result and test its weakest step |
| X10 | AI and the Practice of Biology | research |  | 370 | Test one model claim against a baseline and check for leakage |
| X11 | Open Problems in Biology | research |  | 340 | Take one open problem to a result, including a negative one |

Totals: 11 volumes, 3,950 pages. Research: 11 volumes, 3,950 pages.

## Research

### X1 Astrobiology

```yaml
code: X1
title: Astrobiology
slug: astrobiology
shelf: X
level: research
prereqs: [E10]
math3: []
physics3: [physics3:A9]
pages: 380
fields: ["Evolutionary Biology", "Microbiology", "Biochemistry"]
status: planned
state: 2026-12
```

**Why read it.** In April 2025 a team reported a sign of dimethyl sulfide, a gas that on Earth comes mostly from marine life, in the air of the planet K2-18b. Within months other teams found the sign weak. In September 2025 the Perseverance team reported a "potential biosignature" in Mars mudstone. In December 2026 no one has found life outside Earth. This volume teaches how to judge such a claim.

**Milestone.** Take one published claim of a biosignature, list each step from raw data to claim, grade each step on a published scale of confidence, and name the observation that would change the claim most.

**Chapters.** 1 What counts as a sign of life? A feature that life makes often and other chemistry rarely; the confidence scale of 2021. 2 Where are the limits of life on Earth? The limits from B8, as a map of places that could hold life. 3 What makes a place habitable? Water, energy and the elements of life; habitable is not inhabited. 4 What is the oldest trace of life on Earth? Isotopes, microfossils and stromatolites, and why the oldest claims are disputed. 5 Mars: what did Viking, Curiosity and Perseverance find? Ambiguous tests of 1976, changing methane, and the mudstone of 2025. 6 Oceans under ice: what can Europa and Enceladus offer? Plumes, salts and hydrogen, and missions that look for conditions, not life. 7 What do meteorites and returned samples show? ALH84001 in 1996 as a lesson, and asteroid Bennu. 8 How is a gas found in a planet's air? Spectra, models, sigma and the cost of many tries, with K2-18b as the full case. 9 When does a planet make oxygen without life? False positives, and gases that only make sense together. 10 What did arsenic life teach? The paper of 2011, the failed repeats, and the retraction of July 2025. 11 Why do rules protect Mars from Earth and Earth from Mars? The Outer Space Treaty of 1967. 12 What is open? Signs of life that do not assume our chemistry, and how to avoid seeing what one hopes to see.

**Pictures.** The spotted Jezero mudstone from NASA with a scale bar. The K2-18b spectrum with two model fits over the same points. The Cassini image of the Enceladus plume. The confidence scale as a staircase with three real claims on it. A habitable zone for the Sun and for a small red star.

**Labs.** At home: grow baker's yeast in sugar water with rising amounts of table salt and measure the gas, to find a limit of life in a kitchen. Data labs: Perseverance images from the NASA Planetary Data System; public JWST spectra from the MAST archive, fitted with and without the disputed gas; the NASA Exoplanet Archive, to count planets in a habitable zone.

**Simulations.** `false-alarm`: many independent searches; check: one search reaches 3 sigma by chance with probability 0.00135, and at least one of 20 with probability 1 - 0.99865^20, about 0.027. `posterior`: Bayes' rule for a claim of life; check: a prior of 1 percent and evidence 10 times more likely with life give 0.1/1.09, about 9.2 percent. `zone`: starlight on a planet; check: the distance with Earth's light is the square root of the star's brightness in solar units, so 0.05 AU for 0.0025 of the Sun.

**Recent research.** Madhusudhan and colleagues (2025) reported the K2-18b gas at about 3 sigma; preprints by Stevenson and colleagues and by Hu and colleagues (2025) found that most fits do not need it, while methane and carbon dioxide are clear. Hurowitz and colleagues (Nature, 2025) described organic carbon with iron phosphate and iron sulfide in Jezero mudstone. Bennu samples held many amino acids. Open: whether the gas is real, and how Jezero rocks can be tested without samples on Earth.

**Sources.** Charles Cockell, *Astrobiology: Understanding Life in the Universe*, second edition (Wiley, 2020). Kevin Hand, *Alien Oceans* (Princeton, 2020). James Green and colleagues, "Call for a framework for reporting evidence for life beyond Earth", Nature (2021).

**Lean.** Little support, because a sign of life is a question of chemistry and context. Lean can prove what the volume uses: the chance of at least one false alarm in n independent tests is 1 - (1 - p)^n, and Bayes' rule.

**Links.** Needs E10 and physics3:A9. Limits of life are in B8, life without water in A15, LUCA in E10, and the meaning of "alive" in X3. Opens X11.

### X2 The Virtual Cell

```yaml
code: X2
title: The Virtual Cell
slug: the-virtual-cell
shelf: X
level: research
prereqs: [G12, G14, T7]
math3: []
physics3: []
pages: 380
fields: ["Systems Biology", "Genomics", "Bioinformatics"]
status: planned
state: 2026-12
```

**Why read it.** In 2024 a group proposed a "virtual cell": a model, trained on millions of measured cells, that predicts what a cell does when a gene is switched off. In 2025 a test of seven deep models found none better than a simple linear model, and in 2026 the best entry of an open contest scored 0.44 out of 1, by the organiser's own report. Meanwhile a model built from chemistry and physics followed a minimal cell through its whole cycle. This volume asks how to test such a model fairly.

**Milestone.** Run one published model of gene perturbation and a linear baseline on held-out open data, and report which wins, by how much, and where both fail.

**Chapters.** 1 What should a virtual cell predict? States, responses and time, and the test that decides. 2 What did the first whole-cell model of 2012 build? Twenty-eight parts for *Mycoplasma genitalium*. 3 Can a model follow a cell from birth to division? The 2026 model of JCVI-syn3A, its numbers and gaps. 4 How do pooled screens with single-cell reads work? Perturb-seq to the 22 million T cells of 2026. 5 What can a snapshot of many cells tell? Cell atlases, and the limits of snapshot data from D11. 6 What do foundation models of cells learn? Genes as tokens, and what the training sees. 7 Why does a linear model so often win? Leakage from F15, and metrics that reward a dull answer. 8 How much of a cell's state can be predicted at all? Intrinsic and extrinsic noise from T7, and the floor it sets. 9 When does a model of reactions beat a model of data? Flux balance, kinetic models and hybrids. 10 How do fair contests work? CASP as a model, and the Virtual Cell Challenge as a young copy. 11 What is open? Transfer to new cell types, causal claims from data not made for them, and what a cell type is.

**Pictures.** The 28 parts of the 2012 model with the flows between them. The modelled syn3A cell at four times in its cycle, from the open code. Deep models against the linear baseline, redrawn from the 2025 data. Error against the number of training cells. A pooled screen in three panels: guides, cells, reads.

**Labs.** At home: time the rise of bread dough at two temperatures and test whether a growth model predicts a third. Data labs: the CELLxGENE Census, to compare cell types; a published genome-wide Perturb-seq set, after a licence check, to fit a linear baseline on held-out genes; a kinetic model from BioModels; the public syn3A code for one cycle. A reproduction: repeat the main 2025 comparison on one data set.

**Simulations.** `mean-baseline`: predict every test value by one constant; check: the mean squared error is the variance of the test values plus the squared gap between the constant and their mean. `burst`: a gene made one molecule at a time; check: with Poisson numbers the squared coefficient of variation is 1 over the mean, so 0.1 at a mean of 100. `flux`: three reactions in a line; check: uptake at most 10 and a next step at most 6 give a best growth flux of 6.

**Recent research.** Bunne and colleagues (Cell, 2024) set out the programme. Ahlmann-Eltze, Huber and Anders (Nature Methods, 2025) found no deep model better than linear baselines. Adduri and colleagues (Cell, 2026) described the State model. Thornburg and colleagues (Cell, 2026) modelled the full syn3A cycle with public code. Zhu and colleagues (Cell, 2026) reported a genome-scale screen in human CD4 T cells. Open: whether any model beats baselines across cell types and labs.

**Sources.** Uri Alon, *An Introduction to Systems Biology*, second edition (CRC Press, 2019). Ron Milo and Rob Phillips, *Cell Biology by the Numbers* (Garland, 2016). Bernhard Palsson, *Systems Biology* (Cambridge, 2015). Charlotte Bunne and colleagues, "How to build the virtual cell with artificial intelligence", Cell (2024).

**Lean.** The best value of a linear program lies at a corner of its feasible set, the basis of flux balance (Th103 to Th106). Totals kept by a reaction network stay constant (Th61). The split of squared error into variance and bias is exact. Lean does not say whether a model of a cell is right.

**Links.** Needs G12, G14 and T7. The cell type is in D11, leakage in F15, replications in F20, structure prediction in M10, and the minimal genome in T8. Opens X11.

### X3 What Is Life?

```yaml
code: X3
title: What Is Life?
slug: what-is-life
shelf: X
level: research
prereqs: [E10, T8, F10]
math3: []
physics3: []
pages: 340
fields: ["Evolutionary Biology", "Synthetic Biology", "Scientific Communication and Education"]
status: planned
state: 2026-12
```

**Why read it.** In 2016 a team made a bacterium with 473 genes, and for 149 of them nobody knew the function. In 2026 a preprint described a cell-like bag with a genome of about 90,000 base pairs that copied parts of itself, yet needed ribosomes from another cell; its authors did not call it alive. Giant viruses carry more genes than some bacteria, and a dry seed does nothing for a hundred years and then grows. This volume tests the main definitions of life against real cases and asks whether biology needs one at all.

**Milestone.** Choose one published definition of life, apply it to ten cases, show where it fails, and write a better working definition for one stated purpose, such as a search on Mars.

**Chapters.** 1 Can life be defined? Lists of traits, Schrödinger's question of 1944, and the working definition used by NASA. 2 Metabolism first or genes first? The chemoton of Gánti, self-making systems, and the RNA world from E10. 3 Is evolution the mark of life? Heredity with variation, and the error threshold from E10. 4 How small can a cell be? JCVI-syn3.0 and its genes of unknown function. 5 Can a cell be built from parts? Cell-free systems, vesicles, and the 2026 preprint that still needs ribosomes from outside. 6 Are viruses alive? Giant viruses, viruses of viruses, and cells that lean on a host. 7 What is a dormant seed, spore or dry tardigrade? Life that stops, from A15. 8 What is one living thing? Colonies, lichens and individuality from E19. 9 How fixed is the genetic code? Recoded *Escherichia coli* with 61 and then 57 codons. 10 Should some life not be made? The public debate on mirror life, the published call of December 2024 not to create mirror bacteria, and the United Nations brief of 2026. 11 Is life energy, information or history? Thermodynamic views, and the disputed claims of assembly theory. 12 What is open? A cell that makes its own ribosomes, the 149 unknown genes, and whether "alive" is a yes or a scale.

**Pictures.** A table of twelve entities, from a bacterium and a virus to fire, a crystal, a prion, a dry tardigrade and a mule, against four definitions, with ticks and question marks. A pie of the 473 genes of syn3.0 by function, with the unknown slice marked. A giant virus beside a small bacterium at one scale. The chemoton as three linked cycles. A left and a right hand beside a left and a right amino acid.

**Labs.** At home: put dry baker's yeast in cold water, warm water and warm sugar water, and measure the gas, to test when dry yeast is "alive"; score ten things against three definitions with friends and compare. Data labs: the gene lists of syn3.0, *Mycoplasma genitalium* and *E. coli* from GenBank and UniProt, to count genes of unknown function.

**Simulations.** `transposon`: random insertions in a small genome; check: with 5,000 insertions in 531,000 base pairs, the chance that a gene of 1,000 base pairs gets none is about e^-9.4. `chemoton`: a self-copying set that loses part of its contents each cycle; check: if it doubles and then loses a fraction d, it grows only when d < 0.5. `vesicle`: a sphere that grows and splits; check: two daughters, each with half the volume, need together about 1.26 times the surface of the parent.

**Recent research.** Hutchison and colleagues (Science, 2016) made syn3.0. Robertson and colleagues (Science, 2025) made *E. coli* with 57 codons. A preprint of July 2026 by Gaut, Adamala, Engelhart and colleagues described the vesicle with its 90 kb genome. Adamala and co-authors (Science, December 2024) called for no creation of mirror bacteria; no binding rule exists. Open: the function of the unknown genes, and a cell that makes its own ribosomes.

**Sources.** Erwin Schrödinger, *What Is Life?* (Cambridge, 1944). Tibor Gánti, *The Principles of Life* (Oxford, 2003). Addy Pross, *What Is Life? How Chemistry Becomes Biology* (Oxford, 2012). Carl Zimmer, *Life's Edge* (Dutton, 2021).

**Lean.** Little support, because "alive" is a word chosen for a purpose. Lean can prove the arithmetic here: surface and volume of spheres (Th100), the Poisson chance of zero events, and the condition 2(1 - d) > 1. Whether a virus is alive is not a theorem.

**Links.** Needs E10, T8 and F10. Chirality is in F3, the limits of life in B8, levels of individuality in E19, and biosafety as policy in F11 and X6. Opens X11.

### X4 One Health

```yaml
code: X4
title: One Health
slug: one-health
shelf: X
level: research
prereqs: [H18, L10]
math3: []
physics3: []
pages: 360
fields: ["Epidemiology", "Microbiology", "Ecology"]
status: planned
state: 2026-12
```

**Why read it.** In March 2024 influenza A(H5N1) was found in dairy cows in the United States. By November 2026, 76 people there had been infected, most after work with poultry or cows, and 3 had died; there was no lasting spread from person to person. In 2021 bacteria that resist antibiotics caused about 1.14 million deaths, and drugs given to farm animals are part of that story. Neither problem fits inside human medicine, veterinary medicine or ecology alone. This volume teaches the One Health approach and where it is only a slogan.

**Milestone.** Take one disease that moves between animals, people and places, draw its routes from published data, and judge one real policy against it: what it changed, at what cost, and for whom.

**Chapters.** 1 What is One Health? From "one medicine" of the 1960s to the definition of 2022, and the test of whether a project is One Health in practice. 2 Where do new human diseases come from? The share that comes from animals, with reservoir and spillover from L10. 3 How did influenza A(H5N1) reach cows and people? Birds, farms and workers from 2020 to 2026, told from public reports of surveillance. 4 How do farms, hospitals and rivers share resistance? Use of drugs in animals, and the mechanisms from B7. 5 How do insects carry disease into new places? Dengue, *Aedes* mosquitoes, the *Wolbachia* trial in Yogyakarta, and *Anopheles stephensi* in African cities. 6 What can sewage tell? Surveillance of wastewater, and its limits. 7 Can a disease be ended at its animal source? Rabies and dog vaccination. 8 Does a rich ecosystem protect people? The dilution effect and the dispute from L10. 9 What did rinderpest teach? The second disease ever eradicated, in 2011. 10 Who acts? The International Health Regulations and their 2024 changes, the Pandemic Agreement of May 2025, and the four agencies of the Quadripartite. 11 What is open? Prediction of spillover, surveillance where money is short, and conflicts between farm income and health.

**Pictures.** A map of herds with A(H5N1) by state and month, from public data. Three overlapping circles for people, animals and places, with real cases in them. A chart of deaths linked to resistant bacteria by region, from the 2024 study. A map of the spread of *An. stephensi*. A wastewater curve beside reported cases in one city.

**Labs.** At home: count mosquito larvae in five water containers on your own land each week, then empty them. Data labs: livestock detections of A(H5N1) from the United States Department of Agriculture; wastewater data from the CDC; deaths and use of antibiotics from Our World in Data; the International Health Regulations as a reading lab. No lab handles a sample from an animal or a person.

**Simulations.** `spillover`: many contacts, each with a small chance; check: with chance 0.001 per contact, 1,000 contacts give at least one spillover with probability 1 - 0.999^1000, about 0.63. `herd`: vaccination of a host population; check: with a basic reproduction number of 3, at least 1 - 1/3, about 67 percent, must be immune. `resist`: a resistant share under steady drug use; check: a share of 1 percent with 10 percent more offspring per generation passes 50 percent after about 48 generations.

**Recent research.** Garg and colleagues (NEJM, 2025) found that 45 of 46 people infected with A(H5N1) in the United States had contact with poultry or dairy cows. The global study of resistance (Lancet, 2024) gave 1.14 million attributable deaths for 2021. Utarini and colleagues (NEJM, 2021) found 77 percent fewer dengue cases where mosquitoes carried *Wolbachia*. Dennis and colleagues (2026) traced *An. stephensi* in Africa with 645 genomes. Open: whether A(H5N1) stays in cattle, and which farm rules cut resistance most.

**Sources.** Jakob Zinsstag and colleagues (editors), *One Health: The Theory and Practice of Integrated Health Approaches*, second edition (CABI, 2020). David Quammen, *Spillover* (Norton, 2012). One Health High-Level Expert Panel, "One Health: a new definition for a sustainable and healthy future", PLoS Pathogens (2022).

**Lean.** The fraction for herd immunity is 1 - 1/R0 (Th77). A Ross and Macdonald model grows only when its R0 exceeds 1 (Th78). The SIR model keeps its total (Th73, Th74). Whether a policy is fair is not a theorem.

**Links.** Needs H18 and L10. Reservoir, spillover and dilution are in L10, resistance in B7, epidemic theory in H9, vaccines in H16, virus evolution in B12, and ethics in F11. Opens X11. This volume is not medical advice.

### X5 The Living Planet

```yaml
code: X5
title: The Living Planet
slug: the-living-planet
shelf: X
level: research
prereqs: [L12, L14, L15]
math3: []
physics3: []
pages: 380
fields: ["Ecology", "Plant Biology", "Microbiology"]
status: planned
state: 2026-12
```

**Why read it.** All life on Earth holds about 550 billion tonnes of carbon, and plants hold more than 80 percent of it. Around 2020 the mass of things made by people passed the mass of all living things. From 2016 to 2025 land and sea took up about half of the carbon dioxide that people released. A headline says that 73 percent of wild animals are gone since 1970, which is not what the index measures. This volume treats life as one system with the planet: how much there is, what it does to air and sea, and where the numbers are weak.

**Milestone.** Build a carbon budget for one year from open data, with the share taken by land and sea and its uncertainty, and explain one disagreement between two published estimates.

**Chapters.** 1 How much life is on Earth? The biomass census of 2018, and why wet mass, dry mass and carbon must never be mixed. 2 Where is it? Plants, bacteria in deep rock and soil, and the sea where small mass turns over fast. 3 How many species are there? About 2.2 million named, the estimate of 8.7 million eukaryotes, and the wide range for microbes. 4 How much does life fix each year? Net primary production on land and in the sea. 5 Where does our carbon dioxide go? The sinks in the Global Carbon Budget, and the 2026 dispute about the ocean. 6 How did life change the air? The rise of oxygen, and fixed nitrogen today. 7 How is the state of life measured? The Living Planet Index from L13, and the IUCN Red List. 8 Can the biosphere tip? The Amazon, coral reefs and permafrost, with early warning signs from L15. 9 Who weighs what? Livestock, people and wild mammals. 10 Does life keep Earth fit for life? Gaia, Daisyworld and the case against them. 11 How is life seen from space? Greenness, the glow of photosynthesis, and ocean colour. 12 What is open? The sinks, and the number of microbial species.

**Pictures.** The biomass census as blocks of area proportional to carbon. The Mauna Loa curve with its yearly wave. A satellite map of production on land and in the sea. The Living Planet Index beside the toy case of two populations. Human-made mass and living mass on one time axis.

**Labs.** At home: weigh fresh grass, dry it in a warm oven and weigh again, then estimate carbon as about half of dry mass. Data labs: the Global Carbon Budget files; the Mauna Loa record from NOAA; greenness maps from NASA Earth Observations; species counts from the Catalogue of Life; a Living Planet Index method on a few populations, after a licence check.

**Simulations.** `index`: a geometric mean of trends; check: populations that go from 100 to 1 and from 1,000 to 1,100 give an index of about 0.105, a fall of about 90 percent, while the total rises. `airborne`: one box of air; check: 40 billion tonnes of carbon dioxide with 49 percent taken by sinks adds about 2.6 ppm at 7.8 billion tonnes per ppm. `fold`: a state that can tip; check: dx/dt = c + x - x^3 has three equilibria only while c lies between -0.385 and 0.385.

**Recent research.** Bar-On, Phillips and Milo (PNAS, 2018) made the biomass census. Elhacham and colleagues (Nature, 2020) dated the crossing of human-made mass. The Global Carbon Budget 2026 gave 49 percent uptake by land and sea for 2016 to 2025. Morgan and colleagues (2026) found a faster growth of the ocean sink from oxygen data. Leung and colleagues (Nature, 2020) showed that a few populations drive the index. Open: the future of the sinks, and how near the Amazon is to tipping.

**Sources.** Vaclav Smil, *Harvesting the Biosphere* (MIT Press, 2013). Toby Tyrrell, *On Gaia* (Princeton, 2013). William Schlesinger and Emily Bernhardt, *Biogeochemistry: An Analysis of Global Change*, fourth edition (Academic Press, 2020).

**Lean.** The geometric mean never exceeds the arithmetic mean, which is why the index and the total can disagree. The count of equilibria of the cubic fold follows from its discriminant. Lean does not say how much carbon the sea will take.

**Links.** Needs L12, L14 and L15. The Living Planet Index and extinction rates are in L13, the biological pump in L14, tipping points in L15, detection and attribution in L12, soils in L11, and scaling in L18. Opens X11.

### X6 Biosecurity and the Governance of Biology

```yaml
code: X6
title: Biosecurity and the Governance of Biology
slug: biosecurity-and-the-governance-of-biology
shelf: X
level: research
prereqs: [H18, T8]
math3: []
physics3: []
pages: 340
fields: ["Scientific Communication and Education", "Microbiology", "Epidemiology"]
status: planned
state: 2026-12
```

**Why read it.** In 1975 about 140 people met at Asilomar in California and agreed to limit their own work with recombinant DNA until rules existed. In 1972 states signed a treaty that bans disease as a weapon, and it still has no way to check that anyone obeys. In July 2026 the United States published a policy that judges research by the outcome it could produce, not by the organism it uses. This volume is about rules, history, ethics and public choice. It holds no method and no gap in any control.

**Milestone.** Take one real governance question and write a briefing for a committee: the decision, who decides, the evidence with its uncertainty, who gains and who carries the risk, the law in two countries, and what evidence would change your mind.

**Chapters.** 1 What is biosecurity, and how does it differ from biosafety? Accident against intent, and the words used in law. 2 Where did self-governance begin? The moratorium of 1974, Asilomar in 1975, and what that meeting left out. 3 Can a ban on biological weapons be checked? The Convention of 1972, the failed verification protocol of 2001, and the review conferences. 4 What did past accidents teach? Sverdlovsk in 1979, told as history. 5 Who reviews research that could be misused? The Fink report of 2004, and how a review body works. 6 What happened when two papers were held back in 2011 to 2012? The public debate on both sides and the decision to publish. 7 What do the rules of today say? The pause of 2014, the order of May 2025, and the policy of July 2026 with its list of outcomes. 8 Who else makes rules? The WHO framework of 2022, European directives, national rules, and the Cartagena Protocol. 9 Why is synthesis of DNA screened? The reason screening exists, and why this handbook never says where it is weak. 10 What should not be built at all? Mirror life: the call of December 2024 and the brief of 2026. 11 Who may publish what? Journals, preprints and the duty to let others check. 12 How do people decide, and what is open? Citizen panels, and the voices that are missing.

**Pictures.** A time line from 1972 to 2027 with treaties, reports, accidents and policies on two rows. The parties to the Biological Weapons Convention on a world map. The outcomes of the 2026 policy as a decision tree, with no example agent. A photograph of the Asilomar meeting. A flow chart of one proposal through review.

**Labs.** Reading labs only. Read the Biological Weapons Convention and list what it bans and what it does not. Data labs: the United Nations treaty database; the WHO pages on the Pandemic Agreement; open survey data on trust. No lab here touches an organism, a sample or a sequence.

**Simulations.** `verify`: random inspections of sites, some of which break a rule; check: with 100 sites, 5 in breach and 10 inspections, the chance to find at least one is 1 - C(95,10)/C(100,10), about 0.42. `commons`: actors who each gain from one unit of risk; check: with gain g and shared harm h, every actor adds risk while g > h/n, and all lose when g < h.

**Recent research.** Policy, not experiment, is the material here, each with its date: the WHO framework (2022); the call against mirror bacteria in Science (December 2024); the United States executive order of 5 May 2025; the national measure on screening of nucleic acid synthesis of 5 November 2025; the United States policy for high-risk life sciences research of 28 July 2026, in force 16 January 2027; and the United Nations advisory brief of 2026, which judged mirror life not to exist.

**Sources.** National Research Council, *Biotechnology Research in an Age of Terrorism* (National Academies Press, 2004), free. World Health Organization, *Global guidance framework for the responsible use of the life sciences* (2022), free. Jonathan Tucker (editor), *Innovation, Dual Use, and Security* (MIT Press, 2012).

**Lean.** Little support, because these are questions of law and value. Lean can prove the inspection arithmetic, which is a hypergeometric probability, and the condition under which shared harm makes every actor worse off.

**Links.** Needs H18 and T8. Biosafety and misuse as history are in F11, gene drives in X8, mirror life in X3, and artificial intelligence in X10. The authors answer the five policy questions of 41-experiments.md for every chapter, and a named reader checks the volume before release.

### X7 Brain, Body and Immunity

```yaml
code: X7
title: Brain, Body and Immunity
slug: brain-body-and-immunity
shelf: X
level: research
prereqs: [N4, H7, B11]
math3: []
physics3: []
pages: 370
fields: ["Neuroscience", "Immunology", "Physiology"]
status: planned
state: 2026-12
```

**Why read it.** For decades the brain was called "immune privileged", a place the immune system leaves alone. Today we know that nerves slow inflammation in the spleen, that immune cells of the brain prune synapses, and that the brain has lymphatic vessels in its coverings. In 2022 a study of 10 million soldiers linked multiple sclerosis to an earlier infection with Epstein-Barr virus. In 2025 a natural experiment in Wales found about 20 percent fewer new diagnoses of dementia in people who could get a shingles vaccine. This volume follows the signals between nerves and immune cells, and asks which claims rest on causes and which on links.

**Milestone.** Take one claim that links the nervous and immune systems in people, grade its evidence from cells, animals, links in people and trials, and design the study that would test the weakest step.

**Chapters.** 1 Why would the brain talk to immune cells? Two systems that sense the world, and the slow end of "immune privilege". 2 Why do we feel ill? Fever, sleep and loss of appetite, with signals that reach the brain from the blood. 3 Can a nerve calm inflammation? The reflex through the vagus nerve and the spleen, and the trials of nerve stimulation. 4 Do immune cells build the brain? Microglia, tags on synapses, and pruning in development. 5 How does the brain drain? Lymphatic vessels found in 2015, and the dispute about clearance in sleep. 6 How does stress change immunity? Cortisol and the hormone axes from A7. 7 Does the gut talk to the brain? Nerves, microbes and their small molecules; strong data in mice, weak causal data in people. 8 Can an infection cause a brain disease years later? Epstein-Barr virus and multiple sclerosis, and the shingles vaccine and dementia as a natural experiment. 9 What happens when immunity attacks the brain? Autoimmune encephalitis, and therapy that removes B cells. 10 Does pain shape inflammation? Pain neurons that release signals into tissue, from N16. 11 Is depression an inflammatory disease? What the data show, and why the serotonin story weakened. 12 What is open? Causes in people, and which signals matter at normal levels.

**Pictures.** The vagus nerve from the brainstem to the spleen with the cells of the reflex. Microglia around a neuron from an open image archive. The lymphatic vessels in the coverings of a mouse brain. The Wales result as dementia diagnoses against date of birth, with the jump at the cut-off. A fever curve with the phases of sickness behaviour.

**Labs.** At home: measure your pulse while you breathe normally and while you breathe slowly, and compare across friends. Data labs: microglia in the CELLxGENE Census; brain expression of immune genes in the Human Protein Atlas; a regression discontinuity on simulated data matched to the published Wales figure. No lab uses health records of a person.

**Simulations.** `reflex`: a signal molecule made at rate p and removed at rate k, with a nerve that adds removal g; check: the steady level is p/(k + g), so p = 10, k = 1 and g = 1 halve it from 10 to 5. `fever`: rates of reactions with temperature; check: with Q10 = 2, a rise of 2 °C speeds a reaction by 2^0.2, about 15 percent. `cutoff`: a regression discontinuity; check: with no noise and equal slopes, a local linear fit returns the jump exactly.

**Recent research.** Bjornevik and colleagues (Science, 2022) linked Epstein-Barr virus to multiple sclerosis in a cohort of 10 million. Eyting and colleagues (Nature, 2025) used the date-of-birth cut-off for the shingles vaccine in Wales. Müller and colleagues (NEJM, 2024) treated autoimmune disease with CAR T cells against B cells. Miao and colleagues (Nature Neuroscience, 2024) and Hauglund and colleagues (Cell, 2025) disagree about clearance in sleep. Open: whether the vaccine effect is caused by less virus.

**Sources.** Daniel Davis, *The Beautiful Cure* (Bodley Head, 2018). Edward Bullmore, *The Inflamed Mind* (Short Books, 2018). Kevin Tracey, "The inflammatory reflex", Nature (2002).

**Lean.** Little support, because these are questions of measurement. Lean can prove the steady state of a linear feedback, the Q10 rule as an exponential, and that a jump at a cut-off equals the effect when both curves are continuous.

**Links.** Needs N4, H7 and B11. Innate and adaptive immunity are in H1, hormone axes in A7, sleep in N12, pain in N16, mental illness in N15, autoimmunity in H15, and natural experiments in F20. Opens X11. This volume is not medical advice.

### X8 Gene Drives and Engineered Wild Populations

```yaml
code: X8
title: Gene Drives and Engineered Wild Populations
slug: gene-drives-and-engineered-wild-populations
shelf: X
level: research
prereqs: [E8, G21, L10]
math3: []
physics3: []
pages: 350
fields: ["Genetics", "Ecology", "Scientific Communication and Education"]
status: planned
state: 2026-12
```

**Why read it.** Malaria caused about 634,000 deaths in 2024, most of them children. A gene drive is an inherited element that is passed to more than half of the offspring, so it can spread through a wild population even when it lowers fitness. It is therefore both a hope against malaria and a decision that no single laboratory should make. Up to December 2026 no drive has been released into the wild. This volume treats drives as population genetics, rules, ethics and public choice.

**Milestone.** Model one proposed release with published parameters, report what the model cannot say, then write the consent process it would need, naming who decides in each country affected.

**Chapters.** 1 What is a gene drive? Inheritance above one half, natural drives such as *Medea*, and the general arithmetic. 2 How fast would a drive spread? Conversion rate, fitness cost, the threshold above which spread stops, and the time to fixation. 3 Why does resistance arise? Changes at the target site that block conversion. 4 What kinds are proposed? Drives without limit, drives that need a partner strain, and self-limiting elements, as concepts and not as designs. 5 What has been shown in contained work? Cage studies, and the 2025 report from Tanzania. 6 What is released already? Sterile insects since the 1950s, and *Wolbachia*. 7 What could happen to an ecosystem? Loss of a species in a food web, from L15, and invasion waves from L7. 8 Who decides? The Cartagena Protocol, national authorities, and Burkina Faso in 2025. 9 Whose consent is needed? Village, district, nation, and the neighbours who share the insects but not the decision. 10 How is a release watched and stopped? Monitoring plans, and why reversal may not work. 11 How far may people change the wild? De-extinction, the dire wolf claim of 2025, and the three questions from L19. 12 How is this debated in public, and what is open?

**Pictures.** Mendelian inheritance beside drive inheritance as two squares. The drive's frequency over generations for three conversion rates. The threshold frequency against fitness cost. A map of countries that share one mosquito population, with the decision bodies named. A time line of releases of modified or sterile insects from 1955 to 2026.

**Labs.** At home: a card or dice game for inheritance with and without drive, over ten generations. Data labs: mosquito records from GBIF, to map the range a decision would cover; malaria cases and deaths from the WHO World Malaria Report; the Cartagena Protocol register of decisions, as a reading lab. No lab here builds, handles or designs any construct or organism.

**Simulations.** `drive`: frequency of an allele with conversion rate c and fitness cost s; check: with c = 0.95 and s = 0, a start at 1 percent passes 99 percent in about 12 generations. `threshold`: a drive that needs a minimum frequency; check: an element with conversion 0 and fitness cost s spreads only above a frequency fixed by s, and never from one copy. `suppress`: a population pushed down by a drive; check: growth of 1.1 per generation collapses only when reproduction falls by more than 9 percent.

**Recent research.** Habtewold and colleagues (Nature, December 2025) reported contained laboratory mosquitoes in Tanzania that blocked malaria parasites from local patients, with a design that needs a second strain to spread. Target Malaria work in Burkina Faso was stopped in August 2025. The World Malaria Report 2025 gave about 287 million cases and 634,000 deaths, with funding down from US$3.98 billion to US$3.55 billion. A search of the literature and of regulators found no field release up to December 2026; absence of a record is not proof.

**Sources.** National Academies, *Gene Drives on the Horizon* (National Academies Press, 2016), free. World Health Organization, *Guidance framework for testing genetically modified mosquitoes*, second edition (2021), free. Austin Burt and Robert Trivers, *Genes in Conflict* (Harvard, 2006).

**Lean.** A drive's recursion can be written exactly, and its fixed points and their stability are provable (Th72). A threshold drive has an unstable interior fixed point, so it cannot spread from one copy (Th64). Lean does not say whether a release is right.

**Links.** Needs E8, G21 and L10. Invasion waves are in L7, food webs in L15, de-extinction in L19, modified insects in A11 and A16, and the wider rules in X6. Opens X11. The authors answer the five policy questions of 41-experiments.md for every chapter, and a named reader checks the volume before release.

### X9 Bioelectricity

```yaml
code: X9
title: Bioelectricity
slug: bioelectricity
shelf: X
level: research
prereqs: [D6, D8, N4]
math3: []
physics3: []
pages: 340
fields: ["Developmental Biology", "Biophysics", "Cell Biology"]
status: planned
state: 2026-12
```

**Why read it.** Every cell holds a voltage across its membrane, not only nerve and muscle cells. In frog embryos a patch of cells with a changed voltage can grow an eye in the gut. A planarian worm can be made to grow two heads by a drug that opens gap junctions, and that shape can return after later cuts without a change in its DNA. Such results come from a few labs and are disputed in others. This volume teaches the physics of membrane voltage, the evidence that it carries information about shape, and the limits of that evidence.

**Milestone.** Take one published bioelectric result on shape, write its causal chain from ion flow to gene expression to anatomy, name the step with the least direct evidence, and design a measurement for it.

**Chapters.** 1 Where does a membrane voltage come from? Pumps, leaks, the Nernst and Goldman equations, from N4. 2 How is voltage measured outside neurons? Electrodes, voltage dyes, and what each method cannot see. 3 What did the old work on currents find? Wound currents, the frog skin, and the early ionic theory. 4 Do cells share state through gap junctions? Connexins and innexins, coupled patches, and what spreads. 5 Can voltage set a body axis? Left and right in the chick and frog embryo, and the H+/K+ pump. 6 Can voltage build an organ in the wrong place? The eye experiments, with what was shown and what was assumed. 7 How do wounds and regrowth use electric fields? Currents at a cut, galvanotaxis, and regeneration from D8. 8 Is there a memory of shape? The two-headed planarian, the claim of a stored pattern, and the tests that would support or refute it. 9 How do plants and fungi signal electrically? Action potentials in *Mimosa pudica* and the Venus flytrap. 10 Do voltages matter in cancer? Resting potential of tumour cells, and why correlation is not enough. 11 How does voltage link to patterns of chemicals? Turing systems from D6 with voltage as a second channel. 12 What is open? Whether voltage is an instruction or a readout.

**Pictures.** A cell with its pumps and leaks and the resulting voltage, with numbers. A frog embryo image with voltage-dye colours, from an open paper. A two-headed planarian beside a normal one. The wound current at a cut, drawn as loops. The Nernst potential against outside potassium on a log axis. A gap junction channel from a structure in the PDB.

**Labs.** At home: measure the voltage of a potato or lemon cell with a cheap meter, and show that it comes from the metals, not the fruit; time the closing and recovery of *Mimosa pudica* leaves. Data labs: ion channel genes across tissues in the Human Protein Atlas; voltage dye time series from the BioImage Archive, after a licence check.

**Simulations.** `nernst`: one ion at equilibrium; check: at 25 °C with 10 times more potassium inside than outside, the potential is -59.2 mV, and at 37 °C it is -61.5 mV. `ghk`: three ions together; check: with equal permeabilities the result lies between the single-ion potentials. `coupled`: two cells joined by a conductance; check: cells at -70 mV and -40 mV with equal membrane conductance settle at -55 mV. `turing-v`: a voltage field with a diffusing inhibitor; check: patterns appear only when the inhibitor diffuses faster than the activator.

**Recent research.** Work on voltage and shape comes mostly from a few laboratories, and single-lab results are named as such. Reviews by Levin and colleagues set out the claims; critics answer that voltage may follow rather than lead. Gap junction structures and better voltage dyes have improved measurement since 2020. Open: a direct test in which voltage alone changes anatomy, and whether a stored pattern exists outside the genome.

**Sources.** Richard Nuccitelli (editor), *Ionic Currents in Development* (Liss, 1986). Michael Levin, "Bioelectric signalling: reprogrammable circuits underlying embryogenesis, regeneration, and cancer", Cell (2021). Bertil Hille, *Ion Channels of Excitable Membranes*, third edition (Sinauer, 2001).

**Lean.** The Nernst equation follows from equal electrochemical potential (Th85). The Goldman equation gives a value between the single-ion potentials (Th86). Two coupled compartments reach a conductance-weighted mean, and the linear condition for a Turing pattern is provable (Th96). Lean does not say whether voltage stores a body plan.

**Links.** Needs D6, D8 and N4. Resting and action potentials are in N1, Turing patterns in D6, the blastema and positional memory in D8, morphogen gradients in D1, and plant signalling in P9. Opens X11.

### X10 AI and the Practice of Biology

```yaml
code: X10
title: AI and the Practice of Biology
slug: ai-and-the-practice-of-biology
shelf: X
level: research
prereqs: [G14, M11, F20]
math3: []
physics3: []
pages: 370
fields: ["Bioinformatics", "Scientific Communication and Education", "Systems Biology"]
status: planned
state: 2026-12
```

**Why read it.** In 2021 a program predicted protein structures well enough to change daily work in many laboratories. In 2026 a sequence model trained on 9 trillion bases was released with open weights, and another matched or beat earlier methods on 25 of 26 tests of gene regulation. In the same years a careful test found that deep models of gene knockdown did not beat linear baselines, and repeated cancer studies gave much smaller effects than the first reports. This volume is about the practice: what these tools do well, how to test them, and how a laboratory keeps its standards.

**Milestone.** Take one published claim made with a machine learning model, test it against a simple baseline on held-out data, check for leakage, and write what the model earns and what it only suggests.

**Chapters.** 1 What changed? From hand-made features to large models, and what stayed the same about evidence. 2 What is settled in structure prediction? Accuracy by class of protein, the confidence score, and where it is wrong, from M10. 3 What has protein design made and tested? Binders and enzymes that work in a tube, with turnover often lower than natural ones, from M11. 4 Do models of DNA sequence learn rules or statistics? Open-weight genome models and tests of regulation. 5 How is a fair test built? Held-out chromosomes, splits by family, baselines, and leakage from F15. 6 Can a model read a slide better than a person? Tests, shortcuts, and the rules for devices used on patients. 7 What can a language model do with the literature? Search, extraction and summary, with every claim traced to its source. 8 What does a self-driving laboratory do? Loops of design, build, test and learn, and the published cases. 9 Why do results shrink? The cancer replication project, publication bias, and scoring a replication, from F20. 10 Can a model tell a cause? Confounders, interventions, and why predicting well is not knowing why. 11 Who is responsible? Authorship, data licences, energy cost, and closed weights that nobody outside can check. 12 What should not be built, and what is open? Design of harmful molecules as a question of policy, from X6.

**Pictures.** A predicted structure coloured by confidence beside the measured structure. Deep models against linear baselines from the 2025 test. A split of data by chromosome and by protein family, drawn as two cuts through one set. The replication project as paired effect sizes with a line of equality. A self-driving laboratory as a loop of four stations.

**Labs.** At home: ask a chatbot for five references on one topic, check each one, and record how many exist as given. Data labs: AlphaFold DB with PDB entries, to compare confidence with measured accuracy; a public enzyme data set split by family and by random rows, to show how much the score changes; a public genome model's own test files, re-scored against a baseline that uses sequence composition only.

**Simulations.** `leak`: random rows against grouped split; check: with copies inside each group, a random split reports high accuracy for a model that only memorises, and a grouped split reports chance. `shrink`: published effects with a filter for significance; check: when the true effect is zero and only p < 0.05 results appear, every published effect is at least 1.96 standard errors from zero. `confound`: a hidden common cause; check: adjusting for a collider creates a link between two independent causes.

**Recent research.** Brixi and colleagues (Nature, 2026) released a genome model with open weights trained on about 9 trillion bases. Avsec and colleagues (Nature, 2026) reported AlphaGenome results on tests of regulation. Cheng and colleagues (Science, 2023) scored missense changes. Ahlmann-Eltze, Huber and Anders (Nature Methods, 2025) found linear baselines competitive. Errington and colleagues (2021) found smaller effects on replication. Open: whether sequence models learn mechanism.

**Sources.** Michael Lones, "How to avoid machine learning pitfalls", Patterns (2024). Christoph Molnar, *Interpretable Machine Learning*, second edition (2022), free. Kevin Murphy, *Probabilistic Machine Learning: An Introduction* (MIT Press, 2022).

**Lean.** Leakage can be stated exactly: if test rows share a group with training rows, the test no longer measures a new group. The expected size of a filtered effect is larger than the true one. The data processing inequality bounds what a model can recover (Th113).

**Links.** Needs G14, M11 and F20. Leakage and baselines are in F15, structure prediction in M10, slide images in H22, the virtual cell in X2, and governance in X6. Opens X11.

### X11 Open Problems in Biology

```yaml
code: X11
title: Open Problems in Biology
slug: open-problems-in-biology
shelf: X
level: research
prereqs: [X2, X3, X5]
math3: []
physics3: []
pages: 340
fields: ["Scientific Communication and Education", "Evolutionary Biology", "Systems Biology"]
status: planned
state: 2026-12
```

**Why read it.** A handbook that only teaches settled facts leaves a learner with no work to do. This volume is the list of what biology does not know in December 2026, written so that a reader can start on one item. Each problem gets the same four parts: what is known, what is claimed, which experiment or analysis would move it, and what a small group could do with open data. The list has about forty problems, drawn from every shelf. The volume is checked each December, and problems that close move to a short chapter of answered questions.

**Milestone.** Choose one problem from the list, write a two-page proposal with a testable prediction and a method, do the part of it that open data allow, and report the result, including a negative one.

**Chapters.** 1 How is a good open problem written? A question with a state, a disagreement, and a test; and why "we do not understand consciousness" is not yet a problem. 2 Molecules: what do we not know? Protein states in a cell, the function of most of the genome, and how enzymes reach their speed. 3 Cells: what is a cell type, and why can we not predict a cell? The score of 0.44 from X2, and the 149 unknown genes from X3. 4 Development: how does a body get its shape and size? Scaling, and the information in a gradient. 5 Brains: how does a connectome give behaviour? The fly wiring diagram, and which questions about consciousness can be tested. 6 Immunity and health: what causes ageing, and why does an infection act years later? From X7. 7 Microbes: when do microbes cause a disease rather than follow it? 8 Evolution: what was LUCA, how did eukaryotes arise, and when is evolution predictable? 9 Ecology: will the sinks hold, and where are the tipping points? From X5. 10 Life elsewhere and life as a category: how would we know, and what would count? From X1 and X3. 11 Method: which claims should be repeated first, and how do fields clean their record? 12 How does the list change? The rules for adding, closing and retiring a problem.

**Pictures.** A wall of forty cards, one per problem, coloured by shelf. One card in full, with its four parts. A time line of six problems that closed between 1950 and 2026, such as the structure of DNA and the cause of stomach ulcers. The replication record of one famous claim as a row of repeats. Retractions by year from an open database.

**Labs.** At home: pick one claim from a newspaper, find the paper behind it, and write the one experiment that would settle it. Data labs: the Retraction Watch database through Crossref, to count retractions in one field; the Crossref "updated-by" field for the reference list of one review, to find any retracted paper in it; one reproduction from the list, using open data named in the problem card.

**Simulations.** `ladder`: many weak studies on one true effect; check: with power 0.2, five studies find the effect with probability 1 - 0.8^5, about 0.67. `close`: problems closed per year at a steady rate; check: with 40 problems and 2 closed per year, half remain after about 14 years. `prior-shift`: a disputed claim updated twice; check: two independent pieces of evidence, each 3 times more likely under the claim, multiply the odds by 9.

**Recent research.** The sources are the papers named in the other X volumes, each with its date. Recent additions include the virtual cell score of 0.44 (2026), the connectome of the male fly central nervous system with about 166,700 neurons (Cell, 2026), the disagreement about clearance in sleep (2024 and 2025), and the retraction of the arsenic life paper (July 2025).

**Sources.** Stuart Firestein, *Ignorance: How It Drives Science* (Oxford, 2012). John Ioannidis, "Why most published research findings are false", PLoS Medicine (2005). Brian Nosek and colleagues, "Replicability, robustness, and reproducibility in psychological science", Annual Review of Psychology (2022).

**Lean.** Little support, because an open problem is not a statement with a proof. Lean can prove the arithmetic of evidence the volume uses: the chance that at least one of n studies finds a true effect, and the multiplication of odds by independent likelihood ratios.

**Links.** Needs X2, X3 and X5. Every shelf sends problems here, and each X volume ends with the problems it owns. Reproducibility is in F20, the philosophy in F10, and honest research practice in F16.

## Concept homes

| Concept | Home | Also used in |
| --- | --- | --- |
| Biosignature, and the ladder of confidence for a claim of life | X1 | F10, B8, E10 |
| Habitable zone and the limits of life in space | X1 | B8, L1 |
| The look-elsewhere effect in a search for life | X1 | F15, X11 |
| Whole-cell model, and what it must predict | X2 | C12, T7, G12 |
| Fair test of a model of cells: baselines and held-out data | X2 | F15, F20, X10 |
| Definitions of life tested against hard cases | X3 | F10, E10, B8 |
| Mirror life as a public debate with a call for restraint | X3 | X6, F11 |
| One Health as a method, not a slogan | X4 | H18, L10, B7 |
| Spillover, and the arithmetic of rare events | X4 | H18, L10 |
| Resistance to antibiotics across farms, people and water | X4 | B7, H18 |
| Planetary biomass budget, and mass units that must not be mixed | X5 | L14, L18, B1 |
| Land and ocean carbon sinks in a yearly budget | X5 | L12, L14 |
| What an index of populations measures, and what it does not | X5 | L13, F15 |
| Dual-use governance: self-rule, treaty and national rule | X6 | F11, H18, X8 |
| Screening of synthesis as a part of the system | X6 | T8, F11 |
| A briefing for a committee as a form of writing | X6 | F17, F11 |
| The neuroimmune reflex through the vagus nerve | X7 | A7, H1, N4 |
| Sickness behaviour as a programme, not a failure | X7 | A7, N12 |
| Infection early, disease years later | X7 | H15, H18 |
| Gene drive arithmetic: conversion, cost and threshold | X8 | E8, G21, A16 |
| Consent across borders for a release | X8 | X6, F11, L19 |
| Membrane voltage outside nerve and muscle cells | X9 | N1, N4, D8 |
| Voltage as a possible instruction for shape | X9 | D6, D8, D1 |
| Testing a model, and leakage in practice | X10 | F15, F20, G14 |
| Open weights, closed weights and what can be checked | X10 | F16, F17 |
| The open-problem card: known, claimed, test, first step | X11 | F10, F16 |
| Retirement of a problem, and the record of changes | X11 | F16, F20 |

## Notes for the writers

X6 and X8 have a named reader before first release (K16). They hold rules, history, ethics and public choice, with no method and no gap in any control. X4 and X7 say that they are not medical advice.

X6 holds the rules and the history for the whole handbook, so X3 and X8 cite X6 and do not restate the law. X4 and H18 divide the pandemic material: H18 teaches the epidemiology, X4 the work across animals, people and places. X3 gives the definitions of life, and X11 only cites them. Every volume ends with its open problems in the card format of X11 and sends them there.

Each volume prints the month of its state and checks its dated numbers at the source at the time of writing. X8 says that no field release of a gene drive is on record up to December 2026, and that absence of a record is not proof. X9 Recent research names no single paper for voltage and shape, because that claim rests on few labs.
