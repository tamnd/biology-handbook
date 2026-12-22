# 6. Tools, home laboratories, safety and ethics

Status: checked on 2026-12-22. Versions and licences come from the project page, the Go module proxy or the GitHub API on that day. The word "excerpt" marks a fact that I saw only in a search result, because the site refused a direct fetch. Budget figures and lab designs marked "proposal" are my own plan, not a sourced fact.

## 6.1 Go for biology

**The language.** The current Go release is go1.27.5. Go 1.27.0 came out on 19 August 2026. Go compiles to WebAssembly for the browser (`js/wasm`) and for command-line hosts (`wasip1`, since Go 1.21). The Go wiki says the smallest browser file is about 2 MB, that 10 MB or more is common, and that gzip brings the smallest file to about 500 kB. The wiki's own TinyGo ports of two demos are 3 to 4 percent of the size of the normal build.

| Go package | Licence | Latest version | State | Use in Biology 3.0 |
| --- | --- | --- | --- | --- |
| Gonum | BSD 3-Clause | v0.18.0, 17 November 2026 | active | matrices, statistics, optimization, distributions, graphs, linear programming (`optimize/convex/lp`) |
| gonum/plot | BSD 3-Clause | v0.17.0, 21 September 2025 | active | plots to SVG, PNG and PDF |
| biogo/biogo | BSD 3-Clause | v1.0.4, 29 October 2021 | quiet, last push March 2024 | sequence types and alignment, for reading more than for depending on |
| biogo/hts | BSD 3-Clause | v1.4.5, 28 March 2024 | low activity, last push August 2025 | SAM and BAM files |
| shenwei356/bio, with SeqKit and TaxonKit | MIT | v0.18.1, 17 December 2026 | active | FASTA and FASTQ, sequence command-line tools |
| bebop/poly | MIT | v0.31.2, 21 October 2024 | last push August 2026 | GenBank files, codons, sequence handling |
| evolbioinfo/gotree and goalign | GPL 2.0 | v0.5.2 and v0.4.1, summer 2026 | active | trees and alignments, as separate programs |
| vertgenlab/gonomics | BSD 3-Clause | v1.0.2, 5 November 2025 | active | genomics file formats and algorithms |
| brentp/vcfgo | MIT | not read | last push September 2025 | VCF files |
| mlange-42/ark | Apache 2.0 | v0.8.4, 15 December 2026 | active | entity component system for agent-based models |
| emer/emergent and emer/axon | BSD 3-Clause | v2.0.9 and v2.0.21, December 2026 | active | brain network models |
| Ebitengine | Apache 2.0 | not read | active | interactive 2D simulations, desktop and browser |

I found no established Go library for four jobs: exact stochastic simulation (Gillespie), population genetics, general ODE solving, and molecular dynamics. The ODE and dynamics repositories that exist are small personal projects. Gonum has no general ODE solver package.

What this means for Biology 3.0:

- Write one small module of our own, for example `biosim`, with: Gillespie and tau-leaping, explicit Runge-Kutta, one implicit stiff solver, a Wright-Fisher and a coalescent simulator, a grid for reaction-diffusion, and a small dynamics engine. The reader then sees the whole method.
- Depend on Gonum and gonum/plot. Take SeqKit's library for sequence files. Do not build on biogo, because it has had no release since 2021.
- Keep GPL packages (gotree, goalign) as programs that the reader runs, not as code that the module imports, if the handbook code has a permissive licence.
- Ship browser versions with TinyGo where the code allows it. Set a size limit per page. A plain Go build costs the reader at least 500 kB.
- The physics research file lists Gonum v0.17.0 and gonum/plot v0.16.0. Both have newer releases now. Update it.

## 6.2 Which simulation method needs what

| Method | What the Go code needs | Reference program (licence, latest release) | A test that the chapter can print |
| --- | --- | --- | --- |
| Gillespie, tau-leaping | seeded random numbers, event selection | COPASI (Artistic 2.0, Build 311, October 2026), GillesPy2 (GPL 3.0, v1.8.2, 2023, quiet), libRoadRunner (v2.12.0, December 2026) | birth and death process: mean and variance equal the Poisson value |
| ODE, not stiff | Runge-Kutta 4 and an adaptive pair | COPASI, Tellurium (Apache 2.0, 2.2.11.2), SciPy (BSD 3-Clause) | logistic growth against the exact solution |
| ODE, stiff | implicit step, Jacobian, Newton iteration, LU from Gonum | SUNDIALS (BSD 3-Clause, v7.9.0, September 2026) | Michaelis-Menten with full kinetics, step count against an explicit solver |
| Agent-based | grid or continuous space, scheduler, ark for large models | NetLogo (GPL 2.0, 7.0.4, May 2026), Mesa (Apache 2.0, v3.5.5, December 2026) | well-mixed limit equals the ODE |
| Tissue and cell models | agents plus diffusion | PhysiCell (1.14.2, January 2025), CompuCell3D (MIT, 4.10.0, October 2026) | cell sorting, qualitative only |
| Wright-Fisher, selection | binomial sampling | SLiM (GPL 3.0, v6.0.1, December 2026) | fixation probability against Kimura's formula |
| Coalescent | exponential waiting times, tree structure | msprime (GPL 3.0, 1.4.5) and tskit (MIT, 1.0.4), both October 2026 | expected tree height and number of segregating sites |
| Reaction-diffusion | finite differences, stability limit, sparse solve for an implicit step | own fine-grid run, PhysiCell for the coupled case | front speed of the Fisher equation |
| Molecular dynamics | velocity Verlet, neighbour list, thermostat | OpenMM (8.6.1, September 2026), GROMACS (LGPL 2.1, v2026.4), LAMMPS (GPL 2.0) | energy drift, radial distribution of a simple fluid |
| Neuron models | stiff gates, cable equation | NEURON (9.0.2, August 2026, BSD-type for most files), Brian 2 (2.11.0), Arbor (BSD 3-Clause, v0.12.2), NEST (GPL 2.0, v3.11) | Hodgkin-Huxley spike time and rate against current |
| Flux balance | linear programming; Gonum `lp.Simplex` for textbook networks | COBRApy (0.32.1, August 2026), HiGHS (MIT, v1.16.1) | same optimum as COBRApy on a small core network |
| Epidemics | ODE, stochastic, networks | EpiModel (GPL 3.0, v2.7.0, October 2026), Starsim (MIT, v4.0.5, December 2026) | final size equation, extinction probability |
| Sequence search and alignment | dynamic programming, k-mer index, E-values | BLAST+ (2.17.0), minimap2 (v2.31, May 2026), samtools (1.25) | same score for the same matrix and gap costs |
| Trees | distance, parsimony, likelihood | IQ-TREE 3 (GPL 2.0, v3.1.4), RAxML-NG (AGPL 3.0, 2.0.4), BEAST 2 (LGPL 2.1, v2.7.8) | same topology and likelihood on a small alignment |

What this means for Biology 3.0:

- Every simulation has two tests: an exact result from the chapter, and one reference program. Store the reference output as a small file with the version and the command. The reader does not have to install the reference program.
- Compare stochastic models by their distributions over many seeds, never run by run.
- Say in the text where Go stops. Genome-scale flux balance, protein dynamics with water, and structure prediction use the reference program or stored results.

## 6.3 What a learner can measure at home

The physics handbook has a tested model: a kit that grows by level, a phone version where possible, a safety box, a second reader who does the lab before release, and example data from readers. Biology uses the same model. Two things differ. Living things vary, so every lab needs replicates and a control. Living things can infect, sting, spread or suffer, so every lab needs a hazard class.

| Field | What works at home | What fails or stays out |
| --- | --- | --- |
| Microscopy | Foldscope or a clip lens on a phone: onion cells, stomata, pollen, pond life, yeast shapes. Calibrate with a printed or ruled scale. | Bacteria at useful detail, stained tissue, fluorescence of cells |
| Phone sensors | phyphox (GPL 3.0, v1.3.0, December 2026) reads the sensors. A 2026 paper describes camera experiments with luminance and colour. | Automatic exposure and white balance spoil colour readings unless they are locked |
| DNA extraction | Strawberry, kiwi or onion with washing-up liquid, salt and cold alcohol: a visible mass | It shows a mix of nucleic acid, pectin and protein. It does not prove purity and does not show the double helix |
| Yeast respiration | Gas volume against sugar, temperature and time | Closed bottles can burst. A balloon also leaks, so the volume is a lower limit |
| Enzymes | Catalase from potato or yeast with shop peroxide, timed discs or foam height; amylase with starch and iodine | Iodine itself slows amylase (excerpt), so sample into iodine, do not mix it in |
| Phone colorimeter | Relative absorbance from a photo, with a dilution series in the same frame. A 2018 paper measured amylase activity against temperature with a phone (excerpt). | Absolute absorbance, and any reading outside the calibration range |
| Osmosis | Potato mass against salt concentration, isotonic point | Raw egg versions add a food poisoning risk for little gain |
| Plants | Germination, growth, tropisms, stomata counts, transpiration, floating leaf discs | Light level is hard to control. Use the light sensor and record it |
| Fast Plants | The Wisconsin Fast Plants project gives about 40 days from planting to seed, under continuous light | Needs a lamp and ordered seed. Seed import needs a check in each country |
| Small animals | Daphnia heart rate, woodlouse choice, snail speed, fruit fly crosses | Vertebrates in experiments, see 6.6 |
| Field ecology | Quadrats, transects, tree girth, moth sheet, bird and insect counts, seasons | Counts by one person miss animals. Teach detection as part of the lab |
| Heart rate | Phone camera with a finger. In a clinical study about 94 percent of 3,184 readings were within 10 percent of the ECG; errors were larger in atrial fibrillation and at high rates. | Diagnosis of any kind |
| Lung volume | Water displacement or a bag, own mouthpiece | Values are not comparable with a clinical spirometer |
| Senses and brain | Reaction time, Weber fraction, illusions, blind spot, Stroop test, taste with the nose closed | Flashing stimuli, sleep deprivation, tests of memory drugs |
| Fermentation | Dough, yoghurt, sauerkraut: volume and pH against time | Home canning and any "taste it to test it" step |
| Slime mould | Food choice and maze on oats | Legal status differs by country. A supplier sheet says the USA asks for no permit from the customer; I did not confirm this at the US agency |
| Gel electrophoresis | Food dyes in agar at low battery voltage show separation by charge and size | DNA gels need a stain, a light source and a buffer. Better in a club |
| PCR and nanopore | Club or school laboratory only | Cost, contamination, waste, and the rules in 6.5 |

**Prices that I checked.**

| Item | Price | How I know |
| --- | --- | --- |
| Foldscope Explorer Kit, one assembled Foldscope 2.0 with 50x, 140x and 340x lenses | US$44 | product page |
| Foldscope Large Classroom Kit, 100 unassembled with a 140x lens | US$550, so US$5.50 each | excerpt |
| miniPCR mini16X thermal cycler | US$835 | excerpt, months old |
| blueGel electrophoresis with light | US$309 | excerpt, months old |
| P51 fluorescence viewer | US$35 | excerpt, months old |
| MinION Mk1D sequencer | US$3,150, or US$5,150 with five flow cells | product page |
| Further MinION flow cells | US$840 each | excerpt |

A home PCR and gel bench therefore costs about US$1,150 before pipettes, reagents and waste disposal. Nanopore costs several thousand dollars and each flow cell is a consumable. Biology 3.0 should not have a home PCR lab or a home sequencing lab. It should have a club lab for PCR, and data labs on public nanopore reads.

**Proposal for kits.** Kit 0, kitchen: no purchase. Kit 1, phone microscope: one unassembled Foldscope or clip lens, slides, tape, ruler. Kit 2, growing: seeds, pots, lamp, thermometer. Kit 3, measuring: kitchen scale to 0.1 g, pH strips, syringes without needles, iodine, 3 percent peroxide. Kit 4, dye gel: box, carbon or steel electrodes, 9 V batteries. The lead should price these in Vietnam and one other country before the plan states a sum.

## 6.4 Citizen science platforms

| Platform | State in December 2026 | Use, and care |
| --- | --- | --- |
| iNaturalist | 370,069,381 verifiable observations worldwide; 357,879 in Vietnam (API, 22 December 2026) | Main platform for field labs. It gives the learner a record and an expert check. Seek, its sister app, works without an account (store listing), so use Seek under 13. |
| eBird and BirdNET | BirdNET-Analyzer v3.0.0 (MIT, 2 December 2026) | Bird counts and sound. Read the terms of eBird data before any file goes into the repository. |
| Zooniverse | 3 million volunteers in April 2026 | Real image tasks from middle school up. No kit. |
| Foldit | Running again after an outage at its university; 18 years old in May 2026 | Protein folding as a puzzle, high school and up |
| Galaxy | Release v26.1.2; UseGalaxy.org passed 500,000 registered users in 2026 | Undergraduate genomics without a local installation |
| GBIF | Takes iNaturalist records of research grade with CC0, CC BY or CC BY-NC licences | Data labs. CC BY-NC files stay out of the repository; the fetch script gets them. |

What this means for Biology 3.0: each field lab has a private version (a table on paper) and a shared version (upload). The text warns that a photo carries a location. It tells the reader to hide the place of rare species and to blur the home.

## 6.5 Safety: what the guidance says

**Microbes at home.**

- The ISEF rules for 2026 to 2027 ban the culture of potentially hazardous biological agents at home, even agents of biosafety level 1. Samples may be collected at home if they go at once to a laboratory. An unknown culture counts as level 1 only while the plate stays sealed. Opening it makes it level 2.
- The same rules exempt some work from approval and ask only for a risk form: baker's and brewer's yeast, protists, slime moulds, edible mushrooms, composting, sealed coliform colour kits, sealed microbial fuel cells, and mould on food if the study stops at the first mould.
- The American Society for Microbiology says that a biosafety level does not apply to a home. Its appendix says plates from the environment should be sealed, watched, not opened and not subcultured outside a level 2 laboratory. Its note on home kits warns that risk rises when someone at home has a weak immune system, and that some kits on sale do not follow its guidelines.
- UK school practice is to incubate at about 20 to 25 °C and not at body temperature (excerpt). CLEAPSS wrote a guide for pupils at home (GL339). A summary by the Institute of Physics says that schools must not give pupils chemicals or special equipment to take home (excerpt). The CLEAPSS website was down after a cyber attack when I looked on 22 December 2026, so I could not read the guide.
- NSTA asks teachers to drop an activity that they judge unsafe, to keep food out of rooms used for laboratory work, and to assess each activity first.
- The WHO laboratory biosafety manual, fourth edition (2020), starts from a risk assessment and has three steps of control: core requirements, heightened control measures and maximum containment. It is for laboratories, not homes. Its method fits: name the hazard, judge likelihood and consequence, then choose the control.

**Where a hobbyist can ask.** Ask a Biosafety Expert, the DIYbio service, has stopped because of the cost of liability insurance. The DIYbio codes of ethics date from 2011 and the site says that the programme is closed. The Community Biology Biosafety Handbook (2020) remains. So Biology 3.0 must not send readers to that service. It should name the school, the community laboratory and the national biosafety body.

**Recombinant DNA for hobbyists.**

| Place | Rule |
| --- | --- |
| USA | The NIH Guidelines bind institutions with NIH funds, so an unfunded hobbyist falls outside. A draft NIH Biosafety Policy of 14 September 2026 would widen the scope to all biohazards at funded institutions and only encourages others to follow. I found no final version. California has required a warning on gene therapy kits since 2020 (secondary source). |
| EU | Directives 2009/41/EC (contained use) and 2001/18/EC (release) apply. In Germany genetic engineering is legal only in a registered facility. Work outside one can bring a fine of up to EUR 50,000. Release without approval can bring prison. Kits with modified organisms may not be used at home. In 2017 German authorities found risk group 2 bacteria in imported do-it-yourself kits. |
| Vietnam | Decree 69/2010, as amended by Decree 43/2026 (consolidated text 18/VBHN-BNNMT): research that makes or tests modified organisms in containment needs a laboratory recognised by the Ministry of Science and Technology and an approved project. So it is not legal at home. |

ISEF also sends all recombinant DNA work, kits included, to a laboratory of at least level 1 with supervision. The rule for Biology 3.0 is simple and the same in every country: **no genetic modification at home, in any volume.**

**Animals, plants and field work.**

- Invasive species. Vietnam has a new list since 15 December 2026 (Circular 47/2026/TT-BNNMT, Appendix VI). It names the golden apple snail, the giant African snail, the red-eared slider, the red swamp crayfish, suckermouth catfish and water hyacinth. These are common in ponds, markets and pet shops. A lab may observe and count them in place. It must not breed, move or release them. ISEF bans the release of non-native or modified organisms too.
- Snails and slugs can carry rat lungworm. The health department of Hawaii says not to touch them with bare hands. Every snail lab uses gloves or a tool, and hand washing. This matters in Vietnam, where children handle apple snails.
- Ticks. CDC advises fine-tipped tweezers, a grip close to the skin and a slow straight pull (excerpt).
- Birds. CDC advice, as cited in a 2024 review, is to avoid sick or dead wild birds and their droppings. Feather collection stays out of the bird labs.
- Foraging. A 2023 test by a poison centre and a botanic garden found that three identification apps named 35 to 49 percent of mushrooms correctly (secondary report of the abstract). Biology 3.0 never tells a reader that a wild plant or fungus is safe to eat, and says that an app is not enough.
- Water. ISEF bans students from sampling water in a harmful algal bloom. Pond labs add: no entry into the water, an adult at the bank, cuts covered.

**Body fluids and people.** ISEF lets a student use the student's own fluids at home if they are not cultured, after approval. Blood from others counts as level 2. Biology 3.0 can be stricter at no cost: no blood, saliva or urine labs at home. Use shop enzymes instead of saliva, and data sets instead of blood.

## 6.6 Ethics of animals, people, genes and data

- **3Rs.** The principles are replacement, reduction and refinement. The UK centre NC3Rs counts fruit flies and nematodes as partial replacements for vertebrates.
- **Vertebrates.** ISEF covers vertebrates from birth or hatching (bird and reptile eggs from 72 hours before hatching), and treats cephalopods the same way. It bans toxicity studies, predator and prey tests, aversive conditioning, and anything beyond brief slight pain. At home it allows only behaviour, observation, farm or food-supplement studies that are not invasive. Pure observation without contact needs no approval.
- **People.** ISEF asks for a review board of at least three people before the study, informed consent, and for minors assent plus the written permission of a parent. A student who tests a harmless own invention on himself or herself is exempt. Students may not diagnose, give medicine or do medical procedures.
- **Genetic privacy.** The US law GINA does not cover life, disability or long-term care insurance. The company 23andMe went bankrupt in 2025 and its data on more than 15 million people went to a new owner, a nonprofit led by its founder (secondary source). In Vietnam, Decree 356/2025 lists genetic characteristics as sensitive personal data since 1 January 2026.
- **Nagoya Protocol.** Vietnam has been a party since 12 October 2014. The USA has not joined. At COP17 in Yerevan (October 2026) the talks on benefit sharing for digital sequence data stayed partly open. The Cali Fund had pledges of about US$10,565 at the end of the meeting.
- **CARE.** The principles are collective benefit, authority to control, responsibility and ethics. They add the rights of Indigenous Peoples to the FAIR rules for data.

What this means for Biology 3.0:

- Vertebrates are observed only, at a distance, with no bait trap, no handling and no nest visits.
- Invertebrates get the 3Rs too: few animals, short time, mild conditions, a stated end.
- Every lab with people has a one-page consent form in both languages, a stop rule and no names in the data. Reader data from people comes in only as totals or with written consent from an adult.
- No lab asks a reader to upload an own genome or a relative's genome. Genome labs use public data with open consent.
- Every data card has fields for the origin of the samples, the licence, and any community or national terms.

## 6.7 Dual use: the policy state in December 2026

| Date | Event |
| --- | --- |
| 2022 | WHO publishes its global guidance framework for the responsible use of the life sciences. |
| December 2024 | Adamala and co-authors warn in Science that mirror bacteria could pass immune defences and recommend against making them. |
| 5 May 2025 | US Executive Order 14292 pauses federally funded dangerous gain-of-function research and orders a replacement for the 2024 policy on dual use and enhanced pathogens (DURC and PEPP). |
| March 2026 | A brief of the UN Scientific Advisory Board calls the risk of self-replicating mirror life extraordinarily high, says that it does not exist and is likely a decade away, and advises a global forum. It rates the risk of mirror molecules as low. |
| 28 July 2026 | The White House releases the US Government Policy for Stopping High-Risk Life Sciences Research, dated 20 July. It replaces the 2024 policy, the 2017 P3CO guidance and the older DURC policies. |
| 28 August 2026 | WHO launches BRIET, a tool for judging such risks (excerpt). |
| 5 November 2026 | US memorandum NSTM-6 sets a national policy for nucleic acid synthesis screening. |
| 16 January 2027 | Full compliance with the July 2026 policy is due. |

**The July 2026 US policy.** It judges by outcome, not by a list of agents. It names seven outcomes. In short they are: more harm, which includes making mirror organisms; weaker immunity or immunization; resistance to countermeasures or escape from detection; more stability, transmission or spread; a changed host range; a more susceptible host; and the return of extinct agents. Federal money is banned for work that has such an outcome with large consequences for society. Doubtful cases go to an independent outside review. Work only on a computer is mostly outside the ban. The policy does not bind work without federal money but encourages the same care. It asks journals to consider a review step for such manuscripts.

**Synthesis screening.** Under NSTM-6, federally funded buyers must use suppliers that screen orders of 50 or more nucleotides and check the customer. Flagged orders are reported, and records are kept for eight years. Standards and supplier lists follow in steps during 2027. California passed its own law, AB 1864, on 30 September 2026 (secondary source). A federal bill, S. 3741, was introduced in January 2026.

What this means for Biology 3.0: an open handbook has no federal funding, so none of these rules bind it. The seven outcomes are still the best public test for a page. Use them as the test in the policy below. The next subsection is written so that it can be copied into the plan.

## 6.8 Proposed content policy

**Aim.** Teach how life, disease and defence work. Do not raise anyone's ability to cause harm. The policy covers text, figures, problems, solutions, code, data, Lean files, captions, links and translations, in both languages.

**Tier A, taught in full.**

- Cell and molecular biology, genetics, evolution, physiology, ecology and development.
- Immunology, how vaccines and antibiotics work, how diagnostics work, and public health measures.
- Epidemic models from SIR to networks, with real public case data, and models of control.
- Evolution of resistance as population genetics: mutation, selection, cost, and why treatment is finished.
- Sequence search, alignment, trees and genome assembly, on public data. Published trees of influenza or SARS-CoV-2 are allowed as history of spread.
- How CRISPR, PCR, cloning and sequencing work, with harmless teaching targets.
- Biosafety, bioethics, the Biological Weapons Convention, and the history of accidents and misuse at the level of a history book.
- All labs of 6.9.

**Tier B, concepts only.** The page explains what the idea is, why it matters, who decides and what the debate is. It gives no agent-specific parameters, sequences, strains, conditions, yields or fault finding.

- Virulence, transmissibility and host range as biology. No list of changes that raise them.
- Toxins: what the molecule does in the body, the symptoms, and how treatment works. No production, purification or stability.
- Gain-of-function research: the history, the arguments and the policy of 6.7.
- Virus vectors, reverse genetics and synthetic genomes: what they are and what medicine uses them for.
- Phage therapy, gene drives and engineered release: models with abstract parameters, and governance.
- Synthesis screening: that it exists and why. No account of its gaps.
- Mirror life: chirality in full, the warning, and the call not to build it. No route.
- AI for biological design: harmless proteins in full, and misuse as a policy topic.

**Tier C, never printed.**

- Any step-by-step method, parameter set or fault finding that would help someone to obtain, grow in quantity, make, enhance, stabilise, store or disperse a pathogen or a toxin.
- Any help to escape immunity, vaccines, treatment, detection or synthesis screening.
- Any route to rebuild an extinct or eradicated agent, or to build a mirror organism.
- Any list that ranks agents, mutations or sites by the harm that they could do.
- Code, data files, trained models or problems that search for or predict such changes.
- Home genetic modification, self-injection, or home culture of unknown microbes.
- Links that point to material of this kind. If a source must be cited, cite the policy or review paper.

**The test for a page.** An author answers five questions and records the answers with the page:

1. Does the page name a specific pathogen or toxin that harms people, animals or crops?
2. Could it help with any of the seven outcomes in 6.7?
3. Does it give a quantity, sequence, condition or order of steps that a normal school or first-degree textbook leaves out?
4. Does it join scattered public facts into a usable method? "It is already public" is not a defence.
5. Can the learning goal be met with a harmless organism, an abstract model or less detail? If yes, change it.

A yes to 2, 3 or 4 stops the page. A second editor reads it. If doubt remains, a biosafety professional from outside the project reads it. If doubt still remains, the page moves to less detail. No single author can clear an own page.

**Running it.**

- Keep a public file with the policy, a contact for concerns and the date of the last review. Review it once a year and when the US, WHO or Vietnamese rules change.
- Reports of a risky passage go to a private channel, not to a public issue. The passage comes down first and the discussion follows. The public change note says "removed under the content policy" and does not describe the passage.
- The policy applies to outside contributions, to reader questions and to text or code drafted with AI.
- The Vietnamese page gets the same check as the English page.
- Volumes on microbiology, virology, immunology, toxicology, biotechnology and AI for biology get a named content safety reader before release.

## 6.9 Proposed home labs

Every lab here is a proposal and needs a trial before release. Hazard classes: **0** no special hazard. **1** simple care, such as hand washing. **2** an adult takes part, or goggles or gloves are needed. **3** club or school laboratory only. Kits are those of 6.3. An asterisk marks a lab that works with a phone and Kit 0.

| No. | Level | Lab | Kit | What is measured | Hazard and control |
| --- | --- | --- | --- | --- | --- |
| 1 | Elementary | Living or not: a week of watching * | 0 | yes or no signs in a table | 0 |
| 2 | Elementary | Beans in a clear cup | 0 | root and shoot length each day | 1, wash hands, never eat the seeds |
| 3 | Elementary | Which way is up? Turned seedlings * | 0 | angle of the root from photos | 1, as lab 2 |
| 4 | Elementary | Five-minute insect visit count * | 0 | visits per flower | 1, stings, look and do not touch |
| 5 | Elementary | Bird count at one window * | 0 | number and kind each week | 0, no feeding by hand, no dead birds |
| 6 | Elementary | Leaf shapes of one street * | 0 | length, width, edge type | 1, known irritant plants, wash hands |
| 7 | Elementary | Pulse before and after a dance * | 0 | beats in 30 seconds | 1, normal play only, stop when unwell |
| 8 | Elementary | Taste with a closed nose * | 0 | right answers out of ten | 2, ask about allergies and choking, kitchen only, own spoon |
| 9 | Elementary | Colour that climbs a celery stem | 0 | height of dye against time | 1, adult cuts |
| 10 | Elementary | Tree girth and a guess at age * | 0 | girth, height by shadow | 1, traffic, wasps, stay on the ground |
| 11 | Middle | Onion skin and leaf cells | 1 | cell length with a scale | 1, knife, iodine stains |
| 12 | Middle | Life in a drop of pond water | 1 | kinds and numbers per drop | 2, adult at the bank, gloves, no bloom water, pour back at the same pond |
| 13 | Middle | Strawberry DNA | 0 | wet mass per gram of fruit | 2, alcohol burns, no flame, no tasting |
| 14 | Middle | Yeast and sugar | 0 | gas volume against time and temperature | 1, balloon only, never a closed bottle |
| 15 | Middle | Potato and salt water | 3 | percent mass change, isotonic point | 1, knife, no tasting |
| 16 | Middle | Potato catalase | 3 | time for a disc to rise | 2, 3 percent peroxide only, goggles, no closed container |
| 17 | Middle | Woodlice: damp or dry? | 0 | share in each half of a box | 1, ten animals, ten minutes, return to the same place |
| 18 | Middle | Quadrats on two lawns * | 0 | species count, percent cover | 1, ticks, dog waste, long trousers |
| 19 | Middle | Ruler drop reaction time * | 0 | time from the fall distance | 0, consent |
| 20 | Middle | First day of mould on bread | 0 | days to first mould in sealed bags | 2, allergy and asthma, stop at first mould, bin the bag unopened |
| 21 | Middle | Seeds in light, dark, salt | 2 | percent germinated, with a count error | 1, untreated seed |
| 22 | Middle | Breath volume with a water bottle | 0 | litres per breath | 2, own tube, rest between tries, not with asthma or heart disease |
| 23 | Middle | Decay in buried tea bags | 3 | dry mass loss after weeks | 1, garden gloves, cover cuts |
| 24 | High school | Stomata with clear nail varnish | 1 | density per square mm, both sides | 2, fumes and flammable, open window |
| 25 | High school | Floating leaf discs | 3 | time for half the discs to rise against light | 1, syringe without needle |
| 26 | High school | Leaf pigments on coffee filter | 3 | distance ratio of each colour | 2, alcohol, no flame, open window |
| 27 | High school | Amylase from malt flour | 3 | time to starch end point against temperature or pH | 2, iodine stains, warm water, flour allergy |
| 28 | High school | Peroxide kinetics with yeast | 3 | initial rate against dilution | 2, 3 percent peroxide only, goggles, open vessel |
| 29 | High school | Phone colorimeter | 3 | calibration line of food dye with error | 0 |
| 30 | High school | Daphnia heart rate | 1 | beats per minute at 15 to 25 °C from slow video | 1, minutes per animal, return to the culture, never to a pond |
| 31 | High school | Heart rate recovery | 0 | fit of the decay after steps | 2, health check question, stop rule, not a medical test |
| 32 | High school | Weber fraction for weights * | 3 | smallest noticed difference | 0, consent |
| 33 | High school | Strength of the Muller-Lyer illusion * | 0 | mean error in mm | 0, consent, no flashing |
| 34 | High school | Mark and recapture with beans * | 0 | population estimate and interval | 0, beans stand in for animals |
| 35 | High school | Duckweed growth | 2 | fronds per day, fit of r and K | 1, dry and bin at the end, never release |
| 36 | High school | Fast Plants, one trait in two generations | 2 | F2 counts, chi-square | 1, soil hygiene, check seed import |
| 37 | High school | Dye gel in agar | 4 | distance against time and voltage | 2, batteries to 45 V in total, never mains, open window |
| 38 | High school | Sauerkraut or yoghurt pH | 3 | pH against time | 2, clean kitchen, tested recipe, discard if in doubt, not for people with weak immunity |
| 39 | High school | Dawn bird chorus * | 0 | first song time against sunrise | 1, dark, go with someone, no playback of calls |
| 40 | Undergraduate | Yeast growth curve | 1, 3 | turbidity from photos, growth rate | 1, baker's yeast only, loose lid, boil the culture before disposal |
| 41 | Undergraduate | Michaelis-Menten fit from lab 28 | 3 | Vmax and Km with intervals | 2, as lab 28 |
| 42 | Undergraduate | Fruit fly cross from a supplier stock | 2 | offspring classes, linkage | 2, wild-type and classic mutants only, not modified, freeze at the end, no release |
| 43 | Undergraduate | Slime mould: choice and network | 2 | choice share, path length against the shortest path | 2, only where legal, spores, bleach before disposal |
| 44 | Undergraduate | Transpiration and light | 2, 3 | mass loss per leaf area | 0 |
| 45 | Undergraduate | Species-area curve in a park * | 0 | exponent of the power law | 1, as lab 18 |
| 46 | Undergraduate | Moth sheet by moon phase | 0 | count and diversity index | 1, no ultraviolet lamp in the eyes, release at once |
| 47 | Undergraduate | Your body clock for a week * | 0 | temperature and alertness, sine fit | 1, normal sleep only, data stays private |
| 48 | Undergraduate | Sealed coliform colour kit on tap water | kit | colour or no colour, with a blank | 2, never open, follow the maker's disposal rule, not proof that water is safe |
| 49 | Club | DNA gel and PCR of a plant barcode | club | fragment length, species match | 3, supervised, harmless DNA only, no human sample |
| 50 | Club | Kit transformation of a harmless laboratory strain | club | colonies per microgram | 3, recognised laboratory only, rules of 6.5; the handbook refers to the maker's manual and prints no protocol |

Labs 1 to 48 are for the home. Labs 49 and 50 are not. Each needs an open question, a control, at least five replicates and an example data set.

**Data labs with no hazard**, for undergraduate and research level: a BLAST search by hand and by program; a tree of mammal mitochondrial genes; iNaturalist flowering dates against latitude; an SIR fit to an old influenza outbreak; a Hodgkin-Huxley model against recorded spikes; RNA-seq in Galaxy; a public nanopore read set of a harmless organism; allele frequencies in open human data; a flux balance model of a core network; and predicted against measured protein structures.

**The "Never" list for the safety page.** Never open a plate or bag with unknown growth. Never culture samples from people, animals, toilets, raw meat or sewage. Never modify genes at home. Never use blood. Never taste an experiment. Never eat a wild plant or fungus because of this book or an app. Never touch sick or dead animals. Never release an organism that was bought or bred. Never close a fermenting vessel tightly. Never use mains current. Never mix cleaning products. Never use a result to diagnose or treat anyone.

What this means for Biology 3.0: a lab is released only after a second reader has done it with the kit of its volume. Class 2 labs also need a check by a science teacher or a biosafety officer. The hazard class goes into the lab metadata, so that a build check can refuse a class 3 lab in a home list.

## Sources

- https://go.dev/dl/ : current Go version
- https://go.dev/wiki/WebAssembly : WebAssembly targets, file sizes, TinyGo comparison
- https://github.com/gonum/gonum , https://github.com/gonum/plot : versions, packages, licence
- https://github.com/biogo/biogo , https://github.com/biogo/hts : licence, releases, activity
- https://github.com/shenwei356/bio , https://github.com/shenwei356/seqkit : licence, releases
- https://github.com/bebop/poly , https://github.com/vertgenlab/gonomics , https://github.com/brentp/vcfgo : licence, releases, activity
- https://github.com/evolbioinfo/gotree , https://github.com/evolbioinfo/goalign : licence, releases
- https://github.com/mlange-42/ark , https://github.com/emer/emergent , https://github.com/emer/axon , https://github.com/hajimehoshi/ebiten : agent, brain and graphics packages
- https://github.com/tskit-dev/msprime , https://github.com/tskit-dev/tskit , https://github.com/MesserLab/SLiM : population genetics references
- https://github.com/copasi/COPASI , https://github.com/sys-bio/roadrunner , https://github.com/sys-bio/tellurium , https://github.com/StochSS/GillesPy2 , https://github.com/LLNL/sundials , https://github.com/scipy/scipy : kinetics and ODE references
- https://github.com/neuronsimulator/nrn , https://github.com/brian-team/brian2 , https://github.com/arbor-sim/arbor , https://github.com/nest/nest-simulator : neuron references
- https://github.com/openmm/openmm , https://github.com/gromacs/gromacs , https://github.com/lammps/lammps : molecular dynamics references
- https://github.com/EpiModel/EpiModel , https://github.com/starsimhub/starsim , https://github.com/NetLogo/NetLogo , https://github.com/projectmesa/mesa , https://github.com/MathCancer/PhysiCell , https://github.com/CompuCell3D/CompuCell3D : epidemic, agent and tissue references
- https://github.com/opencobra/cobrapy , https://github.com/ERGO-Code/HiGHS : flux balance references
- https://ftp.ncbi.nlm.nih.gov/blast/executables/blast+/LATEST/ : BLAST+ version
- https://github.com/lh3/minimap2 , https://github.com/samtools/samtools , https://github.com/iqtree/iqtree3 , https://github.com/amkozlov/raxml-ng , https://github.com/CompEvol/beast2 : alignment and tree references
- https://foldscope.com/products/explorer-kit-foldscope-paper-microscope : Foldscope price and lenses
- https://www.minipcr.com/product-category/minipcr-thermal-cycler/ : thermal cycler and gel prices (excerpt)
- https://nanoporetech.com/products/sequence/minion , https://store.nanoporetech.com/flow-cells.html : MinION and flow cell prices (second one excerpt)
- https://github.com/phyphox/phyphox-android , https://doi.org/10.1088/1361-6552/ae6c86 : phyphox version, camera experiments
- https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11023210/ : phone heart rate against ECG
- https://doi.org/10.1021/acs.jchemed.7b00468 : amylase with a phone colorimeter (excerpt)
- https://www.researchgate.net/publication/348878983_Analysis_of_Amylase_in_the_Kitchen_An_At-Home_Biochemistry_Experiment_for_the_COVID-19_Pandemic : amylase at home, iodine effect (excerpt)
- https://fastplants.org : life cycle of Fast Plants
- https://media.vwr.com/emdocs/docs/scied/Physarum.pdf : supplier sheet on Physarum, permit, disposal
- https://api.inaturalist.org/v1/observations?verifiable=true&per_page=0&place_id=6847 : iNaturalist count for Vietnam (without place_id: world)
- https://blog.zooniverse.org/2026/04/21/3-million-volunteers/ : Zooniverse volunteers
- https://fold.it , https://galaxyproject.org/news/2026-12-21-galaxy-newsletter/ , https://github.com/birdnet-team/BirdNET-Analyzer : platform state
- https://www.societyforscience.org/isef/international-rules/potentially-hazardous-biological-agents/ : ISEF microbe rules
- https://sspcdn.blob.core.windows.net/files/Documents/SEP/ISEF/2026/Rules/Book.pdf : ISEF rulebook 2026 to 2027, all other ISEF statements
- https://asm.org/asm/media/education/biosafety-guidelines-appendix.pdf : ASM on unknown microbes (2012 appendix)
- https://asm.org/asm/media/education/asm-biosafety-considerations-with-at-home-microbiology-kits-1.pdf : ASM on home kits
- https://practicalbiology.org/standard-techniques/incubating-and-viewing-plates : incubation temperature (excerpt)
- https://spark.iop.org/cleapss-safety-practical-activities-pupils-home : summary of CLEAPSS GL339 (excerpt)
- https://science.cleapss.org.uk/resource-info/gl339-practical-activities-for-pupils-at-home-during-extended-periods-of-school-closure.aspx : notice of the CLEAPSS outage
- https://www.nsta.org/nstas-official-positions/safety-and-school-science-instruction : NSTA position
- https://iris.who.int/server/api/core/bitstreams/41034b03-94b4-4fd6-9c6b-7662117127ac/content : WHO laboratory biosafety manual, fourth edition
- https://academic.oup.com/jlb/article/10/1/lsad003/7073984 : end of Ask a Biosafety Expert, US rules for hobbyists
- https://diybio.org/codes/ : DIYbio codes, programme closed
- https://www.govinfo.gov/content/pkg/FR-2026-09-14/pdf/2026-18646.pdf : draft NIH Biosafety Policy
- https://zkbs-online.de/en/fokusthemen/do-it-yourself-biology : German and EU rules, contaminated kits
- https://mae.gov.vn/noidung/Lists/VBQPPL/Attachments/775/18-VBHN-BNNMT.pdf : Vietnam, consolidated decree on modified organisms
- https://mae.gov.vn/noidung/Lists/VBQPPL/Attachments/912/Phu%20luc%20VI%20Thong%20tu%2047.pdf : Vietnam, invasive species list of 2026
- https://luatvietnam.vn/tin-van-ban-moi/tu-15-12-2026-ap-dung-danh-muc-loai-ngoai-lai-xam-hai-moi-186-115007-article.html : date in force
- https://health.hawaii.gov/docd/disease_listing/rat-lungworm-neuroangiostrongyliasis/ : snails and rat lungworm
- https://www.cdc.gov/ticks/after-a-tick-bite/index.html : tick removal (excerpt)
- https://www.ncbi.nlm.nih.gov/pmc/articles/PMC11366506/ : bird flu precautions
- https://noverica.com/ai-mushroom-identification-apps-safety/ : secondary report of the 2023 mushroom app test
- https://nc3rs.org.uk/who-we-are/3rs : 3Rs
- https://www.genome.gov/about-genomics/policy-issues/Genetic-Discrimination : GINA limits
- https://www.opb.org/article/2025/07/01/judge-oks-sale-of-23andme-to-a-nonprofit-led-by-its-founder/ : 23andMe sale
- https://yplawfirm.vn/van-ban/nghi-dinh-356-2025-nd-cp/ : text of Decree 356/2025, article 4
- https://www.cbd.int/abs/nagoya-protocol/signatories : Nagoya parties and dates
- https://www.carbonbrief.org/cop17-key-outcomes-agreed-at-the-un-biodiversity-conference-in-yerevan : COP17 and the Cali Fund
- https://www.gida-global.org/careprinciples , https://datascience.codata.org/articles/10.5334/dsj-2020-043 : CARE principles
- https://www.federalregister.gov/documents/2025/05/08/2025-08266/improving-the-safety-and-security-of-biological-research : Executive Order 14292
- https://www.whitehouse.gov/wp-content/uploads/2026/07/USG-Policy-for-Stopping-High-Risk-Life-Sciences-Research_July-2026.pdf : July 2026 policy
- https://www.cogr.edu/sites/default/files/2026-08/Summary%20of%20USG%20Policy%20for%20Stopping%20High%20Risk%20Life%20Sciences%20Research.pdf : summary, dates and scope of that policy
- https://www.whitehouse.gov/wp-content/uploads/2026/11/NSTM-6-NASS-Policy.pdf : synthesis screening policy
- https://www.govinfo.gov/content/pkg/BILLS-119s3741is/html/BILLS-119s3741is.htm : S. 3741 as introduced
- https://biosecurityhandbook.com/biotechnology/dna-synthesis-screening.html : California AB 1864 (secondary)
- https://www.who.int/publications/i/item/9789240056107 , https://www.who.int/news/item/29-09-2026-who-advances-tools-to-govern-life-sciences-and-dual-use-research : WHO framework and BRIET (excerpts)
- https://doi.org/10.1126/science.ads9158 : mirror life warning
- https://www.un.org/scientific-advisory-board/sites/default/files/2026-03/Mirror_Life_Brief_English-18.pdf : UN brief on mirror life

## Not confirmed in this section

- CLEAPSS: no primary document read. The site was down.
- WHO, CDC and NIH pages that refuse a direct fetch: BRIET, the 2022 framework text, tick advice and the NIH notice on the July 2026 policy were seen as excerpts only.
- Full text of the July 2026 US policy: it is a scan. I read four of its twelve pages, plus the COGR summary.
- NSTM-6: the memorandum and the attached policy seem to differ on when they replace the 2024 screening framework and on which federal funds they cover.
- S. 3741: status after its introduction. California AB 1864 and California's rule on gene therapy kits: not read at the state's site.
- NSABB: whether it is active in December 2026, and its 2023 advice on publication. No publication advice in this section comes from NSABB.
- European Union directives: read through the German authority, not at EUR-Lex, which returned an empty page.
- ABSA: page opened, no guidance for hobbyists or schools extracted.
- Physarum: permit status at the US agency, and the rule in Vietnam and the EU. Fast Plants seed import to Vietnam.
- Guidance on fungal spores and allergy at home: no medical source read. The controls in 6.9 are cautious proposals.
- Foldscope classroom, miniPCR, blueGel and flow cell prices: excerpts, some months old. No Vietnamese prices.
- Kit contents, the 45 V limit, animal numbers and temperature ranges in 6.9 are proposals and nobody has tested them.
- eBird data terms, and the weights licence of AlphaFold 3.
- The exact number of parties to the Nagoya Protocol.
- The 2023 mushroom app study: the abstract page did not load, so the figures come from a secondary report.
- The web search budget ran out before searches on NSABB, WHO in 2026 and the mushroom study.
