Part of #N.

## Changes

- ...

## Checks

- `scripts/ci.sh`: roadmap checks pass, no em dash and no en dash
- `bhb check`: 0 faults, 0 warnings
- `bhb build C1`: PDF 31 pages, EPUB ok
- Go: `go test ./C1/...` in `sims/` on server3, all pass
- Lean: `lake build` of biology-lean on server3, 0 sorry, axioms: propext, Classical.choice, Quot.sound
- Host: server3, commit abc1234

## Measures

| Measure | Value | Budget |
| --- | --- | --- |
| Pages of the chapter | 31 | 32 |
| New terms | 24 | 30 |
| Evidence blocks | 3 | 1 or more |
| Problems | 18 (7, 7, 4) | 15 |
| Pictures | 28, of which 6 photographs or micrographs | |
| Labs | 1 home lab, 1 data lab | 1 |
| Simulations | 1 | 1 |
| Formal statements tied | 2 of 2 | |
| Vietnamese text | all files, same structure | all files |

## Evidence and names

- Each number has its organism, condition and source.
- Each organism is in `organisms.yaml` and each molecule is in `molecules.yaml`.
- Each photograph has its sidecar with the source, the author and the licence.

## Safety

The labs of this pull request with their hazard classes and safety boxes, or "No labs". For a chapter of shelves B, H, T or X, and for a page that names a pathogen or a toxin: the answers to the five questions of `docs/content-policy.md`.

## Doubts

None. (Or links to the doubt issues.)
