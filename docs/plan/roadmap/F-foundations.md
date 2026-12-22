# Shelf F: Foundations and methods

This shelf holds the tools that every other shelf uses: numbers, chemistry, experiments, statistics, models, programs, instruments, images, and the history, philosophy, ethics and teaching of biology. The first year holds five volumes: F1 (estimates), F2 (general chemistry), F3 (organic chemistry), F4 (experiments and statistics) and F12, which is written for a reader who starts from daily life. F5 (models), F6 (programs), F7 (laboratory methods) and F8 (physical chemistry) build on them. F9, F10 and F11 ask where the ideas came from, how they are justified, and what is right to do. The graduate volumes go deeper on images (F13), statistics (F14), machine learning (F15), research practice (F16) and learning (F17), and F18, F19 and F20 lead to open research. The borders are simple. Math 3.0 proves the mathematics and this shelf uses it on living things: the general theory of statistics is in math3:P2, of causal inference in math3:P16, and the theorems of mathematical biology in math3:C23. Physics 3.0 owns optics and thermodynamics, and F13 and F8 apply them. Enzymes belong to M1, metabolism to M2, sequence algorithms to G5, epidemiology to H4, trials to H12 and governance of biosecurity to X6. There is no Chemistry 3.0 in this plan, so F2, F3 and F8 teach the chemistry that biology needs, and no more.

| Code | Title | Level | Year or grades | Pages | Milestone in a few words |
| --- | --- | --- | --- | --- | --- |
| F1 | Biology by the Numbers | undergraduate | year 1 | 300 | Check a news number about life in five minutes |
| F2 | Chemistry for Biology | undergraduate | year 1 | 460 | Predict the pH of blood and test a buffer |
| F3 | Organic Chemistry for Biology | undergraduate | year 1 | 400 | Draw the mechanism of a step of life with arrows |
| F4 | Experiments and Statistics | undergraduate | year 1 | 420 | Plan, run and report your own experiment |
| F5 | Mathematical Models in Biology | undergraduate | year 2 | 420 | Build a model, fit it and show where it fails |
| F6 | Programming for Biologists | undergraduate | year 2 | 360 | A tested program that answers a question from real data |
| F7 | Laboratory Methods | undergraduate | year 2 | 420 | Find the missing control in a published figure |
| F8 | Physical Chemistry for Biology | undergraduate | year 3 | 400 | Explain a binding curve from single molecules |
| F9 | History of Biology | undergraduate | year 2 | 340 | Tell one discovery with its evidence and its harm |
| F10 | Philosophy of Biology | undergraduate | year 3 | 320 | Take apart an argument about genes, function or species |
| F11 | Bioethics and Biosafety | undergraduate | year 2 | 320 | Review a study plan and write a fair decision |
| F12 | Everyday Biology | undergraduate | year 1 | 320 | Judge a health headline and explain it at home |
| F13 | Microscopy and Imaging | graduate | none | 420 | Measure cells in an open image set, with error |
| F14 | Statistical Modelling for Biology | graduate | none | 450 | Fit and check a multilevel model of real data |
| F15 | Machine Learning for Biology | graduate | none | 430 | A model that beats an honest baseline, or a report that it does not |
| F16 | Research Practice in the Life Sciences | graduate | none | 320 | A registered plan that a stranger can repeat |
| F17 | How People Learn Biology | graduate | none | 340 | Design and test a lesson on one wrong idea |
| F18 | Research in Biology Education | research | none | 320 | A preregistered study of learning |
| F19 | Frontiers of Bioimaging | research | none | 380 | Test an image method where the truth is known |
| F20 | Reproducibility and Causal Inference in the Life Sciences | research | none | 350 | Re-analyse a published claim and grade it |

Totals: 20 volumes and 7,490 pages: 12 undergraduate (4,480 pages), 5 graduate (1,960 pages) and 3 research (1,050 pages).

### F1 Biology by the Numbers

```yaml
code: F1
title: Biology by the Numbers
slug: biology-by-the-numbers
shelf: F
level: undergraduate
year: 1
prereqs: [C1]
math3: []
physics3: [physics3:F1]
pages: 300
fields: ["Biophysics", "Systems Biology"]
status: planned
```

**Why read it.** How many bacteria live on you? How long does a protein need to cross a cell? Could one bacterium fill the Earth in two days? You can answer such questions with an envelope, a pencil and a few numbers that you know by heart. This volume teaches that skill: name the factors, guess each one with honest limits, multiply, and say how wrong the answer can be. Then it teaches the second half, which most books leave out: where a number comes from, in which organism and under which condition someone measured it, and why two good papers can differ by ten times.

**Milestone.** Take one number about life from the news. Estimate it from your own factors in five minutes, find the primary measurement, and write one page that gives the value, the organism, the condition, the range and your verdict.

**Chapters.** Part I, The tools. 1 The ladder of sizes: how small is a cell? From a water molecule (0.3 nm) and a ribosome (about 25 nm) to *Escherichia coli* (about 2 µm), a human hair, a cat and a blue whale, each step ten times the last. 2 Honest digits: is 37.2 trillion better than 30 trillion? Units, powers of ten, significant digits, and a range in place of a false precision. 3 The envelope: how do you estimate what nobody told you? Split into factors, take the geometric mean of a low and a high guess, and check from a second direction. 4 Rules of thumb: which twenty numbers are worth learning by heart? A small set, each with its organism and condition. Part II, Inside the cell. 5 Counting molecules: how many is one nanomolar? About one molecule in the volume of one *E. coli* cell, so chance matters. 6 Crowds: how full is a cell? Proteins, ribosomes, water and the space between them. 7 Surface and volume: why is no cell as large as a football? The volume grows as the cube and the supply surface as the square; flat, long and folded cells escape. 8 The slow walk: why does a nerve cell need motors? The time of diffusion grows with the square of the distance: seconds for 10 µm and more than a thousand years for one metre, for the same protein. 9 The speed of making: how can *E. coli* divide in 20 minutes when a copy of its DNA takes about 40? It starts the next copy before the last one ends. Part III, The body. 10 Power: how much energy do you use at rest? About 100 watts, and per kilogram thousands of times more than the Sun. 11 Cells and passengers: do bacteria outnumber your cells ten to one? No: about 38 trillion bacteria and 30 trillion human cells in a reference man of 70 kg, and the story of how a rough guess became a fact. 12 Growth: could one bacterium fill the Earth in two days? 132 doublings say yes, and food, waste and space say never. 13 Genomes: does a bigger genome make a more complex animal? Genes, base pairs and the onion that has far more DNA than you. Part IV, The planet and the source. 14 The weight of life: what weighs more, all wild mammals or all people? The census of 2018 gives about 550 gigatonnes of carbon in all life, and people about ten times the wild mammals. 15 Size and pace: why does a mouse live fast? Rates against body mass, a line on two logarithmic axes, and the debate on its slope (theory in L18). 16 Where a number comes from: who measured it? The path from a table to the first paper, and how a row enters the number file of this handbook.

**Pictures.** The opening plate: a ladder of twelve living things and molecules, one panel for each factor of ten, with a scale bar in every panel. Strip of six panels: an estimate of the leaves on one tree, from a twig to the crown. An *E. coli* cell drawn from measured counts of proteins, ribosomes and DNA. A cube cut into 8 and then 64 cubes, with the surface shown for each. Tracks of random walks after 1, 4 and 16 steps of time. The chromosome of *E. coli* with nested replication forks. A human figure of 38 and 30 blocks, bacteria and cells, with red blood cells in their own colour. The tree of biomass on Earth as areas. Metabolic rate against mass from shrew to elephant on two logarithmic axes. A number card, taken apart: value, range, organism, condition, method, source. A chart that shows the same quantity in five papers.

**Labs.** At home: duckweed counted each day, to find a doubling time (lab 35 of 41-experiments.md); mark and recapture with beans, as an estimate that you can check by a full count (lab 34); the length of onion cells against a printed scale (lab 11). New labs for the list: estimate the leaves on a tree or the grains in a jar before you count a sample, and score the error as a ratio; potato cubes of 1, 2 and 3 cm in food colour, cut open after an hour, to compare the depth of colour with the size (nothing from the lab is eaten). Data labs: the size and mass of ten proteins from files of the Protein Data Bank (CC0); gene counts and genome sizes of twenty species from Ensembl. BioNumbers serves as a pointer: the reader copies the identity number, goes to the primary paper and cites both, because the site shows no open licence for a bulk copy.

**Simulations.** `fermi`: draws each factor of an estimate from a log-normal range and multiplies; check: the variance of the logarithm of the product equals the sum of the variances of the logarithms of the factors. `walk`: a molecule on a random walk in one, two or three dimensions, from `sims/lib/walk`; check: the mean squared displacement is 2dDt in d dimensions. `cubes`: a body cut or grown with a fixed shape; check: a cube cut into 8 equal cubes doubles its surface, and a sphere has a surface to volume ratio of 3/r. `doubling`: growth without a limit; check: after n doublings the count is exactly 2 to the power n times the start.

**Sources.** Ron Milo and Rob Phillips, *Cell Biology by the Numbers* (Garland Science, 2016), with a free draft on the web site of the authors. Rob Phillips, Jane Kondev, Julie Theriot and Hernan Garcia, *Physical Biology of the Cell*, second edition (Garland Science, 2012). Knut Schmidt-Nielsen, *Scaling: Why Is Animal Size So Important?* (Cambridge, 1984). Yinon Bar-On, Rob Phillips and Ron Milo, "The biomass distribution on Earth", PNAS (2018).

**Lean.** For bodies of one shape, the ratio of surface to volume falls as 1/L (Th100). The mean squared displacement of Brownian motion grows in proportion to time (Th99). Two bases for each amino acid give 16 words, which is too few for 20 amino acids, and three give 64 (Th54). The geometric mean of a low and a high limit is the midpoint on a logarithmic scale.

**Links.** Needs C1, and the estimates and dimensions of physics3:F1. Opens F5. The file of numbers that starts here serves every volume: A2 for the body, G3 for genomes, L6 for the planet. The theory of diffusion is in F8 and the theory of scaling in L18.

### F2 Chemistry for Biology

```yaml
code: F2
title: Chemistry for Biology
slug: chemistry-for-biology
shelf: F
level: undergraduate
year: 1
prereqs: [S16]
math3: [math3:S18]
physics3: []
pages: 460
fields: ["Biochemistry"]
status: planned
```

**Why read it.** You are mostly water, a handful of elements and a great many weak attractions. This is a complete first course in general chemistry in which every idea starts from a living thing: the iron in blood, the salt in a tear, the fizz of a cut potato in peroxide, the acid in a stomach. The usual course asks a biology student to wait a year for the first cell. Here atoms, moles, gases, energy, rates, equilibrium, acids and redox appear when a question about life needs them, and no step is skipped. The reader needs school chemistry at the level of S16 and logarithms.

**Milestone.** Calculate the pH of blood from its carbon dioxide and hydrogencarbonate, predict what fast and slow breathing do to it, and make a safe kitchen buffer whose behaviour matches the calculation.

**Chapters.** Part I, Matter. 1 The elements of life: why these atoms? Protons, isotopes and mass, and why carbon, hydrogen, oxygen and nitrogen make about 96 percent of the mass of a body. 2 Electrons and the table: why does sodium give and chlorine take? Shells, orbitals in pictures, and trends across the periodic table. 3 Bonds: what holds two atoms together? Ionic and covalent bonds, sharing that is not equal, and bond energies: to break a bond always costs energy. 4 Shape: why is water bent? Electron pairs that keep apart, polar molecules and drawings on paper that stand for shapes in space. 5 Weak forces: why does DNA hold and yet open? Hydrogen bonds, charge, van der Waals contacts and the push of water on oil. 6 Water: what makes it a good home? Heat, surface, ice that floats, and the shell of water around an ion. Part II, Amounts and change. 7 The mole: how do you count what you cannot see? Moles, molar mass, concentration and dilution of a medicine or a medium. 8 Balance: where does the mass of a tree come from? Equations, limiting reactants and the carbon dioxide in wood. 9 Gases: how does oxygen reach the blood on a high mountain? Gas laws, partial pressure and gases that dissolve. 10 Heat: how much energy is in a peanut? Enthalpy, calorimetry and the sum of steps. 11 Direction: why do things happen by themselves? Entropy as a count of arrangements, free energy, and a coupled reaction that pays for another. 12 Rates: why does milk last longer in the cold? Rate laws, half-life, activation energy and what a catalyst does. Part III, Balance in solution. 13 Equilibrium: is a system at rest when nothing seems to change? Two rates that are equal, the constant K, and the reply of a system to a change. 14 Acids and bases: what does one step of pH mean? Ten times in hydrogen ions, strong and weak acids, pKa. 15 Buffers: why does lemon juice not kill you? The Henderson-Hasselbalch equation, and blood as an open system in which the lungs remove one partner. 16 Redox and metals: what do rust, breathing and haemoglobin share? Electrons that move, potentials, cells, and metal ions held by ligands.

**Pictures.** The opening plate: the elements of a human body as areas, with the mass of each in a body of 70 kg. The periodic table coloured by role in life. Water drawn as formula, sticks, space-filling model and charge map, side by side, with a note on what each one hides. A strip of five panels: salt that dissolves, ion by ion, with its shell of water. Two strands of DNA with their hydrogen bonds from Protein Data Bank entry 1BNA. A ledger of ATP hydrolysis with water and all bonds broken and made, to show that the products gain and that no bond "releases" its energy by breaking. The oxygen of the air as a column against height, from the sea to Everest. Two boxes of gas with their arrangements counted. An energy path with and without a catalyst. Curves of a weak acid with strong base, with the half point marked. The carbon dioxide and hydrogencarbonate of blood between tissue and lung, in six panels. The haem group with its iron and oxygen from entry 1HHO.

**Labs.** At home: the pH of sauerkraut or yoghurt against time (lab 38 of 41-experiments.md); peroxide and yeast, where the first rate falls with dilution (lab 28); a phone as a colorimeter with a food dye, to see that colour follows concentration (lab 29). New labs for the list: an indicator from red cabbage, tested on lemon juice, water and baking soda solution, with the rule never to mix cleaning products; baking soda and vinegar under a loose balloon, to find the limiting reactant; a buffer of vinegar and baking soda that resists drops of lemon juice, compared with plain water. Data labs: partial pressure and saturation tables from published studies of haemoglobin; distances of hydrogen bonds measured in 1BNA from the Protein Data Bank; the elements in food from the public files of NHANES. Strong acids, strong bases, metals in acid and organic solvents stay in films and data, because a kitchen has no hood.

**Simulations.** `twoways`: particles that switch between forms A and B; check: at equilibrium the ratio B to A is the ratio of the two rate constants, and the count of B is binomial. `titrate`: solves the full charge balance of a weak acid with a base; check: with no acid and no base the result is the square root of Kw, which is pH 7.00 at 25 °C for Kw = 1.0 × 10^-14. `boxes`: gas particles in two halves of a box; check: the chance that all N are on one side is 2 to the power 1 - N. `halflife`: random decay of N nuclei; check: the mean number left after n half-lives is N divided by 2 to the power n. `bloodgas`: the open carbon dioxide buffer; check: with fixed hydrogencarbonate, a doubled partial pressure lowers the pH by log10(2), about 0.30.

**Sources.** Paul Flowers, Klaus Theopold, Richard Langley and William Robinson, *Chemistry 2e* (OpenStax, 2019), open text. Peter Atkins, Loretta Jones and Leroy Laverman, *Chemical Principles*, seventh edition (2016). Free course: MIT OpenCourseWare, Principles of Chemical Science.

**Lean.** The equation of a weak acid has exactly one positive root for the hydrogen ion. At the half point of the ideal buffer equation, pH equals pKa. A linear chain of reversible steps has one steady state with detailed balance. A set of atoms and reactions keeps the atom counts, because each count is a left null vector of the reaction matrix (Th61).

**Links.** Needs S16 and math3:S18 (exponentials and logarithms). Opens F3 and L6. Uses in life: breathing in A3, membranes in C2, enzymes in M1. The molecular theory of energy and rates returns in F8.

### F3 Organic Chemistry for Biology

```yaml
code: F3
title: Organic Chemistry for Biology
slug: organic-chemistry-for-biology
shelf: F
level: undergraduate
year: 1
prereqs: [F2]
math3: []
physics3: []
pages: 400
fields: ["Biochemistry"]
status: planned
```

**Why read it.** The smell of spearmint and the smell of caraway come from the same atoms, joined in the same order. One molecule is the mirror image of the other, and your nose can tell. Organic chemistry is the study of such shapes and of the ways in which they change. Many students fear it as a list of reactions. This complete first course shows that a cell uses a short list of moves again and again: a pair of electrons goes to a place that is poor in electrons. The reader learns to follow the electrons with curved arrows, first in small molecules and then in fats, sugars, proteins and DNA.

**Milestone.** Take one step of metabolism that you have never seen, name the groups, mark the electron-rich and electron-poor atoms, draw the arrows from start to product, and say what an enzyme would have to do to make it fast.

**Chapters.** Part I, Shapes. 1 Carbon: why is life built on this atom? Four bonds, chains, rings and double bonds. 2 Reading the drawings: how can a zigzag be a molecule? Skeletal formulas, from ethanol to cholesterol. 3 Functional groups: which part of a molecule does the work? Alcohols, amines, acids, thiols, phosphates and carbonyls, each with a molecule of the body. 4 Chains that turn: why does fat bend? Rotation, the chair of glucose, and the kink of a *cis* double bond in olive oil. 5 Left and right: why does life use one hand? Mirror forms, how to name them, and the case of thalidomide, whose two forms change into each other in the body. 6 Acids and bases again: when does a group carry charge? pKa, resonance and the charge of an amino acid at pH 7. Part II, Moves. 7 The curved arrow: where do the electrons go? Nucleophiles, electrophiles, and rules that forbid a wrong arrow. 8 Substitution: how does a methyl group change its owner? One step or two, inversion, and the methyl donor SAM. 9 Elimination and addition: how are double bonds made and used? Water that leaves and returns in the breakdown of fat. 10 The carbonyl group: why is this the busiest place in biochemistry? Addition to aldehydes and ketones, and the ring of glucose. 11 Acyl transfer: how do you make and cut an ester or an amide? Fats, peptides, penicillin and aspirin, which passes its acetyl group to an enzyme. 12 Carbon beside a carbonyl: how do cells join carbon to carbon? Enols, the aldol step of sugar breakdown and the thioester of coenzyme A. 13 Nitrogen and aromatic rings: what makes a flat ring stable? Imines, vitamin B6, and the bases of DNA. 14 Redox and radicals: what does NADH carry? A hydride, the flavins, and how vitamin E stops a chain reaction in a membrane. Part III, The molecules of life. 15 Sugars, fats, peptides and nucleotides: what do four families share? Small units, loss of water, and phosphate bonds that are stable for years and yet can be cut. 16 Who is it? How do chemists prove a structure? Mass, infrared light and nuclear magnetic resonance, with one unknown solved from its spectra.

**Pictures.** The opening plate: the two forms of carvone in a mirror, with spearmint and caraway beside them. One molecule of glucose in six drawings, from formula to space-filling model. A gallery of functional groups on real molecules, one colour for each group. Butane in rotation with its energy curve. A left and a right glove at a chiral binding site. A page of correct and wrong curved arrows with the reason for each. Strip of five panels: substitution with inversion, like an umbrella in the wind, with a note on where the picture stops. Aspirin and the serine that it changed, from Protein Data Bank entry 1PTH. Penicillin joined to PBP2a, a target protein of a resistant *Staphylococcus aureus*, from entry 1MWT. Strip of six panels: glucose that opens and closes its ring. Strip of five panels: the aldol step that cuts a sugar in two. The spectra of one small unknown, read peak by peak.

**Labs.** At home: leaf pigments on a coffee filter, where polarity decides the distance (lab 26 of 41-experiments.md); amylase from malt flour, which cuts the bonds between sugars (lab 27). New labs for the list: build ten molecules from modelling clay and sticks, and test each pair for mirror images; compare the smell of spearmint and caraway seeds from the kitchen shelf, with a blind test; compare how butter and olive oil melt, and explain it with *cis* bonds. Data labs: count chiral centres in twenty medicines with RDKit, from structures drawn by the reader; bond lengths of a peptide group measured in lysozyme, entry 1LYZ, to see that the bond is between single and double. Reactions with organic solvents, strong acids and reactive reagents stay in films and published spectra, because a home has no hood.

**Simulations.** `butane`: rotation about one bond with a Boltzmann choice of state; check: with 3.8 kJ/mol between the forms, the share of the *anti* form at 25 °C is 1/(1 + 2 exp(-E/RT)), about 70 percent. `mirror`: two mirror forms that change into each other with rate constant k; check: the excess of one form falls as exp(-2kt). `isomers`: lists the carbon skeletons of an alkane; check: 2, 3, 5 and 9 skeletons for 4, 5, 6 and 7 carbon atoms. `inversion`: substitution by one step or by two; check: a pure one-step path turns every centre, and equal attack from both sides leaves no excess.

**Sources.** John McMurry, *Organic Chemistry*, tenth edition (OpenStax, 2023), open text. Jonathan Clayden, Nick Greeves and Stuart Warren, *Organic Chemistry*, second edition (Oxford, 2012). John McMurry and Tadhg Begley, *The Organic Chemistry of Biological Pathways*, second edition (2016).

**Lean.** A molecule with n stereocentres has at most 2 to the power n stereoisomers. The small counts of carbon skeletons are a finite check on trees in which no atom has more than four neighbours. A reflection has determinant -1, so no rotation does the same job, but a set of points in one plane equals its mirror image after a rotation. The excess of one mirror form decays as an exponential.

**Links.** Needs F2. Opens M1. Its moves return in M2 (pathways), M4 (chemical tools), M5 (how enzymes speed them up), M15 (natural products) and H2 (medicines).

### F4 Experiments and Statistics

```yaml
code: F4
title: Experiments and Statistics
slug: experiments-and-statistics
shelf: F
level: undergraduate
year: 1
prereqs: [S25]
math3: [math3:S22]
physics3: []
pages: 420
fields: ["Systems Biology", "Scientific Communication and Education"]
status: planned
```

**Why read it.** Two pots of beans, one with fertiliser. The fed plants are taller. Is it the food, the light at the window, or luck? Living things differ from each other even when you treat them the same, so biology needs a way to see an effect through the variation. This is a complete first course in that skill, from the first question to the written report. It begins with design, because no calculation rescues a bad experiment. The border with Math 3.0 is exact: math3:S22 gives the school tools that the reader needs, math3:P2 proves why the tests and intervals work, and this volume teaches how to choose units, collect the data, pick a method, check it and say what the result does and does not show in living things.

**Milestone.** Plan an experiment of your own, write the analysis down before the first measurement, do it at home, and report the effect with its interval, a figure that shows every point, and one honest paragraph on what could be wrong.

**Chapters.** Part I, Design. 1 A fair question: what would change your mind? From curiosity to a question that data can answer. 2 Compare: what would have happened anyway? Controls, blanks and known positives, with the scurvy trial of James Lind in 1747. 3 Chance as a tool: why toss a coin for each pot? Randomisation, blocks and blind measurement. 4 The unit: are 300 cells from three mice 300 or 3? Biological replicates, repeats of one measurement, and pseudoreplication, a common fault. 5 Taking a sample: why did the street count miss the shy birds? Random samples and biased ones. Part II, Seeing. 6 Look first: what can one good graph show? Every point, the median, the spread, and why a bar can hide two groups. 7 Variation is the news: what is a standard deviation? The spread of living things, which no larger sample removes. 8 How sure are you? The standard error, which shrinks with the root of n, and the confidence interval, with a rule: every error bar says what it is. Part III, Deciding. 9 The shuffle: could luck alone do this? A test by permutation, before any formula. 10 The p value: what does it say, and what does it not say? Two kinds of error, and why "not significant" is not "no effect". 11 Two groups: how large is the difference? The t test, paired designs, effect sizes with intervals. 12 Counts: is 5,474 to 1,850 three to one? The binomial, the chi-square test and the peas of Mendel. 13 Many groups: what if there are six fertilisers? Analysis of variance, blocks, factors that act together, and the price of many tests. 14 Lines: does the leaf grow with the light? Regression, residuals, correlation and the third cause behind both. 15 How many? Power, and why small studies that "work" exaggerate the effect. 16 The honest report: what do you write when it failed? The plan made in advance, the notebook, missing data, and a report that a stranger can repeat.

**Pictures.** The opening plate: two rows of bean plants, labelled only A and B, with the question "is it the food?". Strip of six panels: from a tray of pots to a random plan with blocks. Three mice, each with a hundred cells, coloured by mouse, beside the same points in one colour. Four very different data sets with the same mean and the same bar. A hundred confidence intervals from one population, with those that miss it marked. A histogram of shuffled differences, with the real difference as a line. A curve of power against sample size for three sizes of effect. The table of the peas of Mendel as he printed it, redrawn. Residual plots of a good fit and of three bad ones. A funnel of many small studies, with the published ones darker. A figure from a paper, redrawn in an honest form, before and after.

**Labs.** At home: seeds in light, dark and salt, with a random plan and a written prediction (lab 21 of 41-experiments.md); ruler drop reaction time, where hands of one person are paired data (lab 19); the smallest weight difference you feel (lab 32); fast plants in two generations with a chi-square test (lab 36). Outside: quadrats on two lawns, with places drawn by random numbers (lab 18). Data labs: the beaks of Darwin's finches from Dryad, 10.5061/dryad.g6g3h (CC0), before and after a drought; the seed counts of Mendel, typed from the paper; blood pressure in the public files of NHANES, where the survey design changes the interval. Other people take part only with the consent page.

**Simulations.** `shuffle`: all ways to divide the data into two groups; check: with 5 against 5 different values, complete separation gives a two-sided p of 2/252, about 0.008, and no smaller value is possible. `coverage`: many samples from a normal population; check: the t interval holds the true mean in 95 percent of runs for every sample size. `pseudo`: animals with many cells each; check: the variance of the mean grows by the factor 1 + (m - 1)r, for m cells for each animal and correlation r inside an animal. `peek`: a test after each of five equal batches; check: with no real effect, a nominal 5 percent test gives about 14 percent false alarms. `peas`: counts from a 3 to 1 cross; check: the mean of the chi-square statistic is exactly 1 for two classes.

**Sources.** Michael Whitlock and Dolph Schluter, *The Analysis of Biological Data*, third edition (2020). Graeme Ruxton and Nick Colegrave, *Experimental Design for the Life Sciences*, fourth edition (Oxford, 2016). Mine Çetinkaya-Rundel and Johanna Hardin, *Introduction to Modern Statistics*, second edition (OpenIntro, 2024), open text. Stanley Lazic, Charlie Clarke-Williams and Marcus Munafò, "What exactly is N in cell culture and animal experiments?", PLOS Biology (2018), who found pseudoreplication in nearly half of the studies in their sample.

**Lean.** The mean of n independent measurements has variance s²/n. The permutation test never exceeds its nominal rate of false alarms when the labels are exchangeable. The formula 1 + (m - 1)r follows from the variance of a sum. For a table of two classes the chi-square statistic is the square of the standardised count. The law of the chi-square statistic itself is not in Mathlib (Th119 is hard), so the text uses it as a cited result.

**Links.** Needs S25 and math3:S22. Opens F6, F7, F17, G4, H4, L1 and N2. Models with several levels are in F14, large research plans in F16, and causes without experiments in F20.

### F5 Mathematical Models in Biology

```yaml
code: F5
title: Mathematical Models in Biology
slug: mathematical-models-in-biology
shelf: F
level: undergraduate
year: 2
prereqs: [F1]
math3: [math3:N1]
physics3: []
pages: 420
fields: ["Systems Biology", "Ecology"]
status: planned
```

**Why read it.** In 1927 Kermack and McKendrick wrote three short equations and showed that an epidemic can end before everybody has been infected. No microscope could show this. A model is an argument in which every assumption is visible, so you can test it, break it and learn from the break. This volume teaches the craft: tell the story, draw the boxes, write the equation, check the units, run it, fit it to data and say where it is wrong. Math 3.0 teaches calculus, differential equations and probability, and proves the theorems (math3:C23). Here every model meets measurements from living things, and a model that fails is part of the lesson.

**Milestone.** Choose a set of data on something that lives, build two models that disagree about the mechanism, fit both, and name the measurement that could decide between them.

**Chapters.** Part I, Growth. 1 What a model is for: is a wrong map useful? A sketch, a prediction, an explanation, and the choice of what to leave out. 2 Discrete steps: how does a population go from this year to the next? Maps, fixed points and when they are stable. 3 Rates: what does an equation of change say in words? Exponential growth and decay, a medicine that leaves the blood, and units as the first test. 4 Limits: why does growth stop? The logistic curve on yeast, and other curves that fit as well. Part II, Dynamics. 5 Phase lines and planes: can you see the future without solving the equation? Arrows, nullclines and stability. 6 Binding and enzymes: why does a rate level off? Fast and slow steps, the curve of Michaelis and Menten, and the Hill curve. 7 Switches: how can a cell remember? Two stable states and a history that decides. 8 Rhythms: why do some systems never settle? Delay, feedback and limit cycles. 9 Two species: who controls whom? Predators, competitors, and why the neutral cycles of the simplest model are not a good theory of the hare. 10 Epidemics: when does an outbreak begin and when does it end? The threshold, the peak and the final size. 11 The spike: how does a nerve fire? The reasoning of Hodgkin and Huxley in 1952, step by step. Part III, Chance and space. 12 Small numbers: why do identical cells differ? Random birth and death, and extinction by luck. 13 Space: how fast does an invasion move? Diffusion with growth, fronts, and spots from two diffusing substances. Part IV, Models meet data. 14 Fitting: which parameters can the data tell you? Least squares, likelihood and parameters that no data can separate. 15 Criticism: how do you try to break your own model? Residuals, new data, sensitivity, and a rival with a different mechanism. 16 A model that others can run: what must you share? Code, units, versions and the BioModels archive.

**Pictures.** The opening plate: one outbreak drawn four times, as dots, a table, boxes with arrows, and equations. Cobweb diagrams for a fixed point that attracts and one that repels. Yeast counts with a logistic curve and two rivals that fit as well. A phase plane with nullclines, drawn in four steps. Strip of six panels: a switch that is pushed up and does not come back on the same path. The predator and prey cycle as a loop and as two waves. An epidemic with its susceptible, infected and recovered groups as stacked areas. The voltage of a spike with sodium and potassium conductance under it. Twenty random runs of a small population around the mean curve. A spreading front at five times. A valley of fits, long and flat, where two parameters trade against each other. Residuals that show a pattern, with the assumption that failed.

**Labs.** At home: duckweed growth with a fit of r and K (lab 35 of 41-experiments.md), and the same data against a curve without a limit; a yeast growth curve from photos (lab 40); an enzyme curve from peroxide and yeast (lab 41). A new lab for the list: hot tea that cools, as a first equation of change with a known answer. Data labs: load model BIOMD0000000020, the Hodgkin and Huxley nerve, from BioModels (CC0) and repeat one figure of the paper; the hare cycle from Dryad, 10.5061/dryad.684s1 (CC0), against three models; the original rates of Michaelis and Menten from 1913, typed from the tables.

**Simulations.** The shared package `sims/lib/kinetics` starts here. `logistic`: growth to a limit; check: the numerical curve agrees with the closed solution, and the error of the fourth-order method falls 16 times when the step is halved. `birthdeath`: molecules made at rate k and lost at rate g each, by the Gillespie method; check: at steady state the mean and the variance both equal k/g. `predprey`: the equations of Lotka and Volterra; check: the known conserved quantity stays constant within the error of the method. `outbreak`: susceptible, infected, recovered; check: the final share z obeys z = 1 - exp(-R0 z), so z is about 0.80 for R0 = 2 when almost all start susceptible. `front`: diffusion with logistic growth; check: the speed approaches 2 times the root of rD. `trade`: births and deaths fitted to a mean growth curve; check: only the difference of the two rates is fixed by the data.

**Sources.** Leah Edelstein-Keshet, *Mathematical Models in Biology* (SIAM Classics, 2005). James Murray, *Mathematical Biology I: An Introduction*, third edition (Springer, 2002). Sarah Otto and Troy Day, *A Biologist's Guide to Mathematical Modeling in Ecology and Evolution* (Princeton, 2007). Hiroki Sayama, *Introduction to the Modeling and Analysis of Complex Systems* (2015), open text.

**Lean.** The logistic equation has its closed solution, which stays between 0 and K (Th64). The Lotka-Volterra equations keep a quantity constant (Th65). The final size equation has a positive solution exactly when R0 is above 1 (Th75). A fixed point of a map is stable when the slope there is below 1 in size (Th72). Concentrations that start nonnegative stay nonnegative under mass action (Th60). The ratio of the doses for 90 and 10 percent of a Hill curve is 81 to the power 1/n (Th57).

**Links.** Needs F1 and math3:N1. Opens F8, F14, C4, E2, H9, L2, N7 and T1. Theorems: math3:C23. Epidemics in depth are in H9, populations in L2 and L7, cell circuits in T1.

### F6 Programming for Biologists

```yaml
code: F6
title: Programming for Biologists
slug: programming-for-biologists
shelf: F
level: undergraduate
year: 2
prereqs: [F4]
math3: []
physics3: []
pages: 360
fields: ["Bioinformatics", "Systems Biology"]
status: planned
```

**Why read it.** In 2021 Abeysooriya and colleagues scanned 11,117 papers that came with gene lists in spreadsheets. In 30.9 percent of them the spreadsheet had turned some gene names into dates or numbers. A short program would not have done this, and it would have left a record of each step. This volume teaches programming from zero to a reader who has never written a line. The first language is Go: it is small, its tools check your work, and one file runs everywhere. The examples are living things from the first hour: a genome to read, a table of leaves, a population that drifts. At the end the reader can also read the Python and R of other people, because most published code in biology uses them.

**Milestone.** Write a program with tests that reads a public data set, answers one biological question, draws the figure, and gives the same result on the computer of a stranger.

**Chapters.** Part I, First steps. 1 Hello, cell: what is a program? Install, run, change one word, read the error. 2 Names and numbers: how do you store a mass or a name? Values, types, units in names, and why 0.1 + 0.2 surprises you. 3 Choices and loops: how do you treat ten thousand seeds the same way? 4 Functions: how do you say a thing once? Small parts with one job each. 5 Many things: where do you keep a list of species? Slices, maps and structs. 6 Tests: how do you know that it is right? A test before the code, a known answer, and what to do when it fails. Part II, Data of life. 7 Files and tables: what is inside a data file? Text, columns, missing values, and a table where each row is one observation. 8 Sequences: how do you read a genome? FASTA, reverse strand, counts of bases, codons and translation. 9 Quality: how sure is each letter? FASTQ, quality scores and what to discard. 10 Pictures of data: how do you draw a figure by program? Axes, all points, colours that every reader can tell apart. Part III, Simulated life. 11 Dice: how can a computer be random and yet repeat itself? Seeds, samples and a bootstrap interval. 12 A small world: what happens when each cell follows a rule? Grids, agents and the danger of a rule that you did not mean to write. 13 Speed: why does it take all night? Counting steps, better data structures, and work in parallel. Part IV, With other people. 14 Reading Python: what does this notebook do? The same analysis in Python, with its tables and arrays. 15 Reading R: what does this model formula mean? Data frames, plots and the tilde. 16 Leaving a trail: could you run it again in five years? Version control, fixed versions, licences, and a machine that writes code for you, whose work you test like any other.

**Pictures.** The opening plate: one gene name before and after a spreadsheet opened it. Strip of six panels: a loop that walks along a strand of DNA, letter by letter. Memory drawn as boxes for a slice, a map and a struct. A codon wheel beside the table that the program uses. A plot of quality along a set of reads. The same data drawn badly and well, with the changes in code. A grid of cells at five times with its rule printed below it. A chart of running time against size for two methods. One analysis in Go, Python and R in three columns, with equal steps on equal lines. A tree of versions with a mistake and its repair.

**Labs.** At home: photograph dye solutions of known strength and read them with your own program (lab 29 of 41-experiments.md); type your own counts of species and area from a park and let the program fit the line (lab 45). Data labs: the genome of phage lambda, 48,502 base pairs, from GenBank, with its base content along the strand and its open reading frames; the table of Darwin's finches from Dryad (CC0), cleaned by a program that writes down each decision; records of one common bird from GBIF, with the licence of every record; a small public set of FASTQ reads of a harmless organism from the European Nucleotide Archive.

**Simulations.** `codons`: the shared package `sims/lib/seq` reads and translates; check: all 64 codons give 61 amino acid codons and 3 stops, and the reverse complement taken twice returns the start. `frames`: open reading frames in random sequence; check: with equal bases the mean number of codons up to and including the first stop is 64/3. `drift`: a gene in a population of fixed size; check: a neutral variant is fixed with a chance equal to its first frequency. `bootstrap`: resamples a data set; check: the variance of the resampled mean tends to the sample variance (divisor n) over n. `grid`: the Game of Life as a cellular automaton; check: a glider returns to its shape after 4 steps, moved by one cell in each direction.

**Sources.** Alan Donovan and Brian Kernighan, *The Go Programming Language* (Addison-Wesley, 2015). Hadley Wickham, Mine Çetinkaya-Rundel and Garrett Grolemund, *R for Data Science*, second edition (O'Reilly, 2023), free to read online. Greg Wilson and colleagues, "Good enough practices in scientific computing", PLOS Computational Biology (2017). Mandhri Abeysooriya and colleagues, "Gene name errors: Lessons not learned", PLOS Computational Biology (2021).

**Lean.** The reverse complement is its own inverse. The genetic code maps 64 codons to 21 meanings, so it cannot be injective (Th54). The number of differences between two sequences of equal length is a distance (it is in Mathlib as the Hamming distance), and edit distance is a metric (Th47). The mean of a neutral gene frequency does not change from one generation to the next.

**Links.** Needs F4. Opens G3, E3, F14 and N7. Alignment, assembly and search belong to G5. The simulations of the whole handbook use the habits of this volume.

### F7 Laboratory Methods

```yaml
code: F7
title: Laboratory Methods
slug: laboratory-methods
shelf: F
level: undergraduate
year: 2
prereqs: [M1, F4]
math3: []
physics3: []
pages: 420
fields: ["Molecular Biology", "Biochemistry", "Cell Biology"]
status: planned
```

**Why read it.** Nobody has seen a protein kinase at work with bare eyes. We know it from bands on a gel, dots on a plot and peaks on a chart. So every sentence in a modern biology book rests on a method, and every method can mislead. In 2017 Horbach and Halffman found 32,755 papers that reported work on cells of the wrong line. This volume explains how the common methods work, which physical fact each one uses, what a good result looks like and what a false one looks like. It is a book for reading and judging evidence. It is not a bench manual: a reader who wants to do this work joins a teaching laboratory, a job or a community laboratory.

**Milestone.** Take three figures from an open paper, say for each what was measured, name the control that supports it, and find one control that you miss.

**Chapters.** Part I, Before the experiment. 1 From sample to number: what lies between a cell and a graph? The chain of steps, and an error that can enter at each. 2 Controls: how do you catch a method that lies? Blanks, positive and negative controls, loading controls and blind reading. 3 Knowing your material: is this the right cell and the right mouse? Cell lines, strains, contamination and identity tests. 4 Safe and correct: who may do what, and where? Risk assessment as an idea (depth in F11). Part II, Taking apart. 5 Spinning: how do you sort by size and density? Centrifuges and gradients. 6 Columns: how do you fish one protein from thousands? Charge, size, affinity and a tag. 7 Gels: why does DNA line up by length? Electrophoresis of DNA and protein. 8 Light: how do you count molecules that you cannot see? Absorbance, fluorescence and the law of Beer and Lambert. Part III, Nucleic acids. 9 Copying: how does one molecule become a billion? The idea of PCR, quantitative PCR, and why a trace of contamination matters. 10 Joining: how do you move a gene? Cloning as a concept, with a harmless reporter gene, and how the result is confirmed. 11 Reading: how do you sequence? The method of Sanger, short reads, long reads and their different errors. 12 Interfering: how do you ask what a gene does? Knockout, knockdown, rescue, and side effects of the tool (depth in G11). Part IV, Proteins and cells. 13 Antibodies: what does the stain really bind? Western blot, ELISA and immunostaining, and the knockout control. 14 Weighing: how does mass spectrometry name a protein? Fragments, databases and false matches. 15 One cell at a time: how do you count cell types? Flow cytometry and gates, and a first look through the microscope (depth in F13). 16 Reading a methods section: could you repeat it? The missing details, and what to ask.

**Pictures.** The opening plate: one claim, "protein X rises after treatment", traced back to a photo of a blot, a gel, a tube and a cell. Strip of six panels: the cycles of PCR, with the two strands in two colours. A gel read lane by lane, with ladder, blank and controls. A blot with its loading control, and the same blot cut in a misleading way. A column with three proteins that leave at three times. Curves of quantitative PCR for a tenfold dilution series. An ELISA well in section. The dots of a flow cytometer with gates drawn in order. A mass spectrum of a peptide with its fragments named. Green fluorescent protein from Protein Data Bank entry 1EMA. A map of the errors of short and long reads. A family tree of cell lines, with a wrong label found by its genetic profile.

**Labs.** At home: a dye gel in agar with batteries, never mains current (lab 37 of 41-experiments.md); a phone as a colorimeter, with a calibration line and its error (lab 29); pigments on a coffee filter as a first chromatogram (lab 26). Club labs only, with the idea and data but no protocol: the barcode of a plant by PCR (lab 49) and the change of a harmless teaching strain (lab 50). Data labs: qualities of raw reads from the European Nucleotide Archive; antibody pictures of one protein in the Human Protein Atlas, with the validation notes; peptides of one protein predicted from its UniProt sequence and compared with a published spectrum. Work with human samples, unknown microbes and radioactivity is explained and never set as a task.

**Simulations.** `cycles`: copies with a chance p at each round; check: the mean after n rounds is (1 + p) to the power n times the start, and at p = 1 a tenfold dilution costs 3.32 cycles. `drops`: molecules spread by chance over many small wells; check: the share of empty wells is exp(-m) for a mean of m, so half empty means m = 0.69. `spin`: force in a centrifuge; check: the relative force is 1.118 × 10^-5 times the radius in cm times the square of the turns per minute. `beer`: light through layers that each absorb a share; check: absorbances add, and twice the path gives twice the absorbance. `match`: peptides scored against real and reversed databases; check: with random spectra the two databases win equally often.

**Sources.** Andreas Hofmann and Samuel Clokie (editors), *Wilson and Walker's Principles and Techniques of Biochemistry and Molecular Biology*, eighth edition (Cambridge, 2018). Bruce Alberts and colleagues, *Molecular Biology of the Cell*, seventh edition (2022), the chapters on methods. Serge Horbach and Willem Halffman, "The ghosts of HeLa", PLOS ONE (2017). Riham Ayoubi and colleagues, eLife (2023), who tested 614 commercial antibodies: more than half failed in at least one use.

**Lean.** The expected number of copies after n rounds with chance p is N(1 + p) to the power n. The share of empty wells for a Poisson number of molecules is exp(-m). Absorbance adds over layers, because the logarithm turns a product into a sum. The value of a positive result rises with the share of true cases (Th116). Whether an antibody binds its target is not a question for Lean.

**Links.** Needs M1 and F4. Opens F13, F16, G11, M4 and T2. Methods for structures are in M7, sequence analysis in G3 and G5, images in F13.

### F8 Physical Chemistry for Biology

```yaml
code: F8
title: Physical Chemistry for Biology
slug: physical-chemistry-for-biology
shelf: F
level: undergraduate
year: 3
prereqs: [M1, F5]
math3: []
physics3: [physics3:T1]
pages: 400
fields: ["Biophysics", "Biochemistry"]
status: planned
```

**Why read it.** A boiled egg does not go back. A red blood cell in pure water bursts. Behind these facts stands one idea: molecules move at random, and the state that can be made in the most ways wins, unless energy pays for another. Physical chemistry turns this idea into numbers that you can test. The reader comes with calculus, models and thermal physics. The volume builds free energy, binding, charge, rates and spectra from counts of molecules, always with a protein, a membrane or a strand of DNA as the example.

**Milestone.** Take a measured binding curve and a melting curve of one protein, fit both, and explain every parameter as a statement about single molecules.

**Chapters.** Part I, Energy and chance. 1 Counting states: why does ink spread? Microstates, entropy and the Boltzmann factor on a molecule with two shapes. 2 Free energy: which way does a reaction go in a cell? Standard and real free energy, with ATP far from its equilibrium. 3 Chemical potential: why does water enter a root? Concentration, activity, osmotic pressure. 4 Water and oil: why do proteins hide their greasy parts? The entropy of water and the change of heat capacity. Part II, Equilibria of large molecules. 5 Binding: what does Kd mean? One site, two sites, competition, and the mistake of a probe that is too concentrated. 6 Working together: why does haemoglobin load in the lung and unload in the muscle? Two states, four sites, and the Hill slope. 7 Melting: how stable is a protein? Folding as two states, melting of DNA, and calorimetry. 8 Charge in salt water: why does salt hold DNA together? Screening and the Debye length, less than one nanometre in a cell. 9 Membranes: where does a voltage come from? The potentials of Nernst and Donnan. Part III, Motion and rates. 10 Diffusion: how long does a messenger need? The laws of Fick and Einstein, and life in a crowd. 11 Rates: what does the temperature do? Arrhenius, the transition state, and a rate that doubles in ten degrees. 12 Meeting: how fast can two molecules react? The limit set by diffusion and by electric steering. 13 Accuracy: how does a cell make fewer errors than binding allows? Proofreading paid for with energy. 14 Self-assembly: why do soaps, membranes and droplets form? Critical concentration and phase separation. Part IV, Light and spin. 15 Spectra: what does colour tell? Absorption, fluorescence and energy transfer as a ruler of a few nanometres. 16 Spin and scattering: how do you study a protein in water? The ideas of nuclear magnetic resonance and light scattering (structures in M3 and M7).

**Pictures.** The opening plate: an egg white before and after heat, with folded and tangled chains beside it. A ladder of energy levels with molecules spread over it at two temperatures. A binding curve on a linear and on a logarithmic axis, with the molecules drawn at three points. Haemoglobin without and with oxygen, the latter from Protein Data Bank entry 1HHO. A melting curve with the share of folded molecules drawn under it. A cloud of ions around a strand of DNA at low and high salt. Strip of five panels: ions that cross a membrane until the voltage stops them. An energy curve along a reaction, with and without catalysis. Tracks of a molecule in free water and in a crowd. Two dyes at 2, 5 and 10 nm, with the light that passes between them. A phase diagram with droplets drawn in each region.

**Labs.** At home: the point of no change of potato in salt water, turned into an osmotic pressure (lab 15 of 41-experiments.md); the first rate of peroxide and yeast at three safe temperatures between cold and warm tap water, plotted as Arrhenius did, with the warning that the enzyme fails when hot (lab 28); a food dye that spreads in still water and in gelatine, with a phone camera, as a new lab. Data labs: binding constants of one enzyme and its inhibitors from BRENDA (CC BY), with the conditions of each; the melting temperature of short DNA predicted from published nearest-neighbour values; ion concentrations of the squid axon and the Nernst potentials from them. Strong denaturants and lasers stay in films and data.

**Simulations.** `twostate`: a molecule that jumps between two shapes; check: the ratio of the times equals the Boltzmann factor of the energy difference. `bind`: receptors and ligands without the simple approximation; check: the exact quadratic solution tends to L/(L + Kd) when the receptor is far below Kd. `donnan`: ions and a trapped charge; check: both ions give the same Donnan potential at the positive root. `crowd`: a walk among obstacles; check: with no obstacles the mean squared displacement is 6Dt in space. `fret`: energy transfer between two dyes; check: the efficiency is one half at the Förster distance and falls as 1/(1 + (r/R0)^6). `proof`: selection with n discard steps; check: in the slow limit the error tends to f to the power n + 1.

**Sources.** Ken Dill and Sarina Bromberg, *Molecular Driving Forces*, second edition (Garland Science, 2010). Peter Atkins and Julio de Paula, *Physical Chemistry for the Life Sciences*, second edition (Oxford, 2011). Rob Phillips and colleagues, *Physical Biology of the Cell*, second edition (2012). Free course: MIT OpenCourseWare 5.08J, Biological Chemistry II.

**Lean.** Donnan equilibrium with a fixed charge has exactly one positive solution (Th87). Zero flux with drift and diffusion gives the Nernst potential (Th85). The two-state model of Monod, Wyman and Changeux has a Hill slope of at most n (Th58). Proofreading with n discard steps cannot beat f to the power n + 1 (Th59). A flow in proportion to a difference makes free energy fall or stay the same.

**Links.** Needs M1, F5 and physics3:T1. Opens C3, F13, M3, M4, M5 and T5. Noise in cells is in T5 and T7, condensates in M13, and nerve signals in N1.

### F9 History of Biology

```yaml
code: F9
title: History of Biology
slug: history-of-biology
shelf: F
level: undergraduate
year: 2
prereqs: [E1]
math3: []
physics3: []
pages: 340
fields: ["Scientific Communication and Education", "Evolutionary Biology", "Genetics"]
status: planned
```

**Why read it.** In Edinburgh in 1826 a young student paid for lessons in how to preserve birds. The student was Charles Darwin. The teacher was John Edmonstone, a man born into slavery in Guyana. Most books name only the student. This volume tells how people came to know what the other volumes state: what they saw, what they believed before, what they got wrong and who was left out. It also tells of harm: people sterilised by law, sick men left without treatment, plants and bodies taken without asking. The reader who knows the path of an idea can judge better how firm it is.

**Milestone.** Tell the story of one discovery in ten pages or ten minutes: the question, the evidence, the people who were left out, and the harm or good that came of it, with a primary source for each main claim.

**Chapters.** Part I, Looking. 1 Healers, farmers and hunters: what did people know before there was a word for biology? Knowledge of plants, animals and seasons on every continent. 2 Bodies: how did people learn that blood goes round? Galen, Ibn al-Nafis on the passage through the lung, and Harvey who counted. 3 Small things: what did Hooke and Leeuwenhoek see? The first microscopes and the doubt that met them. 4 Names: who was allowed to name? Linnaeus, the travels of Maria Sibylla Merian, and the enslaved and Indigenous people whose knowledge was used. Part II, Big ideas. 5 Deep time and descent: how did Darwin and Wallace reach one idea? The evidence, the gap about inheritance, and the critics. 6 Cells and germs: does life come from dirt? Cell theory, Pasteur, Koch, and Yersin in Hong Kong in 1894. 7 Peas and chromosomes: why was Mendel read so late? Mendel, Nettie Stevens and sex chromosomes, Morgan's flies. 8 Molecules: how did we learn what a gene is? Avery, the photograph by Franklin and Gosling, the double helix, the code. Part III, Harm. 9 Eugenics: how did a science serve cruelty? *Buck v. Bell* in 1927, the German law of 1933 and over 400,000 people sterilised, and the scientists who took part. 10 Bodies used: who paid for the knowledge? Anarcha, Lucy and Betsey, Tuskegee, Guatemala, and Henrietta Lacks. 11 Science under command: what did Lysenko destroy? Vavilov, his seed collection, and his death in prison in 1943. Part IV, Near to us. 12 Medicine from many places: whose cure is it? Onesimus and inoculation in Boston in 1721, Tu Youyou and artemisinin, and Vietnamese work on malaria. 13 Genomes and machines: what changed when biology became big? From the genome projects to protein prediction. 14 How to do history: how do you know what happened? Letters, notebooks, silence in the archive, and the myth of the lonely genius.

**Pictures.** The opening plate: a bench in Edinburgh with a bird, a student and John Edmonstone at the centre, marked as a reconstruction. Hooke's cork and one of Merian's plates, from open scans. A map of the voyages of specimens, with the people who carried and kept them. Two finches with Darwin's first and later words about them. Strip of five panels: Harvey's sum of the blood in one hour. Mendel's table redrawn as a chart. Chromosomes of a mealworm as Stevens drew them. The X-ray photograph of DNA explained line by line. A family chart from a eugenic pamphlet, with its errors marked. A time line of consent, with harm above and rules below. A chart of who signed the papers and who is thanked at the end.

**Labs.** At home: repeat Hooke's step with an onion skin, draw before you read, and compare with a classmate (lab 11 of 41-experiments.md); count your own resting pulse and make Harvey's sum with it (lab 7). New lab for the list: interview an older person about plants, animals or illness in their youth, with consent and a written record. Data labs: the counts that Mendel printed in 1866, tested for a fit that is too good, as Fisher did, with the later answers to Fisher; letters in the Darwin Correspondence Project, read as evidence for one date; old plates and descriptions in the Biodiversity Heritage Library, with the licence of each scan. Photographs of victims are not used as decoration, and accounts of harm carry a note before they start.

**Simulations.** `toogood`: many honest gardens of peas and one that stops at the wished result; check: the chi-square statistic of a true model with k classes has mean k - 1 exactly. `fluctuation`: the test of Luria and Delbrück from 1943; check: if mutations came only after contact, variance would equal the mean. `priority`: many workers on one question; check: when n equal workers find the answer at random times, each is first with chance 1/n. `harvey`: heart strokes in one hour; check: 70 strokes a minute of 70 millilitres give 294 litres.

**Sources.** Jan Sapp, *Genesis: The Evolution of Biology* (Oxford, 2003). Michel Morange, *The Black Box of Biology* (Harvard, 2020). Daniel Kevles, *In the Name of Eugenics* (Harvard edition, 1995). Susan Reverby, *Examining Tuskegee* (North Carolina, 2009). Open primary sources: Biodiversity Heritage Library and Darwin Correspondence Project.

**Lean.** Little support, because history is not a proof. Two small results fit: the mean of the chi-square statistic is k - 1 under the model, and Mendel's ratios follow from the rule that each parent gives one of its two factors at random (from the theorem list of G1).

**Links.** Needs E1. Opens F10. The science of each story lives in its own shelf: E1 and E2 for descent, G1 for Mendel, M2 for DNA. The rules that followed the harm are in F11.

### F10 Philosophy of Biology

```yaml
code: F10
title: Philosophy of Biology
slug: philosophy-of-biology
shelf: F
level: undergraduate
year: 3
prereqs: [F9]
math3: []
physics3: []
pages: 320
fields: ["Evolutionary Biology", "Scientific Communication and Education"]
status: planned
```

**Why read it.** "The heart is there to pump blood." Everybody says this, yet no heart ever had a plan. So what does the word "for" mean in biology? In 2012 a large project gave a function to 80 percent of the human genome, and in 2013 a group of evolutionary biologists answered that this used the word wrongly. The data were not in doubt. The word was. This volume takes the words that carry the most weight in biology (function, gene, species, fitness, individual, cause) and tests each one on real cases. Each chapter starts with an organism, not with a philosopher.

**Milestone.** Take one published argument about genes, function or species, write down its steps, find the step that rests on a word and not on data, and rewrite it so that it can be tested.

**Chapters.** Part I, Explaining. 1 What counts as an explanation? A nerve cell explained by a law, by parts and by history. 2 Laws and accidents: does biology have laws? The square of size, Mendel's exceptions and the role of chance. 3 Models: how can a false model teach us something true? Rabbits, lynx and infinite populations. 4 Evidence: what would make you give up this idea? Prediction, rival ideas, and weak tests that cannot fail. Part II, Darwin's words. 5 Function: what is a heart for? What selection kept, what a part does now, and the debate about the genome. 6 Fitness: is "survival of the fittest" a circle? Chance to leave offspring against the number that came. 7 Adaptation: is every trait there for a reason? Byproducts, drift and how to test a story. 8 Units of selection: who gains, the gene, the bee or the hive? The Price equation as shared arithmetic, and what the dispute is still about. Part III, Things. 9 Species: is a species real or a box that we drew? Breeding, descent, bacteria and hybrids. 10 Individuals: how many organisms are in this aspen wood? Clones, lichens, a cow and its microbes. 11 Genes: what is a gene now? From a factor to a stretch of DNA to a use in a network. 12 Life: could you write a definition? Viruses, seeds, fire and machines. Part IV, Us. 13 Nature and nurture: what does "genetic" mean? Heritability, and why it does not say what can be changed. 14 Race and human variation: what do the genes show and not show? Variation within and between groups, ancestry, and social categories. 15 Minds and morals: does evolution tell us what is good? 16 Values in science: where do they belong? Choice of question, cost of an error, and who decides.

**Pictures.** The opening plate: a heart, a heart-shaped stone and a pump, with one question. The same nerve cell drawn as an equation, a machine and a family tree. Two overlapping circles for what a part does and what it was kept for, with real cases placed in them. Coins of two shapes that fall by chance, for fitness as a tendency. A wood of aspen above the ground and one root system below. A ring of gull or salamander populations on a map. A gene drawn in the styles of 1910, 1960 and today. Strip of four panels: two fields, two seed lots, and why heritability inside each says nothing about the gap between them. A chart of human genetic variation within and between groups. An argument map with its weak step marked.

**Labs.** At home: sort 30 leaves or buttons into "species" with a friend, each alone, then compare the rules (lab 6 of 41-experiments.md gives the leaves); measure bean seedlings from one bag in rich and poor light and split the variation (lab 21). New lab for the list: keep a diary for one week of each "for" and "so that" about living things in news and talk, and rewrite five of them. Data labs: the tracks of one gene in the ENCODE portal, asking what each signal can and cannot show; records of a ring species in GBIF with the limits of the sample; variation within and between human groups from published tables of the 1000 Genomes Project, summed and never at the level of a person.

**Simulations.** `fields`: seed lots with equal genes in two soils; check: if genotypes have the same mean in both lots, the gap between the fields comes only from the soil, even when heritability is 1 inside each field. `price`: groups of helpers and others; check: the change of the mean equals the covariance term plus the transmission term, to the last digit. `spandrel`: a trait that rides on another; check: with no effect of its own it still changes by the genetic covariance times the selection on the other trait. `clusters`: people on a smooth line of ancestry; check: a program told to find k groups gives k groups, also when there are none.

**Sources.** Peter Godfrey-Smith, *Philosophy of Biology* (Princeton, 2014). Samir Okasha, *Philosophy of Biology: A Very Short Introduction* (Oxford, 2019). Kostas Kampourakis and Tobias Uller (editors), *Philosophy of Science for Biologists* (Cambridge, 2020). The free *Stanford Encyclopedia of Philosophy*. Dan Graur and colleagues, Genome Biology and Evolution (2013), for the dispute about function.

**Lean.** The Price equation is an identity: it holds for any population, so it cannot by itself decide a dispute about groups. Variance splits into a part within groups and a part between groups. A relation "can breed with" need not be transitive, and a ring of three populations is the counterexample. The meaning of the words is not a question for Lean.

**Links.** Needs F9. Opens F17 and X3. The biology of species is in E7, units of selection in E8, heritability in G10, and human variation in E5. The ethics of using these ideas is in F11.

### F11 Bioethics and Biosafety

```yaml
code: F11
title: Bioethics and Biosafety
slug: bioethics-and-biosafety
shelf: F
level: undergraduate
year: 2
prereqs: [G1]
math3: []
physics3: []
pages: 320
fields: ["Scientific Communication and Education", "Genetics", "Microbiology"]
status: planned
```

**Why read it.** In November 2018 a researcher in China announced the birth of twins whose genes he had edited as embryos. Scientists in many countries condemned it, and a Chinese court sent him to prison in 2019. How does a field decide such a thing, and who has a seat at the table? This volume is about work with living things: what may be done, who agrees, who carries the risk, and how people stay safe. It covers patients, animals, seeds, genetic data, microbes and engineered life. It treats biosafety and the misuse of biology as history, law and debate. By rule it holds no method that would help anyone to do harm.

**Milestone.** Read a short study plan as a committee member, name the people, animals and places that carry risk, and write a fair decision with reasons and with the changes you ask for.

**Chapters.** Part I, Thinking it through. 1 A hard case: what do you do when two good things pull apart? The parts of a moral argument, with one real case kept all through the chapter. 2 Tools for judging: results, duties, justice and care, and what each one misses. 3 Never again: where do the rules come from? Nuremberg, Helsinki and Belmont, as answers to real harm (history in F9). Part II, People. 4 Yes, no and not now: what makes consent real? Understanding, freedom, children, and samples kept for years. 5 Genes and privacy: can a genome be anonymous? Re-identification, relatives, insurance, and what happens when a company with your data fails. 6 Editing people: body cells or embryos? The case of 2018, treatment against inheritance, and who decides for the unborn. 7 The start and the end of life: how do people of different beliefs live under one law? Embryos, organs, brain death, told with care. Part III, Other living things. 8 Animals: when may an animal be used? Replace, reduce, refine, and how a committee counts pain. 9 Seeds, herds and wild places: who gains and who bears the risk? Modified crops, gene drives as a question of consent, and return of lost species. 10 Whose biodiversity? The Nagoya Protocol, Indigenous rights to data, and a fair share. Part IV, Safety and misuse. 11 Working safely: how does a laboratory stay out of the news? Risk assessment, levels of containment as an idea, and the accidents that changed the rules. 12 A ban on disease as a weapon: what does the Biological Weapons Convention of 1972 say, and why is it hard to check? 13 Research that could be misused: who weighs it? The debate on gain-of-function research, its arguments on both sides and the rules of today. 14 New powers: what should not be built? Mirror life and the warning of 2024, screening of DNA orders, and artificial intelligence, as questions of policy. Part V, Acting. 15 Speaking up: what can a student do? Reporting a worry, protection, and honest talk with the public.

**Pictures.** The opening plate: one table with a patient, a mouse, a farmer, a scientist and an empty chair. Time line of harms above and rules below, from 1900 to 2026. A consent form with its hard words replaced. A family tree that shows how one person's DNA test tells about cousins. The three questions about animals as a flow chart. A map of the parties to the Nagoya Protocol. The levels of containment as four rooms, drawn for the idea and not as a plan. Strip of five panels: a study plan on its way through a committee. A chart of trust in several countries from open surveys, with the wording of the question. A left and a right hand beside a left and a right amino acid.

**Labs.** At home: write a consent page for a lab with friends, such as the ruler drop, and test whether a reader can say it back (lab 19 of 41-experiments.md); make a risk table for one kitchen activity: what can go wrong, how likely, how bad, what do you change. New lab for the list: run a committee of five people on an invented study plan, with roles drawn by lot. Data labs: the free records of approved and stopped trials in ClinicalTrials.gov, read for who took part; the numbers of animals used each year in one country, from its official report; the state of a treaty from the United Nations pages. Everything about dangerous microbes stays with laws, reviews and history.

**Simulations.** `whois`: names removed from a table of genetic markers; check: the chance that k independent markers with two equally common forms agree in two unrelated people is (3/8) to the power k, so for 30 markers it is about 1.7 × 10^-13. `screen`: a test for a rare condition; check: with 1 percent affected, sensitivity 90 percent and specificity 95 percent, about 15 of 100 positive results are true. `fair`: places in a trial given by lot; check: each of n people has a chance of k/n, whatever the order. `sample`: fewer animals by a better design; check: when each treated animal has a partner from the same litter and the correlation is r, each group needs only 1 - r times as many animals.

**Sources.** Tom Beauchamp and James Childress, *Principles of Biomedical Ethics*, eighth edition (Oxford, 2019). World Health Organization, *Laboratory Biosafety Manual*, fourth edition (2020), free, for the idea of risk assessment. World Health Organization, *Global guidance framework for the responsible use of the life sciences* (2022), free. National Academies, *Heritable Human Genome Editing* (2020), free to read. The text of each law is quoted with its date, because rules change: the volume is checked every December.

**Lean.** The value of a positive test rises with the share of true cases, and the formula is exact (Th115, Th116). The chance of a match over independent markers is the product of the chances. A lot gives each person the same chance. Whether a thing is right is not a theorem.

**Links.** Needs G1. Opens D7, F16, G11 and T2. History is in F9, the governance of biosecurity in X6, gene drives in X8, trials in H12. The authors answer the five policy questions of 41-experiments.md for each chapter of Part IV.

### F12 Everyday Biology

```yaml
code: F12
title: Everyday Biology
slug: everyday-biology
shelf: F
level: undergraduate
year: 1
prereqs: []
math3: []
physics3: []
pages: 320
fields: ["Scientific Communication and Education", "Physiology", "Microbiology"]
status: planned
```

**Why read it.** Why does a cut apple turn brown? Why do you feel tired at three in the afternoon? Should you keep the rest of the antibiotics? You meet biology before breakfast and all day long, and nobody asks whether you studied it. This book is for a reader with no background at all: a parent, a cook, a gardener, somebody who left school long ago. Each chapter starts at a place that you know and ends with something you can do or judge better. There are no formulas that you must follow, and each new word comes after the thing it names. The book explains how bodies work. It is not medical advice: for your own health, ask a doctor, a nurse or a pharmacist.

**Milestone.** Take one health headline from this week, find what was measured, in whom, and against what, and explain at the kitchen table how much it should change.

**Chapters.** Part I, In the kitchen. 1 Bread, yoghurt and pickles: who works in the dough? Yeast and bacteria that people have kept for thousands of years. 2 The brown apple: why does food change? Enzymes, air, lemon and cold. 3 Safe to eat? What do cooling, heating and washing hands do, and why can a smell not tell you? 4 What food becomes: where does the rice go? Sugar, fat, protein, fibre, and why one food is never "super". Part II, Outside the door. 5 A pot on the window: what does a plant want? Light, water, air at the roots. 6 Under the garden: who eats the leaves? Worms, fungi, compost. 7 Visitors: is this insect a friend? Bees, wasps, mosquitoes and standing water. 8 Weeds, lawns and street trees: who lives in a city? Part III, Animals at home. 9 The dog that was a wolf: how do you change an animal? Choice of parents over many generations, and what it can cost the animal. 10 What does the cat see? Senses that are not ours. Part IV, Your own body. 11 Sleep: why do you lie down each night? The clock, light, age, and a kind word for bad sleepers. 12 Move, breathe, sweat: what changes on the stairs? 13 A cold, a fever: what is your body doing? Viruses, bacteria, and why antibiotics do not help against a cold. 14 Vaccines and medicines: how do they work, and how do we know? A trial told in one page, side effects included. 15 It runs in the family: what do genes decide? Risk, chance, tests by post, and ages of life. Part V, In the news. 16 Is it true? Seven questions for any headline: who, how many, compared with what, how big, who paid, who repeated it, what now.

**Pictures.** The opening plate: one house cut open, with a living thing at work in each room. Strip of six panels: dough from flour to loaf with the yeast enlarged beside it. An apple half with lemon and half without, at four times. A plate of real food with its parts, no crown on any of them. A flower pot in section with air, water and roots. A life of a mosquito in a bucket, day by day. A row of dogs with one wolf ancestor. A street as a person sees it and as a dog may sense it. A night of sleep as a line with its stages. A cold day by day, with virus, defence and how you feel. One hundred small people, with those helped and those harmed by a medicine, for honest risk. A headline taken apart with coloured pens.

**Labs.** At home, each with things that you have: yeast and sugar in a bottle with a balloon (lab 14 of 41-experiments.md); a brown apple with lemon, salt water and nothing, looked at and never tasted (new lab for the list); seeds in light, dark and salt (lab 21); tea bags in the soil (lab 23); taste with a closed nose (lab 8); your pulse on the stairs (lab 31); your week as a clock, with your normal sleep (lab 47). Data lab without a computer: a table of a real vaccine trial, printed in the book, from which you find the effect with four numbers. A second one: the sales and the risks of a "super food", from two public tables. The book explains why nobody opens a mouldy jar, stops a medicine because of a page, or gathers mushrooms with an app.

**Simulations.** All of them run on the web page with one or two sliders. `dough`: yeast that doubles; check: with a doubling time of 2 hours, 8 hours give 16 times as many. `hundred`: one hundred people with and without a medicine; check: a risk that falls from 4 to 3 in 100 is a fall of one quarter and also of 1 in 100. `luck`: ten thousand lucky charms tested with no effect; check: one in twenty looks useful at the usual limit of 5 percent. `bucket`: mosquitoes with and without the bucket emptied each week; check: if the young need more than 7 days to grow, none leaves.

**Sources.** Harold McGee, *On Food and Cooking* (Scribner, 2004). Steven Woloshin, Lisa Schwartz and Gilbert Welch, *Know Your Chances* (University of California, 2008), free to read on the NCBI Bookshelf. Rob Dunn, *Never Home Alone* (Basic Books, 2018). For health facts: the pages of the World Health Organization, with the date on which we read them.

**Lean.** Little support, and the book does not mention Lean. Two small sums have proofs that the web page can show to the curious: growth by doubling, and a relative fall against an absolute fall.

**Links.** Needs no other volume: each word is explained again. It opens no volume. It points onward: microbes to B1, plants to P1, sleep to N12, nutrition to H5, evidence to F4 and H12.

### F13 Microscopy and Imaging

```yaml
code: F13
title: Microscopy and Imaging
slug: microscopy-and-imaging
shelf: F
level: graduate
prereqs: [F7, F8]
math3: []
physics3: [physics3:E3]
pages: 420
fields: ["Cell Biology", "Biophysics", "Bioengineering"]
status: planned
state: 2026-12
```

**Why read it.** Two dots of green light 150 nanometres apart look like one dot in a normal light microscope. For more than a century this seemed to be a wall. Then people learned to switch molecules on a few at a time, or to swell the sample like a sponge, and the wall fell. A micrograph is a measurement, not a photo: it has a scale, a noise and an error. This volume teaches the reader to choose a microscope for a question, to know what the image can show, and to turn it into numbers that hold.

**Milestone.** Take an open image set of cells, measure one quantity with an error, and show with a control that the result does not come from the microscope or from your program.

**Chapters.** Part I, Light. 1 Making an image: how does a lens turn a cell into a picture? Waves, aperture and the smallest blur. 2 Contrast: how do you see a thing made of water? Phase, interference and dark field. 3 Colour that glows: why does a green protein shine? Dyes, filters, bleaching, bleed from one colour to the next. 4 Slices: how do you look inside? Confocal, two-photon and light-sheet microscopes. 5 Living samples: when does the light do the harm? Dose, and proof that the cell is well. Part II, Beyond the blur. 6 Beating the limit: how can you see 20 nanometres with light? Structured light, depletion, single molecules, expansion. 7 Electrons: what does a cell look like at one nanometre? Staining, sections, volumes, frozen cells. 8 Whole bodies: how do you see through skin? Ultrasound, X-rays, magnetic resonance, and clearing of tissue. Part III, Numbers from images. 9 Pixels: what does a camera count? Photons, noise, sampling, saturation, file formats. 10 Finding cells: where does one cell end? Thresholds, watersheds and learned segmentation, with a score. 11 Motion and meetings: do these two proteins touch? Tracks, colocalisation and its false friends. 12 Making it honest: could another person repeat it? Blind choice of fields, the cell or the animal as the unit, metadata, fair figures.

**Pictures.** The opening plate: one cell in eight microscopes, at one scale. Two dots that come together, with the curve of light below. Strip of six panels: single molecules that blink, and the image that grows from them. A sample before and after swelling, with the scale bar in both. A map of resolution, depth, speed and dose. The same field with good, low and too much exposure, with histograms. A segmentation with its hits and misses in two colours. A plot of cells coloured by the animal that they come from.

**Labs.** At home: a phone with a clip-on lens and a ruler, to measure the size of onion cells with an error (lab 11 of 41-experiments.md). Data labs: nuclei in a set from the BioImage Archive, counted by threshold and by a trained model and scored against people; a study in the Image Data Resource read for its metadata, with its licence checked; raw frames of a particle in EMPIAR (CC0), averaged with and without alignment. Lasers, fixatives and patient images stay data labs, with open and consented sets only.

**Simulations.** `blur`: two point sources; check: the first dark ring lies at 0.61 λ/NA, which is 227 nm for 520 nm light and an aperture of 1.4. `blink`: localised molecules; check: without background the error falls as the width of the spot over the square root of the photons. `camera`: photons and pixels; check: the variance equals the mean for a perfect counter. `noiseface`: pure noise aligned to a picture; check: without alignment the mean of n noise images fades as one over the square root of n; with alignment the picture appears although it was never there.

**Recent research.** Known: Balzarotti and colleagues (Science, 2017) localised molecules to about 1 nanometre with MINFLUX, and Reinhardt and colleagues (Nature, 2023) reached below a nanometre on DNA structures built for the test. Known: Chen, Tillberg and Boyden (Science, 2015) swelled samples and reached a resolution of about 70 nanometres. Known: programs for segmentation now work across many kinds of cell, and Metrics Reloaded (Nature Methods, 2024) shows how a wrong score can hide a bad result. Open: how well labels a few nanometres long report the place of the protein in a living cell. Open: how to know that a restored image shows the sample and not the training set (F19).

**Sources.** Douglas Murphy and Michael Davidson, *Fundamentals of Light Microscopy and Electronic Imaging*, second edition (Wiley, 2012). Pete Bankhead, *Introduction to Bioimage Analysis*, free online. Christopher Schmied and colleagues, "Community-developed checklists for publishing images and image analyses", Nature Methods (2024). Samuel Lord and colleagues, "SuperPlots", Journal of Cell Biology (2020).

**Lean.** The mean of n independent measurements with the same variance has 1/n of that variance, which is the root of the law for localisation. For a Poisson count the variance equals the mean. The overlap scores of Dice and Jaccard rank two segmentations in the same order, because one is a rising function of the other. Limits of a real lens are physics and stay in Physics 3.0.

**Links.** Needs F7, F8 and physics3:E3. Opens F19. Atomic structures are in M7, wiring diagrams in N10, tissue slides in H22.

### F14 Statistical Modelling for Biology

```yaml
code: F14
title: Statistical Modelling for Biology
slug: statistical-modelling-for-biology
shelf: F
level: graduate
prereqs: [F5, F6]
math3: [math3:P2]
physics3: []
pages: 450
fields: ["Bioinformatics", "Ecology", "Epidemiology", "Systems Biology"]
status: planned
state: 2026-12
```

**Why read it.** A laboratory measures 1,000 cells from three treated and three normal mice. Is the sample 2,000 or six? In 2021 Squair and colleagues showed that methods that forget this question can report hundreds of changed genes where nothing changed. Living data come in nests: cells in animals, plants in plots, visits in patients. This volume teaches models that respect the nest, count data as counts and say how unsure they are. The mathematics of estimation is in Math 3.0. Here the work is to write a model that tells the story of how the data came to be, and to try hard to break it.

**Milestone.** Write, fit and check a multilevel model of a real data set, compare it with one rival, and report the effect in units that a biologist can use.

**Chapters.** Part I, One layer. 1 The story of the data: what made these numbers? Simulate first, then fit. 2 Lines: what does "holding the rest equal" mean? Regression, contrasts, interactions. 3 Counts and yes or no: why not a straight line? Poisson, binomial and links. 4 Too much spread: what if counts jump more than chance? Overdispersion and extra zeros. Part II, Nests. 5 Many small groups: how can weak plots learn from strong ones? Partial pooling. 6 The unit: is it the cell, the mouse or the cage? Pseudoreplication and design. 7 Change in time: what if today depends on yesterday? Growth curves, repeated measures, time series. 8 Place and kinship: what if neighbours and cousins resemble each other? Part III, Belief and doubt. 9 Priors: how do you say what you knew before? Bayesian fits, prior checks. 10 Computing: did the chain arrive? Sampling and its warnings. 11 Checking: what would the model never produce? Comparison of models by prediction. Part IV, Hard data. 12 What is missing: why did these animals drop out? Missing values, detection, measurement error. 13 Thousands of questions: how many of these genes are false finds? False discovery rate, shrinkage. 14 Telling it: what can the reader do with this number? Effects, intervals and one honest figure.

**Pictures.** The opening plate: six mice, with their cells as coloured dots, seen once as 2,000 and once as six. A model as a graph beside the sentence and the code. Strip of five panels: group means pulled toward the shared mean. Residuals of a good and a bad fit. A chain that has settled and one that has not. Data beside twenty sets made by the model. A chart of false finds by method. An effect in its own units, with an interval and a line for "too small to matter".

**Labs.** At home: tree girths on several streets, fitted with streets as groups (lab 10 of 41-experiments.md); a ruler drop with many tries by few people, with consent (lab 19). Data labs: leaf traits with species and plots from a Dryad set (CC0); single cells of several donors from CZ CELLxGENE, fitted once by cell and once by donor; counts of common birds by place and year from an open survey. Data about patients come only as open summary tables.

**Simulations.** `nest`: cells in animals with no true effect; check: with 50 cells for each animal and a correlation of 0.2 inside an animal, the variance of the mean is 10.8 times the simple value. `pool`: many groups; check: with known variances the best weight on the group's own mean is t²/(t² + s²/n), where t² is the variance between groups. `spread`: counts from a rate that itself varies; check: a gamma rate with shape k gives variance m + m²/k. `many`: thousands of tests, all null; check: Bonferroni at 5 percent keeps the chance of any false find at 5 percent or less.

**Recent research.** Known: Squair and colleagues (Nature Communications, 2021) found that analysis at the level of the animal or donor avoids many false finds in single-cell data. Known: Gould and colleagues (BMC Biology, 2025) gave the same ecological data to many teams and received widely different effects, and the ratings of reviewers did not explain the spread. Open: how to report the doubt that comes from the choice of model and not from the data. Open: when shrinkage across genes or species helps one group and hides another.

**Sources.** Richard McElreath, *Statistical Rethinking*, second edition (CRC, 2020). Andrew Gelman, Jennifer Hill and Aki Vehtari, *Regression and Other Stories* (Cambridge, 2020), free as PDF for personal use. Susan Holmes and Wolfgang Huber, *Modern Statistics for Modern Biology* (Cambridge, 2019), free online.

**Lean.** For n equally correlated values the variance of the mean is s²(1 + (n - 1)r)/n. With known variances, the weighted mean with weights in proportion to the inverse variance has the least variance among unbiased weighted means. The variance of a mixture is the mean of the variances plus the variance of the means. A Bonferroni bound is the union bound of Mathlib.

**Links.** Needs F5, F6 and math3:P2. Opens B11, E9, F15, F20, G10, H12, L9 and N6. Cause and effect are the subject of F20.

### F15 Machine Learning for Biology

```yaml
code: F15
title: Machine Learning for Biology
slug: machine-learning-for-biology
shelf: F
level: graduate
prereqs: [F14]
math3: [math3:C12]
physics3: []
pages: 430
fields: ["Bioinformatics", "Systems Biology", "Genomics"]
status: planned
state: 2026-12
```

**Why read it.** In 2002 Ambroise and McLachlan looked at programs that told tumours apart from the activity of a few genes, with an error near zero. The genes had been chosen with all samples in view, also those kept for the test. When the choice was made without the test samples, the error was no longer zero. The same mistake, called leakage, is still common: Kapoor and Narayanan (Patterns, 2023) counted 17 fields and 294 papers. Machine learning has also given biology real gains, first of all in protein structure. This volume teaches both skills: how to build a model that learns from living data, and how to find out that it has learned nothing.

**Milestone.** Build a model for one biological prediction, test it against an honest baseline on data split by family, laboratory or patient, and publish the result also when the baseline wins.

**Chapters.** Part I, Learning. 1 Guessing well: what is a prediction worth? Error on data that nobody has looked at. 2 The simplest rival: can you beat the mean, the nearest neighbour or a line? 3 Too good: what happens when a model learns the noise? Fit, penalty, validation. 4 The split: which data are truly new? Kin proteins, repeated patients, batches, time, and eight kinds of leakage. 5 The score: why is 99 percent right useless for a rare disease? Balance, calibration, thresholds. Part II, Models. 6 Trees and forests: how do many weak rules make a strong one? 7 Maps of many dimensions: what do the islands in this plot mean? Components, clusters, and pictures that mislead. 8 Networks: how does a machine learn from error? Layers and gradients, from zero in Go. 9 Images: how does a filter find an edge or a nucleus? 10 Sequences: how can a model read protein and DNA? Masks, attention, embeddings. 11 Models that make new examples: how do you test a molecule that nobody has seen? Harmless proteins, laboratory proof, misuse as a question of policy. Part III, Trust. 12 Shortcuts: did it learn the disease or the hospital? 13 Looking inside: does an explanation explain? Attribution, controls, cause against pattern. 14 Reporting: what must a reader know? Data, split, baseline, failures, cost, and who is not in the data.

**Pictures.** The opening plate: a wall between training and test data, with eight holes in it, each named. Two learning curves that part. The same set split at random and by protein family, with the two scores. One table of predictions read at three thresholds. A decision tree beside the forest. A plot in two dimensions made four times from the same data. A network with one signal and its error going back. An X-ray with the mark of the hospital that the model used. A bar chart in which a line beats a deep model.

**Labs.** At home: sort leaves with a rule of your own and test the rule on leaves from another street (lab 6 of 41-experiments.md). Data labs: stability or activity of variants of a harmless protein, from a published scan whose licence has been read, with random and grouped splits; cell types from CZ CELLxGENE with whole donors held out; species in photographs from iNaturalist, filtered by licence and with people and places removed, with a later year as the test. No task trains or fine-tunes a model on pathogens, toxins or persons.

**Simulations.** `leak`: random labels and thousands of random features; check: the honest accuracy is one half, while choosing features before the split gives much more. `kin`: families of near copies; check: with exact copies in both halves, nearest neighbour is perfect even for random labels. `mean`: a prediction by the mean; check: on the training set its R² is exactly 0. `grad`: a small network; check: the computed gradient equals the numerical one to rounding. `rare`: a disease in 1 of 100; check: "nobody is ill" has accuracy 99 percent and finds no patient.

**Recent research.** Known: AlphaFold 2 (Jumper and colleagues, Nature, 2021) predicted many protein structures near experimental accuracy in a blind test. Known: Bernett and colleagues (Briefings in Bioinformatics, 2024) found that predictions of protein interactions from sequence fell to chance once leakage was removed. Known: Ahlmann-Eltze and colleagues (Nature Methods, 2025) found that none of seven models beat simple baselines on the effect of gene changes. Debated: Adduri and colleagues (Cell, 2026) report a model, State, that beats its baselines on larger sets, and a preprint of 2026 by Denvis finds that the answer depends on the score. Open: which data and which score would show that a model of a cell has learned causes.

**Sources.** Gareth James and colleagues, *An Introduction to Statistical Learning* (Springer, 2021 and 2023), free online. Sean Whalen and colleagues, "Navigating the pitfalls of applying machine learning in genomics", Nature Reviews Genetics (2022). Joe Greener and colleagues, "A guide to machine learning for biologists", Nature Reviews Molecular Cell Biology (2022). Ian Walsh and colleagues, "DOME", Nature Methods (2021).

**Lean.** The mean is the constant that gives the least squared error, so it is the honest zero of R². Expected squared error splits into noise, bias squared and variance. No processing of the data can add information about the label (Th113, near `klDiv_map_le` in Mathlib). A model that never says "ill" has an accuracy equal to the share of healthy people.

**Links.** Needs F14 and math3:C12. Opens F19, G12, G14 and M10. Cause is in F20. The volume has a named reader for the content policy before its first release (41.9 in 41-experiments.md).

### F16 Research Practice in the Life Sciences

```yaml
code: F16
title: Research Practice in the Life Sciences
slug: research-practice-in-the-life-sciences
shelf: F
level: graduate
prereqs: [F7, F11]
math3: []
physics3: []
pages: 320
fields: ["Scientific Communication and Education", "Cell Biology"]
status: planned
state: 2026-12
```

**Why read it.** A team wanted to repeat 193 experiments from important cancer papers. Not one was described well enough to be repeated without a question to the authors, and for 68 percent the raw data were missing (Errington and colleagues, eLife, 2021). Most of this is not fraud. It is habit, hurry and a badly named file. This volume teaches the habits that a new researcher needs in the first year: to choose a question, plan, record, share, write, review, own up to mistakes and treat people well.

**Milestone.** Write a registered plan with its data and code for a small study, give it to a stranger, and let the stranger get your result without asking you anything.

**Chapters.** Part I, Before. 1 A good question: what would you learn from each answer? 2 Reading a field: how do you find what is known, and what was withdrawn? Search, reviews, retraction notes. 3 The plan: how many, compared with what, and who does not know which is which? Size, chance, blinding. 4 Writing it down first: what does registration change? Plans, registered reports, and honest changes. Part II, During. 5 The notebook: what did you do on that Tuesday? 6 Materials: is the antibody, the line or the strain what the label says? 7 Data: where will the file be in ten years? Names, tables, backups, open formats. 8 Code: does it still run? Part III, After. 9 The figure: does the picture show the data? Points, scales, and what one may not do to an image. 10 The paper: what does a reader need to repeat it? Reporting lists, preprints, licences. 11 Review: how do you criticise and stay kind? 12 Mistakes: what do you do when you find one of your own? Corrections, retraction, misconduct. Part IV, People. 13 Credit and care: who is an author, who carries the work, and what makes a laboratory a safe place? 14 Work across borders: who owns the samples and who gets the result? Permits, fair partners, and use of artificial intelligence with a named human responsible.

**Pictures.** The opening plate: one study as a path from question to archive, with the places where others fell in. A notebook page, poor and good. The same data table before and after repair. A bar chart and the four data sets that all fit it. A figure checked for copied parts, with an invented example. Strip of five panels: a paper from preprint to correction. A plan for a study with who knows what. A credit table for ten people.

**Labs.** At home: write the plan for the bean lab, lock it with a date, do it, and list each change (lab 2 of 41-experiments.md); give a friend your page for the ruler drop and watch in silence where they get stuck (lab 19). Data labs: take one open paper with its data and make its main figure again; check a reference list for retracted work with Crossref and Europe PMC; test the names in a gene list for spreadsheet errors. Laboratory work with animals and patients appears as plans and records only.

**Simulations.** `peek`: a study that stops when the result looks good; check: with one planned look the false alarm rate is 5 percent, and it rises with each extra look. `forking`: twenty honest tests of nothing; check: the chance of at least one hit is 1 - 0.95^20, about 64 percent. `belief`: a field with few true ideas; check: with 1 true idea in 10, power 80 percent and limit 5 percent, 64 percent of positive results are true, and with power 20 percent only 31 percent. `lot`: groups formed by lot; check: the mean difference before treatment is zero over all possible draws.

**Recent research.** Known: Abeysooriya and colleagues (PLOS Computational Biology, 2021) found spreadsheet errors in 30.9 percent of papers with gene lists. Known: Bik and colleagues (mBio, 2016) read 20,621 papers and found problem images in 3.8 percent. Known: Suchak and colleagues (PLOS Biology, 2025) described a wave of formula papers from one open health survey. Corrected: papers on STAP cells, on the NgAgo protein and on Aβ*56 were retracted, and the volume tells how each was tested. Open: which rules raise quality and which only add forms. Much of the evidence compares papers and does not assign journals by lot.

**Sources.** Kathy Barker, *At the Helm*, second edition (Cold Spring Harbor, 2010). Greg Wilson and colleagues, "Good enough practices in scientific computing" (2017). Nathalie Percie du Sert and colleagues, "The ARRIVE guidelines 2.0", PLOS Biology (2020). Mark Wilkinson and colleagues, "The FAIR Guiding Principles", Scientific Data (2016). All papers are free to read.

**Lean.** Little support. Two results fit: random assignment makes the difference of group means unbiased over all draws, and the chance of at least one false alarm in n independent tests is 1 - (1 - a)^n.

**Links.** Needs F7 and F11. Opens F20. First ideas of design are in F4, laws and consent in F11, and the study of replication itself in F20.

### F17 How People Learn Biology

```yaml
code: F17
title: How People Learn Biology
slug: how-people-learn-biology
shelf: F
level: graduate
prereqs: [F4, F10]
math3: []
physics3: []
pages: 340
fields: ["Scientific Communication and Education", "Animal Behavior and Cognition"]
status: planned
state: 2026-12
```

**Why read it.** Ask a class why bacteria become resistant, and many will say that they "got used to" the medicine. Coley and Tanner (2015) asked 137 students in the United States about such statements. Of the students of biology, 93 percent agreed with at least one wrong one. The students are not lazy. Everyday thinking has habits that serve us well at home and mislead us about life. This volume is for teachers, tutors, parents and authors. It shows how people come to think about living things, what helps them to change their mind, and how strong the evidence for each method is. This handbook is built on it, so the reader may also use it to judge the handbook.

**Milestone.** Choose one wrong idea, find out how your learners hold it, design one lesson with one question before and after, teach it, and report honestly what moved.

**Chapters.** Part I, Minds. 1 What does a child know about life? Animals, plants, and things that move. 2 Three habits: why does "for", "type" and "like us" mislead? Purpose, essence and the human as measure. 3 New knowledge on old: why do you know the right answer and still pause? 4 Attention and memory: how much fits in one lesson? Part II, Hard ideas. 5 Evolution: why is selection so easy to say and so hard to use? 6 Genes: how can two ways of thinking about heredity live in one head? Peas, proteins, chance, and words about race. 7 Energy, water and cells: what do students believe that ATP does? 8 Trees, graphs and scale: what does a reader see in a figure? Part III, Teaching. 9 Asking: how do you find out what they think? Interviews, concept inventories and a test that measures effort. 10 Doing something: what does active learning do, and what does it not? 11 Changing a mind: does it help to name the mistake? Refuting texts, comparison. 12 Practice: when should they try again? Quizzes, spacing, self-explanation. 13 Pictures, labs and machines: when does a film, a model, a home kit or an AI tutor help? Part IV, Everyone. 14 Who is in the room? Belonging, faith and evolution, names in the textbook, language, disability.

**Pictures.** The opening plate: one question about a giraffe with four real kinds of answer. The three habits as three pairs of glasses on one scene. Two evolutionary trees that say the same and look different. A textbook figure of the central dogma with the arrow that many read wrongly. A lesson as a line, with who speaks at each minute. A forest plot of studies of active learning. Strip of four panels: a wrong idea named, tested, replaced, used.

**Labs.** At home: put one question from this volume to three adults, with consent and no names, and sort the answers without correcting them (consent page of 41-experiments.md); teach the potato lab to a friend and note each place of doubt (lab 15). New lab for the list: read one page twice, then either read again or write what you remember, and compare after a week. Data labs: the effects collected by Freeman and colleagues, drawn again with their spread; answers to an open concept test, item by item. Children take part only through their school and parents.

**Simulations.** `guess`: a test with four choices; check: pure guessing gives a mean of one quarter of the items. `gain`: two classes that differ before the lesson; check: the change score has no bias when the classes are formed by lot. `retest`: a group chosen for low scores; check: with a reliability of r the group moves back by the share 1 - r with no teaching at all. `space`: a model of forgetting; check: at strength s, memory falls to one half after s times ln 2.

**Recent research.** Known, for courses in science and mathematics: Freeman and colleagues (PNAS, 2014) joined 225 studies and found scores higher by 0.47 standard deviations with active learning. Most were in colleges of the United States, and few used a lot. Counter-evidence: Andrews and colleagues (2011) took a random sample of teachers of biology and found no link. Known: refuting texts help a little, g = 0.41 over 44 comparisons (Schroeder and Kucera, 2022). Mixed: an AI tutor did better than class in one physics trial (Kestin and colleagues, Scientific Reports, 2025), while pupils in a mathematics trial did worse after a plain chatbot was taken away (Bastani and colleagues, PNAS, 2025). We found no randomised trial of an AI tutor in biology. Open: whether these results hold outside the United States.

**Sources.** National Academies, *How People Learn II* (2018), free to read. Kostas Kampourakis, *Understanding Evolution*, second edition (Cambridge, 2020). The journal *CBE: Life Sciences Education*, free to read. AAAS, *Vision and Change in Undergraduate Biology Education* (2011), free.

**Lean.** Little support, because claims about learners are empirical. Two exact pieces: regression to the mean for scores with reliability r, and the mean of a guessed test.

**Links.** Needs F4 and F10. Opens F18. Memory in the brain is in N1 and N6, statistics of nested classes in F14.

### F18 Research in Biology Education

```yaml
code: F18
title: Research in Biology Education
slug: research-in-biology-education
shelf: F
level: research
prereqs: [F17]
math3: []
physics3: []
pages: 320
fields: ["Scientific Communication and Education"]
status: planned
state: 2026-12
```

**Why read it.** In 2024 a review of 53 articles on group work in biology courses reported a mean effect of one full standard deviation, seen only when the work was graded and lasted the whole term. In 2011 another study, with teachers drawn at random, found no link between active teaching and learning. Both are careful papers. What should a teacher believe on Monday morning? This volume shows how knowledge about learning is made, and why it is hard: classes cannot be shaken like test tubes, tests measure more than we think, and most data come from one country.

**Milestone.** Plan and register a study of one lesson or one page of this handbook, with a test that has been checked, consent, a size that can find the effect, and a promise to publish either way.

**Chapters.** Part I, Measuring a mind. 1 What does a wrong answer mean? Interviews and careful listening. 2 Building a test: how do you know that it measures the idea and not the reading? Validity, items, translation. 3 Effort and guessing: what if they do not care about the score? Part II, Comparing. 4 Did the lesson do it? Lots, classes, teachers as confounders. 5 Classes within schools: how many learners do you really have? 6 Sums of studies: how do you join a hundred results? Meta-analysis and missing null results. 7 Words as data: how do you study what people say, with care? Part III, The front. 8 Does learning about genetics change how people see race? 9 Research courses: what do students gain when they do real science? 10 Machines that teach: what must a trial of an AI tutor measure? After the tool is gone. 11 Other places, other languages: what do we know beyond the United States? Viet Nam as a first case. 12 This handbook: how would we find out that it does not work?

**Pictures.** The opening plate: one lesson seen by a teacher, a learner, a test and a statistician. The life of a test item from interview to final wording. A forest plot with a funnel beside it. A map of where the studies were done. A tree of the ways in which two classes differ. A plan of a trial with the test after the tool is gone.

**Labs.** At home: interview two adults with the same three questions and code the answers with a friend, each alone, then compute how far you agree. Data labs: the table of studies from an open meta-analysis, joined again with and without small studies; the answers in an open data set of a biology test; the page statistics and quick checks of the handbook itself, once they exist, without names. Studies with children need a school, parents and an ethics board, so they stay plans.

**Simulations.** `classes`: a lesson given by class; check: with 50 learners a class and a correlation of 0.2 inside classes, the variance is 10.8 times that of 50 free learners. `drawer`: studies that vanish when they show nothing; check: with no true effect and only positive hits in print, the printed mean is above zero, and the mean of all studies is zero. `kappa`: two people who sort answers by chance; check: Cohen's kappa has the value 0 when agreement equals what chance gives.

**Recent research.** Known: Driessen and colleagues (2024) joined studies of group work in biology and found an effect only when it was graded and lasted all term. Known: Xu and colleagues (2026) joined 134 studies of active learning, g = 0.519, and a medium dose did nearly as well as a high one. Known: Uminski and Couch (2021) found that low effort lowers scores on such tests, so a flat result can be a bored class. Early: Donovan and colleagues reported trials in which teaching about human variation lowered belief in fixed genetic differences between races; schools and colleges differ, and other groups should repeat them. Open: does a home kit teach as well as a laboratory? We found no controlled trial.

**Sources.** Larry Hedges and Ingram Olkin, *Statistical Methods for Meta-Analysis* (Academic Press, 1985). National Academies, *Discipline-Based Education Research* (2012), free to read. The journal *CBE: Life Sciences Education*, free.

**Lean.** The design effect 1 + (n - 1)r follows from the variance of a sum. The best weights for joining studies are in proportion to the inverse variance. Kappa is 0 when agreement equals the chance value. The claims about learners are not for Lean.

**Links.** Needs F17. Opens no volume of the plan, but its results change the page design of all volumes.

### F19 Frontiers of Bioimaging

```yaml
code: F19
title: Frontiers of Bioimaging
slug: frontiers-of-bioimaging
shelf: F
level: research
prereqs: [F13, F15]
math3: []
physics3: []
pages: 380
fields: ["Biophysics", "Cell Biology", "Bioinformatics"]
status: planned
state: 2026-12
```

**Why read it.** Average a thousand images of pure noise, each turned to fit a portrait of Einstein as well as it can, and Einstein looks back at you. Henderson used this in 2013 as a warning to people who average images of molecules. Today microscopes localise single dyes to a nanometre, films follow every cell of an embryo, and networks clean images that no eye could read. Each gain brings the old question in a new form: is it in the sample, or did we put it there? This volume is a map of the front, with a test for each method.

**Milestone.** Take one method that restores, segments or averages images, test it on data where the truth is known, and write down where it starts to invent.

**Chapters.** Part I, Smaller. 1 One nanometre with light: what limits us now, the photons or the label? 2 Swelling the sample: does it grow evenly? 3 Proteins at home: how do you find a ribosome inside a frozen cell? Part II, Larger and longer. 4 A whole embryo: who came from whom? Light sheets, tracking, lineage. 5 Whole organs and brains: what do you do with a petabyte? Files in pieces, open standards. 6 Many colours, many molecules: how do you join images with gene activity? 7 Deep in the living body: how does light come back from tissue? Part III, Learned images. 8 Cleaning up: can a network see what was not recorded? Restoration and invented detail. 9 One model for all cells: does it hold on a new microscope? 10 Smart microscopes: what if the machine chooses where to look? Part IV, Trust. 11 Truth: how do you test a method when nobody has seen the answer? Simulation, standards, contests, two methods on one sample. 12 Sharing: what must travel with an image so that others can use it?

**Pictures.** The opening plate: the same patch of a cell at 200, 70, 20 and 2 nanometres. The portrait in the noise, step by step. A true image, its noisy version and three restorations, with invented parts marked. A slice through a frozen algal cell with particles found by program. A tree of cells beside its film. A chart of time, depth, detail and dose.

**Labs.** At home: take a photo of a leaf with a phone in dim light with the "enhance" function on and off, and find detail that is not on the leaf (new lab for the list). Data labs: tomograms of the alga *Chlamydomonas* from the CryoET Data Portal, with particle picks compared; films from the Cell Tracking Challenge with their scores; a pair of short and long exposures from the BioImage Archive for a test of restoration. All human images stay with consented open sets.

**Simulations.** `portrait`: noise aligned to a reference; check: with random turns that do not use the reference, the expected correlation with it is zero. `label`: dyes on arms of a fixed length; check: the measured place is off by at most the length of the arm. `swell`: a sample that grows by a factor; check: an even growth of 4 turns 280 nm into an effective 70 nm. `restore`: two true samples that give the same blurred image; check: no program can tell them apart, because its input is the same.

**Recent research.** Known: about 1 nm localisation (Balzarotti, 2017) and below on test structures (Reinhardt, 2023). Known: frozen-cell atlases at scale, with 1,829 tomograms of *Chlamydomonas* made open (Kelley and colleagues, Molecular Cell, 2026). Known: dense tissue read with light after swelling (Tavakoli and colleagues, Nature, 2025). Known: Weigert and colleagues (Nature Methods, 2018) restored images made with 60 times fewer photons, and Belthangady and Royer (Nature Methods, 2019) described how such methods can invent detail. Early: a preprint of 2025 by Yan and colleagues offers a score for invented detail. Open: a test for this that works without the truth. Open: atomic detail inside a living cell, which no method gives.

**Sources.** Richard Henderson, "Avoiding the pitfalls of single particle cryo-electron microscopy: Einstein from noise", PNAS (2013). Lena Maier-Hein and colleagues, "Metrics reloaded", Nature Methods (2024). Martin Maška and colleagues, "The Cell Tracking Challenge", Nature Methods (2023). Josh Moore and colleagues on OME-Zarr (2023).

**Lean.** If two samples give the same image, no function of the image separates them: this is a one-line proof with a large meaning. Processing cannot add information about the sample (Th113). Averages of independent noise have variance s²/n. Quality of real images is not for Lean.

**Links.** Needs F13 and F15. Opens no volume. Borders: structures of single molecules in M7, wiring in N10, tissue maps in G12 and H22, embryos in D6.

### F20 Reproducibility and Causal Inference in the Life Sciences

```yaml
code: F20
title: Reproducibility and Causal Inference in the Life Sciences
slug: reproducibility-and-causal-inference-in-the-life-sciences
shelf: F
level: research
prereqs: [F14, F16]
math3: [math3:P16]
physics3: []
pages: 350
fields: ["Epidemiology", "Clinical Trials", "Scientific Communication and Education"]
status: planned
state: 2026-12
```

**Why read it.** A project repeated experiments from well-known cancer papers. The median effect in the repeat was 85 percent smaller than the first report (Errington and colleagues, eLife, 2021). That does not prove that the first papers were wrong: a repeat can fail too. A second trouble sits beside it. A result can repeat perfectly and still not mean what we think, as when people who take a drug differ from those who do not in ten other ways. So there are two questions: does it happen again, and is it the cause? This volume treats both with one tool set.

**Milestone.** Take a published claim with open data, draw its assumptions, run the analysis again, test it with one other method, and grade the claim with reasons.

**Chapters.** Part I, Again. 1 What does "it replicated" mean? Same data, same method, new sample; five ways to score. 2 What did the large projects find? Cancer, psychology, ecology, Brazil, and the limits of each. 3 Why do results shrink? Small studies, choice of what to print, hidden differences between laboratories. 4 Same data, many answers: what happens when a hundred teams analyse one table? 5 Case files: how was each error found? Papers that were corrected or withdrawn, told without mockery. Part II, Because. 6 Three pictures: when does it help to adjust, and when does it harm? Confounder, mediator, collider. 7 The trial that you would have run: how do you set the clock at zero? 8 Lots drawn by nature: when can a gene stand in for a trial? Mendelian randomization and its assumptions. 9 Causes in cells: what does a knockout prove? Compensation, side effects, rescue. 10 What if you missed something? Sensitivity analysis and negative controls. Part III, Together. 11 Many weak lines: when does different evidence add up? Triangulation, meta-analysis. 12 Repair: which reforms work? Trials of the reforms themselves.

**Pictures.** The opening plate: one claim on a table, with a chain "again?" and a chain "because?". A dot plot of first effects against repeated effects. The three pictures of cause with a living example each. Strip of five panels: people who must survive to be counted, and a drug that seems to save them. One data set with the answers of many teams in order of size. A target trial beside the data that imitate it. A funnel with a missing corner. A grade sheet for evidence.

**Labs.** At home: repeat the seed lab in two rooms with a friend and find out whether the difference between rooms is greater than between treatments (lab 21 of 41-experiments.md). Data labs: the open tables of the cancer replication project, with each of the five ways to score; the bird and *Eucalyptus* data of Gould and colleagues, with your own analysis placed among theirs; Mendelian randomization with public summary numbers, no data of single persons. The result of an analysis is never health advice.

**Simulations.** `confound`: a hidden common cause; check: with no causal effect the crude slope is not zero, and it is zero once the common cause is held fixed. `collider`: hospital patients chosen for either of two illnesses; check: two illnesses that are independent in the town are linked negatively in the ward. `lottery`: a gene that shifts an exposure; check: the ratio of the two slopes gives the true effect when the gene has no other path. `repeat`: a study with a true effect tested again; check: if both have power 80 percent, both succeed with chance 64 percent. `join`: a meta-analysis; check: the variance of the best weighted mean is 1 over the sum of the weights.

**Recent research.** Known: in the cancer project 46 percent of 112 effects passed three or more of five criteria, 40 percent of the positive ones and 80 percent of the null ones. Early: the Brazilian Reproducibility Initiative (preprint, 2025) reports 143 repeats of 56 experiments and rates from 20 to 44 percent by criterion, with changes of protocol in 95 percent. Known: insect behaviour tested in several laboratories gave the same sign and significance in 83 percent and a similar size in 66 percent (Mundinger and colleagues, PLOS Biology, 2025). Known: the TARGET statement (JAMA, 2025) lists 21 items to report when data imitate a trial. A caution for the field itself: a paper of 2023 that claimed high rates of replication was retracted in 2024. Open: which changes in rules, money or teaching raise the share of claims that hold.

**Sources.** Miguel Hernán and James Robins, *Causal Inference: What If* (CRC, 2020), free online. Judea Pearl and Dana Mackenzie, *The Book of Why* (Basic Books, 2018). National Academies, *Reproducibility and Replicability in Science* (2019), free to read. Debbie Lawlor, Kate Tilling and George Davey Smith, "Triangulation in aetiological epidemiology", International Journal of Epidemiology (2016).

**Lean.** On a finite graph with one confounder Z, the average over Z of the effects inside each layer equals the effect of setting X. Selecting on "A or B" makes two independent events negatively linked, with exact numbers. In a linear model the ratio of slopes returns the causal effect if the instrument has no other path. The inverse-variance mean has variance 1 over the sum of the weights. Whether the assumptions hold in a real study is not for Lean.

**Links.** Needs F14, F16 and math3:P16. Opens X10. Trials are in H12, epidemiology in H4, genes as instruments in G10, evidence for single patients in H21.

## Concept homes

| Concept | Home | Also used in |
| --- | --- | --- |
| Estimates, orders of magnitude, ladder of sizes | F1 | C1, M1, A3, L1 |
| Atoms, bonds, water, hydrogen bonds | F2 | F3, M1, C1 |
| Acids, bases, pH and buffers | F2 | M1, A3 |
| Reaction energy and equilibrium, first course | F2 | F8, M1 |
| Functional groups and reaction arrows | F3 | M1, M5, H2 |
| Mirror molecules (chirality) | F3 | M1, H2, F11, X6 |
| Controls, random assignment, replication, blinding | F4 | all volumes with labs |
| Confidence interval, p value, power | F4 | F14, H12, L9 |
| Pseudoreplication, first meeting | F4 | F14, G12, L9 |
| Building, fitting and criticising a model | F5 | E2, L2, H4, T1 |
| Growth, decay and feedback as equations | F5 | L2, H4, T1, B3 |
| Programs, tests, version control | F6 | all volumes with simulations |
| Sequence as text; reading frames in code | F6 | G3, G5, E3 |
| Centrifuge, chromatography, gels, blots, antibodies | F7 | M4, C1, H1 |
| PCR and cloning as laboratory tools | F7 | G3, G11, T2 |
| Boltzmann factor and free energy of large molecules | F8 | M3, M4, M5 |
| Exact binding, competition, two-state thermodynamics (haemoglobin itself: M1) | F8 | M4, M5, H2 |
| Nernst and Donnan potentials, screening | F8 | N1, M3 |
| History of ideas and of harm | F9 | E1, G1, H12, F11 |
| Meaning of function, gene, species, individual | F10 | E7, E8, G7, X3 |
| Consent, privacy, 3Rs, access and benefit | F11 | H12, H21, D7, F16 |
| Biosafety and misuse as history and policy | F11 | T2, X6, X8 |
| Reading a health headline | F12 | F4, H5, H12 |
| Resolution, contrast, fluorescence microscopy | F13 | C1, C3, N10, M7 |
| Segmentation and image measurement | F13 | F19, D6, H22 |
| Multilevel models, overdispersion, shrinkage | F14 | G10, L9, B11, N6 |
| False discovery rate in biology | F14 | G3, G10, G12 |
| Leakage, baselines, shortcuts | F15 | G12, G14, M10, H22 |
| Data management, registration, research integrity | F16 | F20, H12 |
| Three habits of thought; active learning | F17 | F18, all volumes in their design |
| Validity of tests; trials in classrooms | F18 | F17 |
| Restored images and invented detail | F19 | M7, H22 |
| Replication projects and how to score them | F20 | F16, X10 |
| Theory of confounder and collider, target trial, triangulation (use in health: H4) | F20 | H4, H12, H21, L9 |

Surface over volume has its home in C1, scaling of metabolism in A3; F1 only uses them.

## Notes for the writers

- F2, F3 and F8 are complete courses of chemistry for biology and link to no other handbook (K19).
- H12 is the home of meta-analysis. F18 and F20 only use it.
