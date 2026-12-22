# 4. Biology in Lean and formal methods

State on 2026-12-22. I read the sources of the Lean projects in shallow clones and searched them for theorem names. I did not build any of them, because Lean does not run on this Mac. "No `sorry`" below means that a text search found none in a proof position, or that the project says so. It is not a build result.

## 4.1 Lean and the general libraries

| Library | Newest version seen | Size and licence | What it gives biology |
|---|---|---|---|
| Lean 4 | v4.37.1 (2026-12-17); v4.38.0-rc2 (2026-12-19) | Apache-2.0 | The language and the kernel that checks proofs |
| Mathlib | tag v4.37.1 (2026-12-18); master uses v4.38.0-rc2 | 8,786 files on 2026-12-22, Apache-2.0 | Algebra, analysis, differential equations, probability, graphs, entropy. No biology |
| Physlib | tag v4.37.1 | 1,932 files, Apache-2.0 | Units, temperature, ideal gas, canonical ensemble. No biology found by search |
| CSLib | v4.37.1 (2026-12-18) | 405 files, Apache-2.0 | Sorting with costs, automata, circuits. No alignment, suffix array or Petri net found |

Mathlib already has several tools that biology needs: martingales with optional stopping, the central limit theorem, Brownian motion, Gronwall bounds, Picard-Lindelof, relative entropy with data processing, stochastic matrices, and irreducible and primitive matrices.

I looked for these in the Mathlib file list and in the text, and did not find them: the Perron-Frobenius theorem, the Brouwer theorem, Nash existence, Poincare-Bendixson, Lyapunov stability for differential equations, branching processes, the chi-square law, edit distance, suffix arrays, and the sufficient half of Euler's theorem on circuits. `Combinatorics/SimpleGraph/Trails` has only the necessary half.

**What this means for Biology 3.0.** Mathlib, Physlib and CSLib all have a v4.37.1 tag. Pin that version if math3-lean can use it too. Do not follow Mathlib master, which now needs a release candidate of Lean.

## 4.2 Lean projects on biology and chemistry

The survey by Chojecki (February 2026) called biology in Lean thinner than physics and chemistry. Since then many projects have appeared or grown. Several of the large ones below are only weeks or months old. The rhone-theory README says that AI models helped to write it.

| Project | Toolchain, licence, last commit seen | Content | Use for the book |
|---|---|---|---|
| `marpaia/crnt-lean` | v4.34.0, MIT, 2026-11-03 | Reaction networks: deficiency zero and one, complex balance, Birch's theorem, Brouwer, slow and fast error bounds | Cite for reaction networks. Read `docs/semantic-audit.md` first: some results are conditional |
| `marpaia/grn-lean` | v4.31.0, MIT, 2026-07-22 | Gene circuits with Hill kinetics: switches, sensors, oscillators | Cite in systems biology |
| `formal-phylogenetics/lean4-phylogenetics` | v4.37.0-rc1, Apache-2.0, 2026-12-19 | Splits, tree metrics, four-point theorem, neighbour joining, coalescent, substitution models, pruning. Root of a set of one repository per paper | Main source for trees |
| `CODEPhylo/phylolean` | v4.36.0, Apache-2.0, 2026-12-21 | Time trees, coalescent, Markov chains on tree space, Metropolis-Hastings, tree counts, Robinson-Foulds metric | Main source for Bayesian trees |
| `cenozoic-works/rhone-theory` | v4.35.0-rc3, Apache-2.0, 2026-12-12 | Population genetics, about 956,000 lines: Price, Fisher, Moran, coalescents, diffusion limits. Takes no pull requests. The `sorry` files are 61 challenge files, not the library | Cite with the exact theorem name |
| `SauersML/Descent` | v4.24.0, Apache-2.0, 2026-12-21 | Genetic theory, linkage, polygenic scores | Cite with care, old toolchain |
| `fractastical/leanbio` | v4.35.0, Apache-2.0, 2026-12-09 | "Candidate laws": Wright-Fisher fixation, haploid Fisher, Hamilton's rule and its limits, Turing, Murray, integrate and fire. Each file lists what it does not prove | Best model for the style of our boxes |
| `yourbuddyconner/BioLib` | v4.34.0, no licence file in the clone, 2026-11-11 | 28 files: mass action, saturation, growth, competition, with a clear proof status table | Read, do not copy: no licence |
| `FormalChem/chemlib` and `FormalChem/FormalChem` | v4.36.0, Apache-2.0, 2026-12-22 (chemlib) | Chemistry in 20 areas. Biochemistry has quasi steady state, flux balance, alignment, Goldman, allostery, folding, proofreading | Main source for biochemistry |
| `TheFangLab/LeanAlign` | v4.37.0-rc2, Apache-2.0, 2026-12-10 | Myers, Hirschberg, wavefront, Gotoh and Smith-Waterman alignment with C and Python bindings, by its README | Cite for alignment |
| `CuteSurtr/NeedlemanWunschLean` | v4.11.0, MIT, 2026-09-28 | 649 lines: Needleman-Wunsch with linear gaps, optimal score and traceback | Small enough to teach from |
| `drewarrowood/modeling-epidemics-in-lean` | v4.34.1, MIT code and CC BY 4.0 text, 2026-12-07 | A 43 page text that teaches Lean with SIR, Ross and Ross-Macdonald | Closest thing to our teaching goal |
| `jdhart81/ecolib` | v4.28.0, Apache-2.0, 2026-12-22 | Conservation ecology. States that no result is field validated unless its module says so | A good example of a claims policy |
| `athanor-ai/pythia` | v4.28.0, Apache-2.0, 2026-06-15 | Short biology and neuroscience files, uneven quality | See 4.4 before use |
| `or4nge19/MCMC`, `mrdouglasny/spectral-positivity` | v4.34.1; v4.30.0, Apache-2.0 | Perron-Frobenius, Krein-Rutman, M-matrices. MCMC still has `sorry` lines | Needed for Leslie matrices and R0 |
| `elazarg/GameTheory` | v4.37.1, Apache-2.0 | Evolutionarily stable strategies, mixed play, bimatrix games | Same toolchain as our proposed pin |
| `ATOMSLab/LeanGenetics`, `ATOMSLab/LeanLJ` | v4.21.0-rc3; v4.16.0-rc2 | Genetic code; Lennard-Jones energies | Companions to the papers below |

Smaller projects cover Hopfield networks and Lotka-Volterra (`velvetmonkey`), the replicator equation (`velvetmonkey`), genome intervals and variants (`cmungall/genome-lean`), and first facts for beginners (`richardsondx/lean-biology`, `lean-ecology`, `lean-neuroscience`).

The papers with a journal record are few.

- Bobbin and others, Digital Discovery 3(2), 264 to 280 (2024): Langmuir and BET adsorption, gas laws and motion. Lean asked for conditions that the original texts did not state.
- Ugwuanyi and others, Molecular Physics 123 (2025): LeanLJ computes Lennard-Jones energies in agreement with NIST values. A type class links proofs about real numbers to a program on floating point numbers.
- Jones and Josephson, arXiv:2610.36343 (October 2026), a preprint: transcription is injective, translation is not, and point mutation keeps the length.
- An older Lean project, `continuouspi/lean-cpi` (last push 2020), formalized the continuous pi-calculus, a language for biochemical processes.

**What this means for Biology 3.0.** Do not plan to be the first library. Plan to be the first book that ties each proof to a chapter, a figure, a data set and a plain statement of scope. Most hard theorems on the wish list exist already, so our own work is mostly easy and medium proofs, good statements, and checks of what others prove.

## 4.3 Work in other provers

| Field | Work | Prover or tool | What it does |
|---|---|---|---|
| Suffix arrays | Cheung, Moffat, Rizkallah, Journal of Automated Reasoning 69 (2025); AFP entry of 2024-09-25 | Isabelle | The SA-IS algorithm equals its specification. The extracted Haskell code is slow, and the authors say so |
| Burrows-Wheeler transform | Same authors, CPP 2025; AFP entry of 2025-01-17 | Isabelle | The transform and its inverse |
| Hidden Markov models | AFP entry of 2018-05-25 | Isabelle | Forward and Viterbi algorithms |
| Tools for models | AFP entries on ordinary differential equations, Poincare-Bendixson, Perron-Frobenius, stochastic matrices, linear programming duality | Isabelle | Two theorems here are missing from Mathlib: Poincare-Bendixson and Perron-Frobenius |
| Pathways and kinetics | Rashid and others, PLOS ONE (2017) | HOL Light | Zsyntax pathways and reaction rate equations, with TP53 and tumour growth cases |
| Synthetic biology | Abed, Rashid, Hasan, IET Systems Biology 14(5) (2020) | Higher-order logic | Linear models of gene circuits through transfer functions |
| Dialysis control | Rashid, Abed, Hasan, arXiv:2501.00541 | HOL Light | Block diagrams of a control system for ultrafiltration |
| Neurons | Bahrami, Zucchini, De Maria, Felty, arXiv:2505.05362 (revised May 2026); De Maria and others (2021) | Rocq | Seven small circuits; a key property is proved for six of them |
| Hardy-Weinberg and selection | `CharlesCNorton/hardyweinberg-verified` and two related repositories (2026) | Rocq | Small proof files without a paper that I know of |
| Bioinformatics code | Weerasena, Jayasena, Boucher, Mishra, Briefings in Bioinformatics 26(4), bbaf383 (2025) | CBMC, RapidCheck, Rosette with Z3 | Checks of BiopLib, BWA, SDSL and others. It found overflow, divide by zero and memory problems |
| Heart and defibrillator | Abbas and others, arXiv:1512.08083 | Theory for model checking | The closed loop model falls in a class that has finite bisimulations |
| Heart cells | Liu and others, arXiv:1407.1524 | Delta-complete decision procedures | Parameter ranges of cell models that match rhythm disorders |
| Artificial pancreas | Cameron, Fainekos, Maahs, Sankaranarayanan, Runtime Verification (2015) | Runtime verification | Problems and solutions for checking an insulin controller while it runs |

The Isabelle archive has 1,043 entry records in its mirror of 2026-12-21. I searched all of them for biology words such as genome, epidemic, phylogenetic, neuron, predator and cardiac. Only the suffix array entry and an entry on deep learning matched, and each names bioinformatics only as a use. No entry formalizes a biological model by that test.

The medical device work is mostly model checking, reachability and runtime checks. These methods explore a model or watch a run. They do not give a proof for all parameters.

**What this means for Biology 3.0.** Tell the reader which kind of check each work did. For the BWT and hidden Markov models, use the Isabelle entries as a guide for new Lean proofs. In the medicine volumes, present pacemaker and insulin work as a case study of model checking, not as "proved safe".

## 4.4 Claims checked at the source

A project title or a badge is not evidence. I opened the statements behind several claims.

| Claim or name | What the source shows |
|---|---|
| Pythia: `felsenstein_correct_spec` | The statement is `True`. It says nothing about Felsenstein's algorithm |
| Pythia: `kimura_neutral_fixation` | The probability is defined as 1/(2N), and then proved to be 1/(2N). There is no population model in it |
| Pythia: `seir_r0_threshold` | It proves one inequality on infection and recovery terms. The exposed class E does not enter the conclusion |
| Pythia: `sir_final_size_positive_solution` | This one is real: a root in (0,1) exists for R0 > 1. It does not show that the root is unique or that the epidemic reaches it |
| replicator-lean: `replicator_convergence` | The statement compares fixed points with Nash equilibria. It contains no time and no limit |
| leanbio: `turing_instability_iff` | A real and useful theorem on the linear model. The file says that it proves nothing about nonlinear patterns or tissue |
| leanbio: `wrightFisher_fixation_one` | The chain is built from the binomial law, and the limit 1/M is proved |
| crnt-lean on oscillations | The README itself says that the Hopf result is for a truncated normal form, and that one planar result assumes a Poincare-Bendixson input |
| hopfield-lean: `convergence` | No infinite run of updates can change the state each time. The README says that this gives no claim on recall or on a global minimum |
| "No `sorry`" badges | They show that a proof is complete. They do not show that the statement is the one that the name promises |

**What this means for Biology 3.0.** Copy no theorem name into the book without its full statement. Each box needs a human review of the statement, and the reviewer must answer one question: could this be true for a trivial reason?

## 4.5 Feasibility: candidate theorems

Paths are relative to `Mathlib/` and leave out `.lean`. A script checked that each path exists in Mathlib master of 2026-12-22. The list names the main modules, not every import.

- **Easy**: up to about a page of Lean, mostly algebra or one Mathlib theorem.
- **Medium**: needs its own definitions and several lemmas.
- **Hard**: a project, or a long proof that exists elsewhere and that we should cite.
- **Not possible now**: needs theory that I found in no Lean library.

The levels are my estimates from the tools and from the size of existing proofs. Nobody has tested them. "None found by name" means that a name search of the cloned projects gave nothing. It does not prove that no such proof exists.

### Hardy-Weinberg and selection

| No. | Candidate theorem | Mathlib modules | Lean or other work found | Difficulty |
|---|---|---|---|---|
| Th1 | Random mating gives the genotype frequencies p^2, 2pq, q^2 in one generation, and the allele frequency does not change. | `Tactic/Ring`, `Tactic/Linarith` | Pythia `hwe_allele_frequency_invariance`; Rocq `HardyWeinberg.v` | easy |
| Th2 | The same for any finite number of alleles: the genotype table is a product and its margins are the allele frequencies. | `Algebra/BigOperators/Ring/Finset` | Not searched for in every library | easy |
| Th3 | One locus viability selection: the change in p is pq[p(w11 - w12) + q(w12 - w22)] divided by the mean fitness. | `Tactic/FieldSimp`, `Tactic/Ring` | rhone-theory has general selection files | easy |
| Th4 | Heterozygote advantage: the inner equilibrium is (w12 - w22)/(2 w12 - w11 - w22), and every start strictly between 0 and 1 converges to it. | `Topology/Order/MonotoneConvergence`, `Dynamics/FixedPoints/Basic` | None found by name | medium |
| Th5 | Mean fitness never falls under one locus selection with constant viabilities, any number of alleles. | `Analysis/MeanInequalities`, `Analysis/Convex/Jensen` | leanbio has the haploid case | medium |
| Th6 | Balance of mutation and selection for a recessive harmful allele, selection first and no back mutation: q = sqrt(u/s) exactly. | `Analysis/SpecialFunctions/Pow/Real`, `Tactic/FieldSimp` | None found by name | easy |

### Wright-Fisher and Moran models

| No. | Candidate theorem | Mathlib modules | Lean or other work found | Difficulty |
|---|---|---|---|---|
| Th7 | Neutral Wright-Fisher: i copies out of M reach fixation with probability i/M. | `RingTheory/Polynomial/Bernstein`, `Probability/Martingale/OptionalStopping` | leanbio `wrightFisher_fixation_one`, with the general case under it | medium |
| Th8 | Expected heterozygosity falls by the factor 1 - 1/(2N) in each generation. | `RingTheory/Polynomial/Bernstein`, `Probability/Moments/Variance` | leanbio proposal `kimura-heterozygosity` | easy |
| Th9 | Moran model with relative fitness r, not equal to 1: fixation from i copies has probability (1 - r^(-i))/(1 - r^(-N)). | `Probability/Martingale/OptionalStopping`, `Probability/Kernel/IonescuTulcea/Traj` | rhone-theory `moran_fixation_real` | medium |
| Th10 | A finite chain with reachable absorbing states is absorbed with probability one, with a geometric bound. | `LinearAlgebra/Matrix/Stochastic`, `Analysis/SpecificLimits/Normed` | leanbio `fixedBy_tendsto` | medium |
| Th11 | Kimura's formula (1 - e^(-2ax))/(1 - e^(-2a)) is the only solution of u'' + 2a u' = 0 with u(0) = 0 and u(1) = 1, for a not zero. | `Analysis/SpecialFunctions/ExpDeriv`, `Analysis/Calculus/MeanValue` | Not searched for | easy |
| Th12 | The scaled Wright-Fisher chain converges in law to the Wright-Fisher diffusion. | `Probability/Martingale/Convergence`, `Probability/Kernel/IonescuTulcea/Traj` | rhone-theory `wfChain_pathLaw_tendsto_wrightFisherDiffusion` | hard |

### Coalescent

| No. | Candidate theorem | Mathlib modules | Lean or other work found | Difficulty |
|---|---|---|---|---|
| Th13 | The expected time to the common ancestor of n samples is 2(1 - 1/n) in coalescent units. | `Probability/Distributions/Exponential`, `Algebra/BigOperators/Intervals` | rhone-theory and phylolean have coalescent time laws | easy |
| Th14 | The expected total branch length is twice the harmonic number H(n-1). | `NumberTheory/Harmonic/Defs`, `Probability/Distributions/Exponential` | As above | easy |
| Th15 | Watterson's estimator has mean theta under the infinite sites model with constant size. | `Probability/Distributions/Poisson/Basic`, `NumberTheory/Harmonic/Bounds` | rhone-theory has Watterson files, statements to be read first | medium |
| Th16 | The ancestry of n samples in the Wright-Fisher model converges to Kingman's coalescent. | `Probability/Kernel/IonescuTulcea/Traj`, `Probability/Distributions/Exponential` | rhone-theory has related limit theorems | hard |

### Price, Hamilton, Fisher and quantitative genetics

| No. | Candidate theorem | Mathlib modules | Lean or other work found | Difficulty |
|---|---|---|---|---|
| Th17 | Price equation: mean fitness times the change in the mean trait equals a covariance plus a transmission term. | `Algebra/BigOperators/Ring/Finset`, `Tactic/FieldSimp` | rhone-theory `price_equation` | easy |
| Th18 | Multilevel Price equation: selection splits into a part between groups and a part within groups. | `Algebra/BigOperators/Ring/Finset` | rhone-theory `multilevel_price_equation` | easy |
| Th19 | Hamilton's rule in the additive game: the altruist type rises exactly when rb > c. | `Tactic/FieldSimp`, `Tactic/Linarith` | leanbio `simpleHamilton_additive` | easy |
| Th20 | Hamilton's simple rule fails with synergy: one numeric counterexample. | `Tactic/NormNum` | leanbio `counterexample_ruleHolds_selectedAgainst` | easy |
| Th21 | Fisher's theorem, haploid case: the change in mean fitness equals the variance in fitness divided by mean fitness. | `Algebra/BigOperators/Ring/Finset`, `Tactic/FieldSimp` | leanbio `fisher_fundamental_theorem` | easy |
| Th22 | Fisher's theorem, partial change with diploids: the additive variance divided by mean fitness. | `Analysis/InnerProductSpace/Projection/Basic` | rhone-theory `fisher_fundamental_theorem` | medium |
| Th23 | Breeder's equation R = h^2 S, exact when offspring regress linearly on parents. | `Algebra/BigOperators/Field`, `Tactic/FieldSimp` | rhone-theory `breeder_equation` | easy |
| Th24 | Genetic variance at one locus splits into additive and dominance parts, and the parts are orthogonal. | `Analysis/InnerProductSpace/Projection/Basic`, `Probability/Moments/Covariance` | Not searched for | medium |
| Th25 | Parent and offspring covariance is half the additive variance under random mating. | `Probability/Moments/Covariance` | Not searched for | medium |
| Th26 | Lande's gradient form: for a Gaussian trait, the selection gradient is the slope of log mean fitness. | `Probability/Distributions/Gaussian/Real`, `Analysis/Calculus/ParametricIntegral` | rhone-theory `SelectionGradient.lean`, to be read | medium |

### Mendel, linkage and map functions

| No. | Candidate theorem | Mathlib modules | Lean or other work found | Difficulty |
|---|---|---|---|---|
| Th27 | A cross of two heterozygotes gives the ratio 3:1, and two independent loci give 9:3:3:1. | `Probability/ProbabilityMassFunction/Constructions`, `Tactic/NormNum` | None found by name | easy |
| Th28 | Selfing halves heterozygosity in each generation. | `Algebra/BigOperators/Intervals`, `Analysis/SpecificLimits/Basic` | None found by name | easy |
| Th29 | Linkage disequilibrium decays as (1 - r)^t. | `Analysis/SpecificLimits/Basic` | rhone-theory and Descent have linkage files | easy |
| Th30 | Haldane's map function (1 - e^(-2d))/2 is the probability that a Poisson count with mean d is odd. | `Probability/Distributions/Poisson/Basic`, `Analysis/SpecialFunctions/Exponential` | None found by name | medium |
| Th31 | Haldane's rule for adding intervals: r = r1 + r2 - 2 r1 r2. | `Analysis/SpecialFunctions/Exponential`, `Tactic/Ring` | None found by name | easy |
| Th32 | Kosambi's function tanh(2d)/2 solves dr/dd = 1 - 4 r^2 with r(0) = 0, and is the only solution. | `Analysis/SpecialFunctions/Trigonometric/DerivHyp`, `Analysis/ODE/ExistUnique` | None found by name | medium |

### Substitution models and trees

| No. | Candidate theorem | Mathlib modules | Lean or other work found | Difficulty |
|---|---|---|---|---|
| Th33 | Jukes-Cantor: the matrix exponential has 1/4 + (3/4) e^(-4at) on the diagonal and 1/4 - (1/4) e^(-4at) off it. | `Analysis/Normed/Algebra/MatrixExponential`, `LinearAlgebra/Matrix/Stochastic` | phylolean `transition_jukesCantor` | medium |
| Th34 | The Jukes-Cantor distance -(3/4) ln(1 - 4p/3) inverts the expected difference p, for p < 3/4. | `Analysis/SpecialFunctions/Log/Basic` | None found by name | easy |
| Th35 | A general time reversible rate matrix satisfies detailed balance, so its base frequencies are stationary. | `Probability/Kernel/Invariance`, `LinearAlgebra/Matrix/Stochastic` | lean4-phylogenetics has the GTR model | easy |
| Th36 | Felsenstein's pruning recursion equals the sum over all inner states. | `Algebra/BigOperators/Ring/Finset`, `Data/Tree/Basic` | lean4-phylogenetics has the recursion and the site pattern law | medium |
| Th37 | With a reversible model the likelihood does not depend on the place of the root. | `Probability/Kernel/Invariance`, `Algebra/BigOperators/Ring/Finset` | A 2026 working paper on Zenodo claims it | medium |
| Th38 | There are (2n - 3)!! rooted binary trees on n labelled leaves. | `Data/Nat/Factorial/DoubleFactorial`, `Combinatorics/Enumerative/Catalan/Tree` | phylolean `TreeTopology/Count.lean` | medium |
| Th39 | Four-point condition: a distance is a tree metric exactly when it holds for every four points. | `Combinatorics/SimpleGraph/Acyclic`, `Topology/MetricSpace/GromovProduct` | lean4-phylogenetics `FourPoint.isFourPoint_iff` | hard |
| Th40 | Neighbour joining returns the right tree on an exact tree metric. | `Data/Finset/Lattice/Fold`, `Algebra/BigOperators/Ring/Finset` | lean4-phylogenetics `NJ.isExactBuilder_nj` | hard |
| Th41 | UPGMA returns the right tree on an ultrametric. | `Topology/MetricSpace/Ultra/Basic`, `Data/Finset/Lattice/Fold` | None found by name in the clones | medium |
| Th42 | In a four taxon Felsenstein zone, parsimony converges to the wrong tree. | `Probability/StrongLaw`, `Tactic/Linarith` | Not searched for | medium |
| Th43 | Maximum likelihood on trees is consistent, with the conditions written out. | `Probability/StrongLaw`, `InformationTheory/KullbackLeibler/Basic` | Not searched for | hard |

### Sequence algorithms

| No. | Candidate theorem | Mathlib modules | Lean or other work found | Difficulty |
|---|---|---|---|---|
| Th44 | Needleman-Wunsch with linear gaps: the last cell of the table is the best score over all alignments. | `Data/List/Basic`, `Data/Finset/Lattice/Fold` | NeedlemanWunschLean; FormalChem `score_le_dp`; LeanAlign | medium |
| Th45 | Traceback returns an alignment that has the best score. | `Data/List/Basic` | FormalChem `traceback_attains`; NeedlemanWunschLean | medium |
| Th46 | Smith-Waterman gives the best local score; affine gaps need three states. | `Data/List/Infix`, `Data/Finset/Lattice/Fold` | FormalChem and LeanAlign | medium |
| Th47 | Edit distance is a metric on words. | `InformationTheory/Hamming`, `Data/List/Basic` | Mathlib has only Hamming distance | medium |
| Th48 | The Burrows-Wheeler transform can be inverted. | `Data/List/Rotate`, `Data/List/Sort`, `Data/List/Perm/Basic` | None found in Lean; Isabelle entry `BurrowsWheeler` | medium |
| Th49 | Backward search in an FM-index counts the occurrences of a pattern. | `Data/List/Sort`, `Data/List/Count`, `Data/List/Infix` | None found in Lean | hard |
| Th50 | A connected graph with all degrees even has an Euler circuit, and the version for directed multigraphs. | `Combinatorics/SimpleGraph/Trails`, `Combinatorics/Digraph/Basic` | Mathlib proves only that the degree condition is necessary | medium |
| Th51 | A genome in which no word of length k - 1 repeats is the only sequence with its k-mer list. | `Data/List/Nodup`, `Data/List/Infix`, `Combinatorics/Digraph/Basic` | None found by name | medium |
| Th52 | Lander-Waterman: the expected part of a genome that no read covers tends to e^(-c) at coverage c. | `Probability/Distributions/Poisson/PoissonLimitThm`, `Analysis/SpecialFunctions/Exponential` | None found by name | easy |
| Th53 | The Viterbi and forward algorithms for hidden Markov models are correct. | `Probability/ProbabilityMassFunction/Monad`, `Algebra/BigOperators/Ring/Finset` | Isabelle entry `Hidden_Markov_Models` | medium |
| Th54 | The standard genetic code maps 64 codons onto 20 amino acids and stop, so it cannot be injective, and two bases are too few. | `Data/Fintype/Card`, `Tactic/NormNum` | ATOMSLab LeanGenetics | easy |

### Biochemical kinetics

| No. | Candidate theorem | Mathlib modules | Lean or other work found | Difficulty |
|---|---|---|---|---|
| Th55 | Michaelis-Menten: the steady state of the complex gives v = Vmax S/(Km + S), with half of Vmax at S = Km. | `Tactic/FieldSimp`, `Tactic/Linarith` | BioLib; FormalChem | easy |
| Th56 | The error of the quasi steady state is bounded by an explicit small parameter on a finite time interval. | `Analysis/ODE/Gronwall`, `Analysis/ODE/ExistUnique` | FormalChem `Biochemistry/QSSA.lean`; crnt-lean slow and fast files | hard |
| Th57 | The Hill function rises strictly, and EC90/EC10 = 81^(1/n). | `Analysis/SpecialFunctions/Pow/Real`, `Analysis/SpecialFunctions/Pow/Deriv` | crnt-lean and grn-lean have monotone Hill factors | easy |
| Th58 | The Monod-Wyman-Changeux saturation curve has a Hill slope of at most n. | `Analysis/SpecialFunctions/Log/Deriv`, `Analysis/MeanInequalities` | FormalChem `hillSlope_bounds` | medium |
| Th59 | Kinetic proofreading: n discard steps give an error above f^(n+1), and the bound is sharp in the slow limit. | `Topology/Order/MonotoneConvergence`, `Tactic/FieldSimp` | FormalChem `cascade_strict_floor`, `sharp_floor_limit` | medium |
| Th60 | Mass action keeps concentrations at or above zero. | `Analysis/ODE/Gronwall`, `Analysis/ODE/ExistUnique` | crnt-lean | medium |
| Th61 | Each left null vector of the stoichiometric matrix gives a conserved total. | `Data/Matrix/Mul`, `Analysis/Calculus/MeanValue` | BioLib `dotProduct_trajectory_eq`; crnt-lean | easy |
| Th62 | Deficiency zero theorem: a weakly reversible network has one positive steady state in each class, for all rate constants. | `Analysis/Convex/Function`, `LinearAlgebra/Dimension/Finrank`, `Dynamics/OmegaLimit` | crnt-lean `deficiencyZeroTheorem` | hard |
| Th63 | Positive feedback with a Hill term has two stable states inside a stated parameter range. | `Topology/Order/IntermediateValue`, `Analysis/Calculus/Deriv/MeanValue` | grn-lean switch files | medium |

### Population dynamics

| No. | Candidate theorem | Mathlib modules | Lean or other work found | Difficulty |
|---|---|---|---|---|
| Th64 | The logistic curve is the only solution from a positive start, and it tends to K. | `Analysis/ODE/ExistUnique`, `Analysis/SpecialFunctions/ExpDeriv` | BioLib has rate lemmas; rhone-theory `hasDerivAt_logisticPop` | easy |
| Th65 | Lotka-Volterra: dx - c ln x + by - a ln y is constant along positive solutions. | `Analysis/SpecialFunctions/Log/Deriv`, `Analysis/Calculus/MeanValue` | lotka-volterra-lean `conservation_law` | easy |
| Th66 | The time average over one Lotka-Volterra cycle equals the equilibrium. | `MeasureTheory/Integral/IntervalIntegral/FundThmCalculus`, `Analysis/SpecialFunctions/Log/Deriv` | None found by name | medium |
| Th67 | All positive Lotka-Volterra orbits except the equilibrium are periodic. | `Dynamics/Flow`, `Dynamics/PeriodicPts/Defs`, `Analysis/Convex/Function` | crnt-lean has explicit Lotka periodic orbits | hard |
| Th68 | Two competitors with a positive coexistence point: it is locally stable exactly when a11 a22 > a12 a21. | `LinearAlgebra/Matrix/Charpoly/Basic`, `Algebra/QuadraticDiscriminant` | BioLib `Ecology/Competition.lean` has the field | medium |
| Th69 | Competitive exclusion: n species cannot all stay between positive bounds on fewer than n resources, if growth is linear in the resources and a stated generic condition holds. | `LinearAlgebra/Dimension/Finrank`, `Analysis/SpecialFunctions/Log/Deriv` | None found by name | medium |
| Th70 | Chemostat: substrate plus biomass divided by yield tends to the inflow level at rate D, and biomass washes out when its growth rate stays below D by a fixed margin. | `Analysis/ODE/Gronwall`, `Analysis/SpecificLimits/Basic` | None found by name | medium |
| Th71 | The Holling type II response follows from search time plus handling time. | `Tactic/FieldSimp` | BioLib saturation lemmas apply | easy |
| Th72 | A fixed point of a smooth one dimensional map attracts nearby points when the slope is below one in size. | `Topology/MetricSpace/Contracting`, `Analysis/Calculus/MeanValue` | None found by name | medium |

### Epidemics

| No. | Candidate theorem | Mathlib modules | Lean or other work found | Difficulty |
|---|---|---|---|---|
| Th73 | SIR: the total is constant, S never rises, and I rises exactly when S > gamma/beta. | `Analysis/Calculus/Deriv/MeanValue` | modeling-epidemics-in-lean `total_const`, `I_rising_iff` | easy |
| Th74 | SIR: S + I - (gamma/beta) ln S is constant. | `Analysis/SpecialFunctions/Log/Deriv` | modeling-epidemics-in-lean `V_const` | easy |
| Th75 | The final size equation r = 1 - e^(-R0 r) has exactly one root in (0,1) when R0 > 1 and none when R0 is at most 1. | `Topology/Order/IntermediateValue`, `Analysis/Convex/SpecificFunctions/Basic` | Pythia proves existence only | easy |
| Th76 | SIR: I(t) tends to 0 and S(t) tends to a positive limit that solves the final size equation. | `Topology/Order/MonotoneConvergence`, `Analysis/ODE/Gronwall` | None found by name | medium |
| Th77 | Herd immunity threshold 1 - 1/R0 in the well mixed model. | `Tactic/FieldSimp` | None found by name | easy |
| Th78 | Ross-Macdonald: a positive equilibrium exists exactly when R0 > 1. | `Tactic/FieldSimp`, `Tactic/Linarith` | modeling-epidemics-in-lean `xStar_pos_iff` | easy |
| Th79 | R0 as the spectral radius of F V^(-1): it is above 1 exactly when the disease free state is linearly unstable. | `Analysis/Normed/Algebra/Spectrum`, `LinearAlgebra/Matrix/ZMatrix`, `LinearAlgebra/Matrix/Irreducible/Defs` | No full proof found; chemlib and spectral-positivity have parts | hard |
| Th80 | Branching process: the extinction probability is the least fixed point of the generating function, and is below 1 when the mean is above 1. | `Probability/ProbabilityMassFunction/Monad`, `Topology/Order/MonotoneConvergence` | Not in Mathlib | medium |

### Age structure and Perron-Frobenius

| No. | Candidate theorem | Mathlib modules | Lean or other work found | Difficulty |
|---|---|---|---|---|
| Th81 | Perron-Frobenius for irreducible nonnegative matrices. | `LinearAlgebra/Matrix/Irreducible/Defs`, `Analysis/Convex/Birkhoff` | Not in Mathlib; chemlib `irreducible_perron`; spectral-positivity `perron_frobenius`; MCMC | hard |
| Th82 | The characteristic equation of a Leslie matrix is the discrete Euler-Lotka sum. | `LinearAlgebra/Matrix/Charpoly/Basic`, `LinearAlgebra/Matrix/Determinant/Basic` | None found by name | medium |
| Th83 | The Euler-Lotka equation with a finite life span has exactly one real root r, and r > 0 exactly when R0 > 1. | `Topology/Order/IntermediateValue`, `Analysis/Calculus/ParametricIntegral` | None found by name | medium |
| Th84 | A primitive Leslie matrix brings every nonzero start to the stable age structure. | `LinearAlgebra/Matrix/Irreducible/Defs`, `Analysis/Normed/Algebra/GelfandFormula` | MCMC has primitive matrix tools | hard |

### Membranes and neurons

| No. | Candidate theorem | Mathlib modules | Lean or other work found | Difficulty |
|---|---|---|---|---|
| Th85 | Nernst potential: zero flux with drift and diffusion gives (RT/zF) ln(out/in). | `Analysis/SpecialFunctions/Log/Deriv`, `Analysis/Calculus/MeanValue` | FormalChem `Ion.nernst` | easy |
| Th86 | Goldman flux and the Goldman-Hodgkin-Katz voltage follow from a constant field. | `Analysis/ODE/ExistUnique`, `Analysis/SpecialFunctions/ExpDeriv` | FormalChem `steadyFlux_eq_goldman` | medium |
| Th87 | Donnan equilibrium with a fixed charge has exactly one positive solution. | `Algebra/QuadraticDiscriminant`, `Analysis/SpecialFunctions/Pow/Real` | FormalChem has Donnan theorems | easy |
| Th88 | Steady cable: V0 e^(-x/L) is the only bounded solution on the half line. | `Analysis/ODE/ExistUnique`, `Analysis/SpecialFunctions/ExpDeriv` | Pythia proves two facts about the formula, not that it solves the equation | medium |
| Th89 | The heat kernel with leak solves the time dependent cable equation. | `Probability/Distributions/Gaussian/Real`, `Analysis/Calculus/ParametricIntegral` | None found by name | medium |
| Th90 | Leaky integrate and fire: closed solution, threshold current, and period tau ln((Vinf - Vreset)/(Vinf - Vth)). | `Analysis/SpecialFunctions/Log/Basic`, `Analysis/ODE/ExistUnique` | leanbio `lif_spiking_state_bounds`; Pythia | easy |
| Th91 | FitzHugh-Nagumo: a condition for a single fixed point and the trace and determinant test there. | `Algebra/QuadraticDiscriminant`, `LinearAlgebra/Matrix/Charpoly/Basic` | None found by name | medium |
| Th92 | Hopfield network: energy never rises under single updates, and each run that keeps changing must stop. | `LinearAlgebra/Matrix/Trace`, `Data/Fintype/Card` | hopfield-lean `convergence` | easy |
| Th93 | Hodgkin-Huxley: gates stay in [0,1], the voltage stays bounded, and a solution exists for all later times. | `Analysis/ODE/PicardLindelof`, `Analysis/ODE/Gronwall` | None found | hard |
| Th94 | FitzHugh-Nagumo has a stable limit cycle in a stated parameter range. | `Dynamics/OmegaLimit`, `Dynamics/Flow` | Needs Poincare-Bendixson, which is not in Mathlib and is conditional in crnt-lean | not possible now |
| Th95 | The Hodgkin-Huxley cable has a stable travelling action potential. | `Analysis/ODE/PicardLindelof` | Needs theory that I did not find in any Lean library | not possible now |

### Patterns, diffusion and scaling

| No. | Candidate theorem | Mathlib modules | Lean or other work found | Difficulty |
|---|---|---|---|---|
| Th96 | Turing's linear condition for two species, and no instability with equal diffusion rates. | `Algebra/QuadraticDiscriminant`, `Analysis/SpecialFunctions/Pow/Real` | leanbio `turing_instability_iff` | easy |
| Th97 | Fisher wave: a front that stays positive near zero needs speed at least 2 sqrt(rD). | `Algebra/QuadraticDiscriminant`, `Analysis/SpecialFunctions/ExpDeriv` | leanbio proposal `fisher-kpp-speed` has only the step on the quadratic | medium |
| Th98 | A nonlinear reaction and diffusion system has a stable Turing pattern on a bounded domain. | `Analysis/Calculus/Implicit` | Needs semigroup, bifurcation and spectral theory for these equations | not possible now |
| Th99 | Brownian motion: the mean squared displacement grows in proportion to time. | `Probability/BrownianMotion/Basic`, `Probability/Moments/Variance` | Mathlib has Brownian motion | easy |
| Th100 | Isometry: when all lengths scale by L, surface over volume scales by 1/L. | `MeasureTheory/Measure/Lebesgue/EqHaar` | leanbio Allometry has related files | easy |
| Th101 | Murray's law: minimum cost makes flow proportional to the cube of the radius, and cubes add at a junction. | `Analysis/Calculus/LocalExtr/Basic`, `Analysis/MeanInequalities` | leanbio `murray_cube_prop`, `murray_junction` | easy |
| Th102 | The network model of West, Brown and Enquist: its stated assumptions imply the exponent 3/4 in the large size limit. | `Analysis/SpecificLimits/Normed`, `Analysis/SpecialFunctions/Pow/Real` | None found by name | medium |

### Flux balance analysis

| No. | Candidate theorem | Mathlib modules | Lean or other work found | Difficulty |
|---|---|---|---|---|
| Th103 | Weak duality: each dual feasible point bounds the growth objective. | `Data/Matrix/Mul` | FormalChem `fba_weak_duality` | easy |
| Th104 | A bounded, nonempty flux polytope has an optimal flux. | `Topology/Order/Compact`, `Analysis/Convex/Extreme` | FormalChem `exists_fba_primal_optimal` | easy |
| Th105 | Strong duality for flux balance analysis. | `Analysis/Convex/Cone/InnerDual`, `Geometry/Convex/Cone/DualFinite` | FormalChem `fba_strong_duality` | hard |
| Th106 | Elementary flux modes are the extreme rays of the flux cone. | `Geometry/Convex/Cone/Pointed`, `Analysis/Convex/Extreme` | FormalChem `isEFM_iff_extremeRay` | medium |

### Evolutionary games

| No. | Candidate theorem | Mathlib modules | Lean or other work found | Difficulty |
|---|---|---|---|---|
| Th107 | An evolutionarily stable strategy is a symmetric Nash equilibrium. | `Tactic/Linarith` | GameTheory `IsESS.isNash_symmetric` | easy |
| Th108 | Hawk and dove: with cost C above value V, playing hawk with probability V/C is evolutionarily stable. | `Analysis/Convex/Function`, `Tactic/FieldSimp` | leanbio proposal `maynardsmith-hawk-dove` | easy |
| Th109 | The replicator equation keeps the simplex, and keeps absent types absent. | `Analysis/ODE/ExistUnique`, `Analysis/ODE/Gronwall` | rhone-theory and replicator-lean have the sum rule | medium |
| Th110 | An evolutionarily stable state attracts nearby states under the replicator equation, with relative entropy as the falling quantity. | `InformationTheory/KullbackLeibler/KLFun`, `Dynamics/OmegaLimit` | None found by name | hard |
| Th111 | Every finite game has a mixed Nash equilibrium. | `Analysis/Convex/StdSimplex`, `Topology/Order/Compact` | Mathlib has no Brouwer theorem; crnt-lean `brouwer_compact_convex` is the missing part | hard |

### Information, diagnosis and tests

| No. | Candidate theorem | Mathlib modules | Lean or other work found | Difficulty |
|---|---|---|---|---|
| Th112 | Four bases carry at most two bits per position, reached only at equal frequencies. | `Analysis/SpecialFunctions/Log/NegMulLog`, `Analysis/Convex/Jensen` | Mathlib has the parts | easy |
| Th113 | Processing data cannot raise the relative entropy between two hypotheses. | `InformationTheory/KullbackLeibler/DataProcessing` | Mathlib `klDiv_map_le` | easy |
| Th114 | In a growth bet on an environment, a cue raises long run growth by at most the mutual information. | `InformationTheory/KullbackLeibler/ChainRule`, `Probability/StrongLaw` | None found by name | medium |
| Th115 | Positive predictive value from sensitivity, specificity and prevalence. | `Probability/ConditionalProbability` | Descent `positivePredictiveValue_eq` | easy |
| Th116 | Positive predictive value rises with prevalence, for a test better than chance. | `Probability/ConditionalProbability`, `Tactic/FieldSimp` | None found by name | easy |
| Th117 | Hardy-Weinberg test with two alleles: the chi-square statistic equals n F^2, where F = 1 - observed/expected heterozygotes. | `Tactic/FieldSimp`, `Tactic/Ring` | None found by name | easy |
| Th118 | Exact test: given the allele counts, the heterozygote count has the stated conditional law. | `Data/Nat/Choose/Sum`, `Probability/ConditionalProbability` | None found by name | medium |
| Th119 | The Hardy-Weinberg statistic tends in law to chi-square with one degree of freedom. | `Probability/CentralLimitTheorem`, `Probability/Distributions/Gaussian/Real` | I found no chi-square law in Mathlib | hard |
The table has 119 candidates: 50 easy, 49 medium, 17 hard and 3 not possible now.

**What this means for Biology 3.0.** Start with 20 proofs that are easy or medium, and that carry a main line of a chapter: Th1, Th3, Th4, Th17, Th19, Th20, Th23, Th27, Th29, Th34, Th47, Th55, Th64, Th65, Th73, Th75, Th77, Th85, Th115 and Th117. They cover genetics, evolution, biochemistry, ecology, epidemics, neurons and diagnosis.

A second group fills gaps that I could not find filled in Lean: UPGMA (Th41), the Burrows-Wheeler transform (Th48), backward search (Th49), Euler circuits (Th50), unique assembly (Th51), competitive exclusion (Th69), the chemostat (Th70), the full final size result (Th75 and Th76) and Euler-Lotka (Th83). Th50 and the Perron-Frobenius theorem (Th81) are of general use, so they belong in Mathlib. Ask there first who works on them.

Cite, and do not prove again: Th12, Th22, Th39, Th40, Th56, Th62, Th105.

## 4.6 Design of the repository

Use the name `bio3-lean` with the namespace `Bio3`, next to `math3-lean` and `physics3-lean`. It is the companion of a book. It is not a rival to the community libraries.

```text
bio3-lean/
  lakefile.toml        Mathlib and Physlib at fixed commits
  lean-toolchain       the same as math3-lean
  Bio3/
    Core/              shared definitions: frequencies, simplex, models, solutions
    Units/             thin layer on Physlib units
    Genetics/          Th1 to Th32, Th117 to Th119
    Phylogeny/         Th33 to Th43
    Sequence/          Th44 to Th54, Th112
    Biochemistry/      Th55 to Th63, Th103 to Th106
    Population/        Th64 to Th84, Th107 to Th111
    Neuro/             Th85 to Th95
    Form/              Th96 to Th102
    Clinic/            Th115, Th116
  Exercises/  Solutions/
  scripts/             bookexport, checkaxioms, checkimports, ci.sh
  external.json        cited theorems of other projects
  book.json            label, Lean name, axioms, scope, for the handbook
```

**Dependencies.** Take Mathlib as a dependency. Take Physlib only where units or thermodynamics need it. Do not add the biology projects as Lake dependencies now. They use at least ten different toolchains, from v4.11.0 to v4.37.1. One Lake workspace builds with one toolchain and one Mathlib, so each added project could block the next move of our pin. Several projects are also only weeks or months old, so their names and files may still change.

**Citing.** `external.json` holds, for each cited theorem, the repository, commit, file, name, full statement, toolchain, licence, and the date on which we built it on server3 or server4. The book shows such a result as "proved in Lean by another project". It does not carry our own mark. If we need the proof itself, we port a short file with its licence and credit, or offer it to Mathlib with the consent of its author.

**Model first.** Each model is a Lean structure that has its assumptions as named fields. Each theorem takes that structure as input. Each structure has an example that meets all fields, so that no theorem is true only because its assumptions contradict each other. leanbio does this with its `witness` theorems.

**Checks in CI, on top of the physics rules.**

1. No `sorry`, no new axioms, and only `propext`, `Classical.choice` and `Quot.sound` in the audit.
2. No tied theorem may have the statement `True`, or be closed by `rfl` right after its own definition is unfolded, unless the label says "definition".
3. Each tied theorem has a scope line: what is assumed, and what is not claimed.
4. Each tied theorem has a witness for its assumptions.
5. A second person signs the statement, not only the proof.
6. Numbers from the Go simulations never enter as assumptions of a theorem.

**What "Lean checked" may say.** The mark covers one step from stated assumptions to a stated result.

| Allowed | Not allowed |
|---|---|
| "Under random mating with no selection, Lean checked that the ratios are p^2, 2pq, q^2." | "Lean proved that this population is in Hardy-Weinberg equilibrium." |
| "Lean checked that the SIR equations have a threshold at R0 = 1." | "Lean proved that the epidemic will end." |
| "Lean checked that this table method finds the best score for this scoring rule." | "Lean proved that these two genes share an ancestor." |
| "Lean checked the linear condition for Turing instability." | "Lean proved how the zebra gets its stripes." |
| "Lean checked the formula on real numbers." | "Lean checked the program", when the program uses floating point numbers and has no error bound |

Biology needs this care more than physics does. Many laws in biology hold on average, with exceptions, or only in a named setting. The data decide whether a model fits. So each box should sit next to the data or the experiment that tests the model.

**By age.** Follow the physics plan. Elementary and middle school pages have no Lean in the text. High school has at most one optional box in a chapter, such as Th1 or Th27. Undergraduate chapters check their main derivations. Graduate chapters cite the large theorems. Research chapters list the formal gaps, such as Th94, Th95 and Th98.

**Names.** These names are in use for Lean projects: BioLib, leanbio, BioLean (several owners), medlib, ecolib, chemlib, lean-biology. "Biolib" is also the name of older C and Python projects and of the biolib.com platform. A GitHub search on 2026-12-22 found no repository with the name `bio3-lean`. Do not use "Biolib".

**What this means for Biology 3.0.** Create `bio3-lean` with the 20 proofs above as its first milestone, and write the statement review and `external.json` before the first proof. Move its pin in the same pull request as math3-lean. Run all builds on server3 or server4.

## Sources

- https://github.com/leanprover/lean4/releases : Lean versions and dates.
- https://github.com/leanprover-community/mathlib4 : Mathlib tags, file list and all module paths, master commit 5159a472 of 2026-12-22.
- https://github.com/leanprover-community/physlib : Physlib folders, tag and toolchain.
- https://github.com/leanprover/cslib : CSLib folders, tags and toolchain.
- https://www.ulam.ai/research/lean-science.pdf : Chojecki, survey of Lean for science, 2026-02-18.
- https://github.com/marpaia/crnt-lean : deficiency zero, Brouwer, stated limits on oscillation results.
- https://github.com/marpaia/grn-lean : gene circuits with Hill kinetics.
- https://github.com/formal-phylogenetics/lean4-phylogenetics : four-point theorem, neighbour joining, coalescent, substitution models.
- https://github.com/CODEPhylo/phylolean : tree counts, Jukes-Cantor, Markov chains on tree space.
- https://github.com/cenozoic-works/rhone-theory : Price, Fisher, breeder, Moran and diffusion theorems.
- https://github.com/SauersML/Descent : genetic theory and predictive value.
- https://github.com/fractastical/leanbio : Wright-Fisher, Hamilton, Turing, Murray, with scope notes.
- https://github.com/yourbuddyconner/BioLib : reaction networks and growth, proof status table.
- https://github.com/FormalChem/chemlib and https://github.com/FormalChem/FormalChem : Perron-Frobenius, flux balance, quasi steady state, alignment, Goldman.
- https://github.com/TheFangLab/LeanAlign : alignment algorithms, by its README.
- https://github.com/CuteSurtr/NeedlemanWunschLean : Needleman-Wunsch proof.
- https://github.com/drewarrowood/modeling-epidemics-in-lean : epidemic models as a Lean text.
- https://github.com/jdhart81/ecolib : conservation ecology and its claims policy.
- https://github.com/athanor-ai/pythia : the statements quoted in 4.4.
- https://github.com/or4nge19/MCMC and https://github.com/mrdouglasny/spectral-positivity : Perron-Frobenius and related tools.
- https://github.com/elazarg/GameTheory : evolutionarily stable strategies.
- https://github.com/velvetmonkey/hopfield-lean , https://github.com/velvetmonkey/lotka-volterra-lean and https://github.com/velvetmonkey/replicator-lean : small model proofs.
- https://github.com/ATOMSLab/LeanGenetics and https://github.com/ATOMSLab/LeanLJ : code for two papers.
- https://github.com/cmungall/genome-lean , https://github.com/richardsondx/lean-biology , https://github.com/medlib-lean/medlib , https://github.com/dbolser/BioLean , https://github.com/continuouspi/lean-cpi : smaller or older projects and names in use.
- https://doi.org/10.1039/D3DD00077J and https://arxiv.org/abs/2210.12150 : Langmuir, BET and gas laws in Lean.
- https://doi.org/10.1080/00268976.2025.2539421 and https://arxiv.org/abs/2505.09095 : LeanLJ.
- https://arxiv.org/abs/2610.36343 : genetic code in Lean.
- https://zenodo.org/records/25297684 : working paper on evolutionary genomics in Lean, 2026-12-16, twenty theorems by its abstract.
- https://doi.org/10.1007/s10817-025-09735-8 and https://www.isa-afp.org/entries/SuffixArray.html : verified suffix array construction.
- https://doi.org/10.1145/3703595.3705883 and https://www.isa-afp.org/entries/BurrowsWheeler.html : Burrows-Wheeler transform.
- https://www.isa-afp.org/entries/Hidden_Markov_Models.html : forward and Viterbi algorithms.
- https://www.isa-afp.org/entries/Poincare_Bendixson.html , https://www.isa-afp.org/entries/Perron_Frobenius.html , https://www.isa-afp.org/entries/Stochastic_Matrices.html , https://www.isa-afp.org/entries/Ordinary_Differential_Equations.html and https://www.isa-afp.org/entries/LP_Duality.html : general tools in Isabelle.
- https://github.com/isabelle-prover/mirror-afp-devel : the 1,043 entry records searched for biology words.
- https://doi.org/10.1371/journal.pone.0180179 : pathways and kinetics in HOL Light.
- https://doi.org/10.1049/iet-syb.2020.0026 : synthetic biology in higher-order logic.
- https://arxiv.org/abs/2501.00541 : dialysis control in HOL Light.
- https://arxiv.org/abs/2505.05362 and https://doi.org/10.1007/s11704-020-0029-6 : neuronal archetypes.
- https://github.com/CharlesCNorton/hardyweinberg-verified : Hardy-Weinberg in Rocq.
- https://academic.oup.com/bib/article/26/4/bbaf383/8221466 : checks of bioinformatics libraries.
- https://arxiv.org/abs/1512.08083 : heart and defibrillator model.
- https://arxiv.org/abs/1407.1524 : cardiac cell models with delta decisions.
- https://doi.org/10.1007/978-3-319-23820-3_1 : artificial pancreas and runtime verification (bibliographic record only).

## Not confirmed in this section

- No Lean project was built or audited. All statements on `sorry` come from a text search or from the project itself.
- The content of LeanAlign, Descent and most of rhone-theory was not read in depth. I checked only the named theorems.
- "K-Lean: Machine-Verified Formal Proofs for Computational Biology" (Research Square, rs-10086537) shows only its title at the source. A search extract gives 94 results and a claim to be the first in its field. I could not check either one.
- The Zenodo working paper was checked at its abstract page. I did not see its Lean files.
- The artificial pancreas chapter was checked only in the Crossref record. I did not read its text.
- I found no proof in KeYmaera X, Isabelle or Rocq of an insulin controller or a pacemaker. The search budget ended before I could search this field, or Rocq work on phylogenetics and epidemics, a second time. Absence is not shown.
- Search results named work on a generic infusion pump with KeYmaera X (Liebrenz, Herber, Glesner, 2020). I saw only its record.
- The difficulty levels are estimates. The first ten proofs will show how good they are.
- Names on package registries other than GitHub were not checked.
