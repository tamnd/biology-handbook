# 50. Risks

This file lists the risks to Biology 3.0, how likely and how bad each one is, the sign that shows it is happening, and the response. The list is read at the end of each phase.

| # | Risk | Likely | Harm | The sign | The response |
| --- | --- | --- | --- | --- | --- |
| R1 | The size: 260 volumes and about 97,800 pages | High | High | The pilot takes more than twice its planned time | The most used volumes come first, so that the handbook is useful long before it is complete. Volumes are cut or merged, never the quality |
| R2 | The pictures do not keep up. A biology book without pictures fails its reader | High | High | Chapters in review with fewer than two thirds of their pictures | The parts library is built before the pilot (v0.3.0). Each chapter plan lists its pictures. A picture team works one chapter ahead of the text |
| R3 | Wrong pictures that look right | Medium | High | A reader who knows anatomy or structure finds faults | No image generators (K12). Molecules from coordinates, sizes from numbers. A person checks each anatomy picture |
| R4 | Too many names | High | High | The name count is at its limit in most sections; readers stop | The name budget (K5) is checked by the build. The second reader may strike terms |
| R5 | An image or a data set is used against its licence | Medium | High | A complaint; an unclear licence in review | Sidecar with licence and source for each image. "Free to read" is not "free to use". When in doubt, the handbook draws its own |
| R6 | A home lab grows something dangerous, or poisons someone | Low | Very high | A lab asks for unknown microbes, foraged food or strong chemicals | The list of 41-experiments.md and its check. In doubt, the lab becomes a data lab |
| R7 | A text helps someone to do harm with a pathogen or a toxin | Low | Very high | A review marks a detail that is a step and not an idea | The policy of 41-experiments.md, a second reading for each marked chapter, the label `biosecurity`, and a private channel to report a problem |
| R8 | A reader uses the book in place of a doctor | Medium | High | Questions in the issues about their own illness | K17, the note in each health chapter, "when to see a doctor", and a fixed kind answer in the issue templates |
| R9 | Research parts out of date | High | Medium | A claim fails within a year | `state` month on each volume; the yearly review; claims with date, source and strength of evidence |
| R10 | Results that do not replicate | High | Medium | A famous study in a chapter turns out to be weak | The text names the size and the replications of a study. One small study never carries a main claim |
| R11 | Lean cannot state most of biology | High | Low | Most boxes have a reason in place of a proof | Lean is for the models only (K11). The targets are set by level |
| R12 | The toolchains drift apart | Medium | Medium | A fix in `phb` or `mhb` that `bhb` needs is not ported for a month | Each release of `bhb` lists the releases of the siblings since the last port |
| R13 | Data sources change or close | Medium | Medium | A fetch script fails; a public database loses its funding | Checksums and extracts in the repository; a second source for each main data set |
| R14 | Data about people | Low | High | A data set could name a person | Published totals and open-consent data only (K15); a review of each human data set |
| R15 | Topics that divide readers: evolution, sex, race, abortion, vaccines, animal use | High | Medium | Heated issues in the repository | The text gives the evidence, separates facts from values, and uses the words of 48-quality.md. Issues about values are answered once and closed |
| R16 | Vietnamese falls behind, or uses mixed terms | High | Medium | Releases in English only; two words for one term | Both languages in one pull request; the glossary first; a check for terms |
| R17 | Server capacity and disk | Medium | Medium | Builds wait; a disk is full | Build one volume at a time; clean the project's own folders after each release; Lean on server3 |
| R18 | Too many writers at one time | Medium | Medium | Pull requests that conflict; a long queue of CI runs | Merge trains, registries by shelf, checks in a fresh clone (45-architecture.md) |
| R19 | A branch of life or a field is left out | Low | Medium | The coverage check fails, or a reader asks for a missing group | The two coverage lists of roadmap/coverage.md |
| R20 | Overlap with Math 3.0 and Physics 3.0 | Medium | Low | The same topic taught twice with two notations | The borders of roadmap/README.md; the fields `math3` and `physics3` |

## Risks that the project accepts

1. The research volumes will be partly out of date on the day they are released. The `state` month tells the reader how much.
2. Some of the best pictures in biology are not free. The handbook will not have them, and links to them.
3. The handbook is written mostly by one author with agents. People read where it matters most: the first year, the health volumes, the anatomy pictures, the safety of the labs.
