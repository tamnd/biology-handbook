# Changelog

All notable changes to the handbook are recorded in this file. The versions follow the releases of the handbook: a patch release `v0.x.y` after some pull requests, a minor release `v0.x.0` at the end of a milestone. A change to a released label, a concept home, a quantity symbol or a volume code is listed here with the old and the new name.

## Unreleased

### Added

- The volume C1, Cell Biology, with the English text of its second chapter, "Why cells are small": six sections, a lab with two parts and a data lab, 18 problems with answers. The figures are not drawn yet (#6).
- The data set `C1/cell-sizes`: 16 cells from the papers, with the organism, the condition and the source.
- Concepts with a home in this chapter: mean square displacement, diffusion coefficient, cytoplasmic streaming and microvillus.

### Changed

- The homes of cell size, surface-to-volume ratio, random walk and diffusion time are now sections of C1, Chapter 2. A random walk now comes before the diffusion time, as in the text.

## v0.1.0 (2026-12-22)

The first release of the handbook: the plan, the registries and the checks. No volume has text yet.

### Added

- The plan of Biology 3.0 in `docs/plan`, with the 15 shelves, the reading paths and the tools that check them (#21).
- `roadmap.yaml` with 260 volumes and 97,800 pages, and `content/series.yaml`. `tools/roadmap_export.py` writes both files from the plan (#21).
- `EDITION`, which pins the releases of biology-agent and biology-lean and the commits of math3-handbook and physics3-handbook (#24).
- `SECURITY.md`, with the private channel for a passage that could help someone to harm many people (#24).
- The templates for issues and pull requests, with a template for an unsafe lab, and Dependabot for the actions (#24).
- `scripts/ci.sh` and the CI workflow. They check the roadmap, the dashes, the Go modules and the text with `bhb check`, in English and in Vietnamese (#24).
- The registries: 928 concepts with their home volumes, the first organisms, molecules, numbers, quantities and constants, 76 references, and the rules for names (#23).
- A Vietnamese glossary of 620 terms, the list of banned words, and the Go modules `sims/` and `examples/` (#23).
- The guides for writers in `docs/`: the format of the content, the style, the figures, the Lean links, the languages and the content policy (#22).
- `lean/book.json` from the release v0.1.0 of biology-lean (#24).
