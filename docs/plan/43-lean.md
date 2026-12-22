# Lean in a biology handbook

This file gives the place of Lean in Biology 3.0: what Lean checks, what it cannot check, the first theorems, the layout of `biology-lean`, and how a Lean box ties to the text. Decision K11 holds everywhere: Lean checks mathematics, not life. The facts about other projects come from [part 4 of the research](research/4-lean.md), read on 2026-12-22.

## What Lean checks

| Kind | Example | Where it shows |
| --- | --- | --- |
| A result of a model | Random mating gives the genotype frequencies p², 2pq and q² in one generation | A Lean box after the statement, with the name of the theorem and a link to the source |
| A step of a derivation | From the steady state of the enzyme complex to v = Vmax S/(Km + S) | A Lean box after the derivation |
| A limit of a model | Hamilton's simple rule fails when helpers gain more together than alone: one numeric counterexample | A Lean box beside the text that names the limit |
| An algorithm | The table method of Needleman and Wunsch finds the best score for a scoring rule | A Lean box in the chapter, next to the Go program |
| The arithmetic of a test | The predictive value of a medical test from its sensitivity, its specificity and the prevalence | A Lean box, and a small mark beside an exact worked result |

## What Lean does not check

1. That a model describes a living thing. A box says "if mating is random and nothing else acts, then the ratios are these". Counts of real plants and animals say whether mating is random. Each box stands next to the data or the experiment that tests its assumption.
2. The Go simulations. A theorem on real numbers does not cover a program that uses floating point numbers. The Go tests check the programs (42-figures-and-code.md).
3. Most of biology. Anatomy, cell biology, natural history and medicine rest on observation, and a chapter on them has no Lean box. The volume plan says "little support" with the reason. That is not a defect of the chapter.
4. Results that need theory that no Lean library has today: a stable limit cycle of the FitzHugh-Nagumo model, the travelling action potential of Hodgkin and Huxley, a stable Turing pattern of a nonlinear system. A research chapter names them as formal gaps.

## What the words may say

| The book may write | The book never writes |
| --- | --- |
| "Under random mating with no selection, Lean checked that the ratios are p², 2pq, q²." | "Lean proved that this population is in Hardy-Weinberg equilibrium." |
| "Lean checked that the SIR equations have a threshold at R₀ = 1." | "Lean proved that the epidemic will end." |
| "Lean checked that this method finds the best score for this scoring rule." | "Lean proved that these two genes share an ancestor." |
| "Lean checked the linear condition for Turing instability." | "Lean proved how the zebra gets its stripes." |
| "Lean checked the formula on real numbers." | "Lean checked the program." |

## The libraries

**Mathlib.** `biology-lean` pins the same Mathlib and the same Lean as `math3-lean`, so that a theorem of Math 3.0 and its use here have the same name. On 2026-12-22 `physics3-lean` is on v4.36.0, and Mathlib has the tag v4.37.1. The pin moves when `math3-lean` moves. It never follows the main branch of Mathlib. Mathlib has martingales with optional stopping, the central limit theorem, Brownian motion, Gronwall bounds, the theorem of Picard and Lindelöf, relative entropy, and stochastic matrices. It has no Perron-Frobenius theorem, no Brouwer theorem, no branching processes, no edit distance and no chi-square law, as far as a search shows.

**Physlib.** Not a dependency. The physical chemistry that a volume needs (Nernst, Donnan, diffusion) is stated on real numbers with its units in words. If a volume needs a theorem of Physlib, the pull request that adds the dependency gives the reason and the cost in build time.

**Projects on biology.** Many small libraries exist, among them crnt-lean (reaction networks), lean4-phylogenetics and phylolean (trees), rhone-theory (population genetics), leanbio, FormalChem (biochemistry) and modeling-epidemics-in-lean. They use at least ten different toolchains, so none of them is a Lake dependency. The book cites their large theorems through `external.json` (below). Our work is easy and medium proofs, good statements, and the tie of each proof to a figure and to data.

## The first twenty theorems

The numbers Th1 to Th119 are those of the candidate list in [part 4 of the research](research/4-lean.md) (they are not volume codes). The list has 50 easy, 49 medium, 17 hard and 3 not possible today. These levels are estimates that nobody has tested. The first twenty carry the main line of a chapter.

| No. | Theorem | Home |
| --- | --- | --- |
| Th1 | Random mating gives p², 2pq, q² in one generation, and the allele frequency stays the same | E2 |
| Th27 | A cross of two heterozygotes gives 3:1, and two independent genes give 9:3:3:1 | G1 |
| Th29 | Linkage disequilibrium falls as (1 − r)ᵗ | E2 |
| Th117 | The chi-square value of the Hardy-Weinberg test is nF² | E2 |
| Th3 | The change of an allele frequency under selection at one gene | E1 |
| Th4 | With heterozygote advantage, every start strictly between 0 and 1 goes to the inner equilibrium | E2 |
| Th17 | The Price equation | E8 |
| Th19 | Hamilton's rule in the additive game: the helper spreads exactly when rb > c | N2 |
| Th20 | Hamilton's simple rule fails with synergy: one counterexample | N9 |
| Th23 | The breeder's equation R = h²S, when offspring regress on parents along a line | G10 |
| Th34 | The Jukes-Cantor distance inverts the expected share of different sites, for p < 3/4 | E3 |
| Th47 | Edit distance is a metric on words | G5 |
| Th55 | The steady state of an enzyme gives the Michaelis-Menten curve, with half of Vmax at S = Km | M1 |
| Th64 | The logistic curve is the only solution from a positive start, and it goes to K | L2 |
| Th65 | The conserved quantity of the Lotka-Volterra equations | L2 |
| Th73 | In the SIR model the total stays the same, and infections rise exactly when S > γ/β | H4 |
| Th75 | The final size equation has one root between 0 and 1 when R₀ > 1, and none when R₀ ≤ 1 | H9 |
| Th77 | The herd immunity threshold 1 − 1/R₀ in the well mixed model | H4 |
| Th85 | The Nernst potential from zero net flux | N1 |
| Th115 | The predictive value of a test from sensitivity, specificity and prevalence | H4 |

A second group fills gaps where a search of the cloned projects found no Lean proof: UPGMA on an ultrametric (Th41, E3), the Burrows-Wheeler transform (Th48, G5), backward search in an FM-index (Th49, G5), Euler circuits (Th50, G5), unique assembly from k-mers (Th51, G5), competitive exclusion (Th69, L7), the chemostat (Th70, B3), the long run of an epidemic (Th76, H9) and the Euler-Lotka equation (Th83, L2). Euler circuits are of general use, so they go to Mathlib first, after a question to its community about who works on them.

The sample chapter "Why cells are small" (C1, v0.4.0) uses Th100: when all lengths grow by the factor L, the surface for each unit of volume falls as 1/L.

Cited and not proved again: Th12 (the diffusion limit of Wright-Fisher), Th22 (Fisher's theorem with diploids), Th39 (the four-point condition), Th40 (neighbour joining), Th56 (the error of the quasi steady state), Th62 (deficiency zero) and Th105 (strong duality of flux balance).

## The layout of biology-lean

The layout is that of `physics3-lean`: one library for each volume, so that a chapter finds its proofs under its own code.

```
biology-lean/
  lakefile.toml        # Mathlib at a fixed tag
  lake-manifest.json   # the exact commits
  lean-toolchain       # the same as math3-lean
  volumes.json         # the prerequisites of each volume, from the roadmap; checkimports reads it
  external.json        # the cited theorems of other projects
  Biology/
    Core/              # what two or more volumes need: the attribute book, frequencies, the simplex, models
    G1/                # one folder for each volume, namespace Biology.G1
      Ch04Mendel.lean  # one file for each chapter with Lean boxes
    Exercises/         # the Lean form of the problems, each with a stub that holds sorry
    Solutions/         # one complete proof for each problem
  BiologyTest/         # the tests of the attribute and of the export
  scripts/             # bookexport (writes book.json), checkaxioms, checkimports, ci.sh
```

`book.json` is the bridge, as in Math 3.0 and Physics 3.0. A tied declaration carries `@[book "label"]`, `lake exe bookexport` writes the file, and the handbook keeps a copy in `lean/book.json` at the commit that `EDITION` pins. The rules L001 to L006 of `bhb check` read it.

## Statements before proofs

A finished proof can still be the proof of an empty statement. The research found a public theorem with a promising name whose statement is `True`, and another that defines the answer and then proves that it equals its own definition. So the review of the statement comes before the review of the proof.

1. **A model is a structure.** Its assumptions are named fields, and each theorem takes the structure as input. The reader sees the assumptions as a list.
2. **Each structure has a witness.** An example meets all its fields, so that no theorem is true only because its assumptions contradict each other.
3. **Each tied theorem has a scope line** in its docstring: what is assumed, and what is not claimed. The box prints it.
4. **No empty theorem.** A tied theorem whose statement is `True`, or that `rfl` closes after its own definition is unfolded, fails, unless the label is a definition.
5. **Numbers of a simulation never enter a theorem** as an assumption.
6. **A second reader signs the statement** and answers one question in the pull request: could this be true for a trivial reason?
7. No `sorry` and no `axiom` in a tied theorem. Only `propext`, `Classical.choice` and `Quot.sound` appear in the audit.

## Theorems of other projects

`external.json` has one entry for each cited theorem: the repository, the commit, the file, the name, the full statement, the toolchain, the licence, and the date of our own build of that commit on server3 or server4. An entry with no build date cannot appear in a book. The box then says "proved in Lean by another project", names the project, and does not carry our mark. When a short proof is better in our repository, it is ported with its licence and its credit. A project with no licence file is read and never copied.

## Work in other provers and in model checking

Isabelle has verified suffix arrays, the Burrows-Wheeler transform, and the forward and Viterbi algorithms of hidden Markov models. HOL Light has pathway and kinetics work, and Rocq has small neuron circuits. The chapters cite them where they teach the same subject, and they guide the Lean proofs of G5. Work on pacemakers, defibrillators and insulin controllers is mostly model checking and runtime checking: it explores a model or watches a run. The medicine volumes present it as that, never as "proved safe".

## Targets for each level

| Level | Target |
| --- | --- |
| elementary, middle | No Lean in the text. Exact worked numbers are checked in the background |
| high | At most one optional box in a chapter, such as Th1 or Th27 |
| undergraduate | The main derivations of the models of each chapter, where Lean can state them |
| graduate | The theorems that the volume states as theorems; the large ones are cited |
| research | What the libraries can state; the formal gaps of the field are listed as open problems |

## Where Lean runs

Lean never runs on the Mac. Every Lean command runs on server3 or server4 in `~/biology/biology-lean`, apart from the workspaces of Math 3.0, Physics 3.0 and TAOCP. The build takes one of the shared Lean slots, limits its jobs, and uses the Mathlib cache. CI runs the same `scripts/ci.sh` with the Mathlib cache on each pull request.

## Rules

1. A box shows the statement in Lean and in words. The words say what is checked and what is assumed.
2. A box stands next to the data, the experiment or the case that tests its assumption.
3. The text does not wait for Lean. A statement with no tie is a warning until the volume is complete, and a written reason is a valid answer.
4. A move of the Mathlib pin runs the full build first. A box that breaks is fixed in the same pull request.
5. The first milestone of `biology-lean` after the skeleton has the statement review, `external.json` and the theorems of the pilots C1 and G1. The rest of the twenty come with their volumes.
