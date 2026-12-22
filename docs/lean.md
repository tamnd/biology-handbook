# How a statement ties to Lean

This page tells a writer what Lean means for the Markdown of Biology 3.0. The Lean source is in [tamnd/biology-lean](https://github.com/tamnd/biology-lean), on Mathlib. The reasons are in [plan/43-lean.md](plan/43-lean.md).

## 1. What Lean checks and what it does not

Lean checks mathematics. It never checks that a model describes a living thing: experiments and data do that (K11). The book says which mathematical step Lean checked, and what the step assumes.

| Lean checks | Example |
| --- | --- |
| A result of a model | After random mating with no selection, the genotypes have the frequencies $p^2$, $2pq$, $q^2$ |
| A step of a derivation | The surface per volume of a cube falls as one over its side |
| The correctness of an algorithm | An alignment method finds the best score for its scoring rule |
| The arithmetic of a worked example | An exact result, such as a rational number |

Lean does not check:

1. that a model fits a cell, a body or a population;
2. that the data are right, or that a sample is fair;
3. a limit or an approximation, unless the text states it as an inequality with a bound;
4. a program and the numbers of a simulation, which the Go tests check;
5. results that need theory that no Lean library has. A research chapter names them as formal gaps.

The words of the text keep to this:

| The book may write | The book never writes |
| --- | --- |
| "Under random mating with no selection, Lean checked that the ratios are $p^2$, $2pq$, $q^2$." | "Lean proved that this population is in Hardy-Weinberg equilibrium." |
| "Lean checked that the SIR equations have a threshold at $R_0 = 1$." | "Lean proved that the epidemic will end." |
| "Lean checked the formula on real numbers." | "Lean checked the program." |

## 2. The two ends of a tie

The tie is the label of the block. In the handbook the writer gives the block its label and nothing more:

```markdown
::: proposition prop:genotype-sum (The genotype frequencies add to 1)
...
:::
```

In biology-lean the declaration carries the same label:

```lean
@[book "prop:genotype-sum"]
theorem TwoAlleles.genotype_sum (a : TwoAlleles) : a.p ^ 2 + 2 * a.p * a.q + a.q ^ 2 = 1 := by
  linear_combination (a.p + a.q + 1) * a.add_eq_one
```

The Markdown never names the Lean declaration. A rename in Lean changes nothing in the text. A label never changes after a release. The kinds that can have a tie are `law`, `mod`, `def`, `der`, `thm`, `prop`, `lem`, `cor`, `alg` and `exr`. The kinds `principle`, `mechanism` and `evidence` speak about living things and have no tie.

## 3. The libraries

- **Mathlib only.** biology-lean pins the same Lean and the same Mathlib as math3-lean, so that a theorem of Math 3.0 and its use in Biology 3.0 have the same name. The pin moves when math3-lean moves.
- **Physlib is not a dependency.** The physical chemistry of a volume is stated on real numbers, with its units in words.
- **Theorems of other projects.** Many small Lean projects on biology exist, each on its own toolchain. `external.json` lists the theorems that the book cites, with the commit, the licence and the date of our own build. The box then says "proved in Lean by another project" and names it. An entry with no build date cannot appear in a book.
- **The layout.** `Biology/Core/` has what two or more volumes need. Each volume has a folder `Biology/<code>/`, with one file for each chapter that has boxes, as `Biology/G1/Ch04Mendel.lean`.

## 4. The statement comes before the proof

A finished proof can still be the proof of an empty statement. So the review reads the statement first:

1. A model is a structure, and its assumptions are named fields.
2. Each structure has an example that meets all its fields.
3. The docstring has a scope line: what is assumed, and what is not claimed. The box prints it.
4. A theorem that is true only by its own definition is a fault.
5. No number of a simulation enters a theorem as an assumption.
6. A second reader signs the statement and answers one question: could this be true for a trivial reason?

**A statement without a tie.** The text does not wait for Lean.

- A block with no Lean form carries the reason: `{lean="none: an empirical law; the evidence is the lab"}`.
- A missing tie with no reason is a warning until the volume is complete.
- At graduate and research level, a statement can be a `def` of type `Prop` before anyone proves it. Never an `axiom`, never a `sorry`.
- A problem marked `lean=true` has its statement in the library `Exercises` with a `sorry` stub and no label, and its proof in `Solutions`.

## 5. Targets for each level

| Level | Target |
| --- | --- |
| elementary, middle | No Lean in the text. Exact worked numbers are checked in the background |
| high | At most one box in a chapter, for the curious reader |
| undergraduate | The main derivations of the models of each chapter, where Lean can state them |
| graduate | The theorems that the volume states as theorems; the large ones are cited |
| research | What the libraries can state. The formal gaps of the field are open problems |

Most chapters of biology have no model, and then they have no box. That is not a fault.

## 6. The Lean box

```markdown
::: lean prop:genotype-sum
:::
```

- **The box is generated from `book.json`.** Nobody copies a Lean statement into the text by hand.
- **The box stands beside the data, the experiment or the case** that tests the assumptions of the model.
- **The words of the box say what is checked and what is assumed.** The second reader checks them against the Lean statement.
- **No `sorry` and no `axiom` in a released box.**
- **At most one box in each section** at undergraduate level. The other ties show as a small mark and in the appendix "Formal statements".

## 7. book.json and the pin

`lake exe bookexport` in biology-lean writes `book.json`: one entry for each tied declaration, with its label, kind, Lean name, file, lines, statement, docstring and axioms.

The handbook does not build Lean. `EDITION` pins one commit of biology-lean with its Lean and Mathlib versions. `lean/book.json` is the copy of `book.json` at that commit. A move of the pin is its own pull request: it changes `EDITION`, copies the new `book.json`, and passes `bhb check`. A move of the Mathlib pin runs the full build first, and a box that breaks is fixed in the same pull request. Lean runs only on server3 or server4 (K23).

## 8. What bhb check looks at

| Code | Check |
| --- | --- |
| L001 | Each statement of a kind with a tie expected has a tie in `book.json` or a reason `lean="none: ..."` |
| L002 | Each tie names a label of a matching kind in its volume |
| L003 | At school and undergraduate level, each tie has a complete proof and only the three standard axioms: `propext`, `Classical.choice` and `Quot.sound` |
| L004 | At graduate and research level, a statement-only tie is a warning |
| L005 | `lean/book.json` comes from the commit that `EDITION` pins |
| L006 | Each Lean box names a tied label |

The kinds with a tie expected are in [content-format.md](content-format.md), section 5. The other checks are in [quality.md](quality.md).
