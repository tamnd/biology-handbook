# 45. Architecture

This file gives the repositories, the toolchain, the layout of the content, the build and the servers of Biology 3.0. The rule is decision K1: Biology 3.0 starts from a copy of the four repositories of Physics 3.0 and adds what biology needs. Work on Biology 3.0 never changes a repository of Math 3.0 or Physics 3.0.

## The repositories

| Repository | What it holds | Copied from |
| --- | --- | --- |
| `tamnd/biology-handbook` | The content: text in English and Vietnamese, registries, references, figure programs, images with their sidecars, Go simulations, data scripts, the plan in `docs/plan/` | The layout, the docs and the CI of `tamnd/physics3-handbook` |
| `tamnd/biology-lean` | The Lean source, on Mathlib (43-lean.md) | `tamnd/physics3-lean`, without Physlib |
| `tamnd/biology-agent` | The toolchain `bhb`: checks, PDF, EPUB and web builds, the picture library, the site tools | `phb` of `tamnd/physics3-agent` |
| `tamnd/biology` | The shell of the website (46-site.md) | `tamnd/physics3` |

All four are public, as their siblings are. The licences are the same: CC BY-NC-SA 4.0 for the text and the figures, MIT for the code, Apache 2.0 for the Lean source. Each photograph keeps the licence of its author.

**One warning on image licences.** The text has a licence with "non-commercial" and "share alike". A picture under CC BY or CC0 can go into it. A picture under CC BY-SA can stand beside the text as a separate work with its own licence and credit, but it cannot be merged into a new figure of the handbook under another licence. A picture under a "no derivatives" licence is shown whole or not used. `bhb images` knows these rules (44-numbers-and-data.md).

## The toolchain

`bhb` is a copy of `phb`: Python 3.14 with `uv`, pandoc and Tectonic. The package, the command and the variables carry the new name (`bhb`, `BHB_ROOT`, `BHB_SRC`), so that the three tools can be installed on the same host. It keeps the content format, the units check, the constants, the computed examples, the data folders, the simulation tools and the safety check of `phb`.

### What biology adds to bhb

| Addition | What it does | Milestone |
| --- | --- | --- |
| Biology block kinds | principle, mechanism, evidence, organism, case, field, tree, compare (40-the-chapter.md), with their strings in English and Vietnamese | v0.2.0 |
| `bhb/names.py` | The name budget: counts the new terms of each section and each chapter from the concept marks and the registries | v0.2.0 |
| `bhb/organisms.py` | Reads `organisms.yaml`; a species in the text must be there; sets the name in italics, in full at first use and short after it; the common name in each language; checks the taxonomy number against a pinned copy of the NCBI Taxonomy | v0.2.0 |
| `bhb/molecules.py` | Reads `molecules.yaml`; approved gene symbols with the style of each species; protein and small molecule entries; the hint text of the first use | v0.2.0 |
| `bhb/evidence.py` | An `evidence` block has its question, method, control, result and source; a `principle` has a scope and a link to evidence | v0.2.0 |
| `bhb/safety.py` | The list of 41-experiments.md: no culture of unknown microbes, no body fluids of other people, no strong chemicals; the words that ask for a biosecurity reading | v0.2.0 |
| `bhb/images.py` | Real images: sidecar, credit, licence rules, size, scale bar; the list of credits at the end of each book | v0.3.0 |
| `bhb.figlib.bio` | The parts library of 42-figures-and-code.md | v0.3.0 |
| `bhb.figlib.mol` | Molecules from coordinate files (ribbon, surface, atoms, outline) and chemical structures from SMILES | v0.3.0 |
| `bhb.figlib.tree` | Phylogenies, pedigrees and lineages from tree files | v0.3.0 |
| `bhb.figlib.maps` | Maps from open base data and occurrence data | v0.3.0 |
| `bhb roadmap check` | The checks of roadmap/README.md, the port of `catalogue.py` and `regen.py` | v0.2.0 |

Each addition has tests in biology-agent and runs on the test volume Z0 in `testdata/`.

## The layout of biology-handbook

```
biology-handbook/
  EDITION                    # the pins: bhb, biology-lean, Mathlib, Lean, Python, the taxonomy date
  roadmap.yaml               # the shelves and the volumes, generated from the catalogue
  concepts/                  # one concept, one home (K6): S.yaml, F.yaml, M.yaml and the other shelves
  organisms.yaml             # each species: names, taxonomy number, silhouette, notes
  molecules.yaml             # each gene, protein, small molecule: symbol, entries, hint
  quantities.yaml            # each quantity with its symbol, unit and home
  numbers.yaml               # measured numbers with organism, condition, range and source
  constants.yaml             # physical constants, as in Physics 3.0
  refs/                      # the references, one YAML file for each work
  style/banned.yaml          # the words that the style check refuses
  content/
    series.yaml
    C1-cell-biology/         # one folder for each volume: <code>-<slug>
      volume.yaml
      02-why-cells-are-small/
        index.md             # the opening of the chapter (English)
        01-*.md              # one file for each section
  i18n/
    languages.yaml
    vi/glossary.yaml
    vi/C1-cell-biology/      # the Vietnamese text, with the same folders and file names
  figs/C1/                   # one program for each figure
  images/C1/                 # photographs and micrographs, each with its sidecar
  examples/C1/               # Go code that the text prints, with tests
  sims/lib/                  # the shared simulation packages
  sims/C1/                   # Go simulations, each with a _test.go file
  data/C1/                   # fetch scripts, checksums, licences, extracts
  docs/plan/                 # this plan, with roadmap/ and its tools
  scripts/ci.sh              # the same steps as CI, for a server
```

Images are kept small: at most 400 KB for a photograph in the repository, at 300 dots per inch at print size. The original is fetched by a script with its checksum when it is needed again. If `images/` passes 1 GB, it moves to its own repository or to a store of large files; the decision is taken before that point (51-open-questions.md).

## Simulations in Go

The Go module is `github.com/tamnd/biology-handbook/sims`. Each simulation has a package with the model, a test against a known result, a command that writes the data for the figures, and a WebAssembly build for the site. Random models use one seeded source that is passed in, never the global one, so that a figure can be made again.

## The build

| Step | Command | Where |
| --- | --- | --- |
| Check the content | `bhb check` | The Mac (Python only), or a server |
| Check the roadmap | `python3 docs/plan/roadmap/tools/catalogue.py check` | The Mac or a server |
| Figures | `bhb figs` | A server |
| Simulations | `go test ./...` in `sims/`, then the WebAssembly build | A server |
| Lean | `lake build` in biology-lean | server3 or server4 only |
| Books | `bhb build` (PDF with Tectonic, EPUB) | A server |
| Website | `bhb site build`, then the deploy of 46-site.md | A server, then the Mac |

## The servers

| Host | Use for Biology 3.0 |
| --- | --- |
| server3 | Lean (biology-lean in `~/biology/`), the book build, the data cache |
| server4 | The book build and Go tests. Shared with other sessions: its own folder `~/biology/`, few jobs at a time. Its disk is almost full, so old build folders of this project are removed after each release |
| server1 | Small jobs: `bhb check`, Go tests of one volume, figures of one chapter |
| server2 | Small jobs only; little free disk |

No rented hosts. Only the folder `~/biology` and the folders in it belong to this project. Nothing else on a server is changed or deleted.

## CI and merging

Each repository has GitHub Actions workflows in the form of Physics 3.0: pinned actions, read-only permissions by default, concurrency groups, caches. Physics 3.0 showed what slows a project with many writers, so these rules hold from the start.

1. **A pull request is checked in a fresh clone** on a server before it is opened, so that a missing file is found there and not in CI.
2. **Merge trains.** Ready pull requests are merged into one train branch, CI runs once on the train, and the train goes to main. A pull request that breaks the train leaves it and does not stop the others.
3. **Registries do not collide.** `organisms.yaml`, `molecules.yaml`, `numbers.yaml` and `concepts/` are sorted and are split by shelf when they pass 2,000 lines, so that two writers do not change the same lines.
4. **CI checks what changed.** A change in one volume runs the checks and the figures of that volume. The full run is on the train and each night.
5. **Releases are not blocked by one book.** The release builds each book by itself and ships the books that pass.
