# Contributing to Biology 3.0

Thank you for helping. The repository is public, and the smallest contribution counts. An issue that points out a wrong label on a picture, a number with no source or an unclear sentence helps every later reader. This file gives the rules in short. The full rules are in these files:

- [docs/writing.md](docs/writing.md): the writing standard
- [docs/content-format.md](docs/content-format.md): the source format
- [docs/quality.md](docs/quality.md): the checks and the review
- [docs/figures.md](docs/figures.md) and [docs/images.md](docs/images.md): the figure programs and the real images
- [docs/languages.md](docs/languages.md): English and Vietnamese
- [docs/lean.md](docs/lean.md): the ties to Lean
- [docs/content-policy.md](docs/content-policy.md): what the handbook does not teach

The plan behind them is in `docs/plan/`.

## The writing rules in short

### The voice

- Write plain English in the style of ASD-STE100: short sentences (at most 20 words in an instruction, at most 25 in a description), one idea in each sentence, one meaning for each word, and the active voice.
- The reader is "you" and the author is "we". Never write "the reader" in the text.
- Evolution has no aim and no ladder. Write "Giraffes with longer necks left more young", not "Giraffes grew long necks to reach leaves".
- Say what is seen and what is inferred. Say in which organisms a statement holds. A link is not a cause.
- No hype and no false ease: none of the words of `style/banned.yaml`. `bhb check` looks for them.
- No em dash and no en dash. A range uses "to": "pages 3 to 7".
- One paragraph is one line in the source.
- No idioms and no word play, so that the text translates well.

### The chapter

- Each section answers three questions in this order: What do we see? How does it work? How do we know?
- The name of a thing comes after the reader has seen it. Each level has a budget for new terms.
- A chapter has 15 parts, from the opening plate to the notes. `docs/writing.md`, section 3, has the list.
- Each chapter has at least 15 problems on the ladder ★ to ★★★, of at least five of the seven kinds: recall with a reason, interpret, predict, design, compute, data and judge. No problem asks only for a name.

### Evidence, numbers and names

- Each main claim has its evidence: what was done, with which control, what came out, and what that rules out. Or it has a data lab.
- Each number has its organism, its condition and its source. No physical constant is typed by hand: write `\const{R}`.
- Each concept has one home, the section that defines it, with the term in bold. Other places recall it, as `[[osmosis]]`.
- A species has its common name first and its scientific name once in each chapter.

### Labs and safety

- Each home lab has a safety box, a control and at least five replicates. Nobody opens a plate or a bag with unknown growth, uses blood, saliva or urine, or changes the genes of a living thing at home.
- A chapter that names a pathogen or a toxin follows `docs/content-policy.md`, and its pull request answers the five questions there.
- The health chapters explain and give no medical advice.
- A question about the safety of a lab gets an issue with the "Safety" template on the day you find it. A text that could help someone to do harm goes to the private channel of [SECURITY.md](SECURITY.md), never to a public issue.

### Pictures, simulations and data

- Each figure is a program in `figs/<code>/`, or a real image with an open licence and a record in `images/<code>/`. No image generators, and no copies from books or papers.
- Each simulation is a Go program with a test in `sims/<code>/`. Each data set is a folder in `data/<code>/` with its fetch script, checksums, licence and citation.

## The workflow of a pull request

1. Open an issue first for a new chapter that needs discussion or for a doubt about the biology. A doubt (a number that differs between sources, a claim that may be out of date) gets an issue with the label `doubt` on the day you find it.
2. Make a branch from `main`, named `<kind>/<code>-<slug>`, as `chapter/C1-why-cells-are-small` or `fix/C1-scale-bar`.
3. Write one chapter for each pull request, in English and in Vietnamese. When a chapter has Lean boxes, its Lean part goes into a pull request of tamnd/biology-lean with the same chapter in its title. The Lean pull request merges first, and the handbook pull request moves the pin in `EDITION`.
4. Run the checks (below) and fill in the pull request template: the changes, the checks with the host and the commit, the measures, evidence and names, safety, and the doubts.
5. Give the pull request a short, plain title, as "C1 Chapter 2: Why cells are small", the labels that fit (`kind/...`, `vol/...`, `shelf/...`, `lang/vi`) and the milestone of the volume.
6. A second reader reviews the chapter with the seven steps of `docs/quality.md`.
7. The pull request is merged with a squash merge, and the branch is deleted.

A pull request that changes a released label, a concept home, a quantity symbol or a volume code says "Breaking:" in its body. Each chapter pull request adds a line to `CHANGELOG.md`.

## The checks

Install `bhb` from tamnd/biology-agent at the release that `EDITION` names (see `README.md`), then run in the root of the repository:

```sh
bhb check
bhb build --all --draft
```

`bhb check` must report 0 faults. Build books on a server, not on a laptop. `scripts/ci.sh` does all of it in one go. It installs `bhb` at the tag in `EDITION` with `uv`, and checks the roadmap and the dashes. It runs gofmt, go vet and go test on the Go modules `sims/` and `examples/`, and then `bhb check`. Add `--build` for the draft build. To test against a local checkout of biology-agent, run `BHB_SRC=../biology-agent scripts/ci.sh`. CI runs the same script, and a pull request without the result of the checks is not merged.

You do not need Lean to check the handbook: `bhb check` reads the copy of the Lean export in `lean/book.json`.

## Licences of contributions

By opening a pull request, you agree that your text and figures are published under CC BY-NC-SA 4.0 (`LICENSE`), and your figure programs, simulations, code examples and scripts under the MIT licence (`LICENSE-CODE`). A photograph of your own has the licence that you write in its record. Do not add text or pictures of others without a licence that allows it.
