# References

This folder holds one YAML file for each work that the handbook cites, as `refs/alberts2023.yaml`. The first records are the main sources of C1 Cell Biology and F4 Experiments and Statistics, from their blocks in [docs/plan/roadmap/](../docs/plan/roadmap/), the first papers of G1 Genetics, and the papers behind [numbers.yaml](../numbers.yaml).

The key of a work is the family name of the first author in lower case ASCII and the year, as `alberts2023`. Add a letter after the year when one author has two works in one year (`crick1961a`). A paper of a group has a short name of the group, as `arabidopsis2000`. The text cites a work with its key: `[@alberts2023]`, or `[@alberts2023, Chapter 10]` with a place ([docs/content-format.md](../docs/content-format.md)).

## Rules for sources

- **Write from understanding, not from one source.** A chapter uses at least three sources for its main content. One is a classic text and one is a recent text (2015 or later). One is of a different kind: a paper, a data set, lecture notes or a file of biology-lean.
- **No copied text.** No sentence, figure or problem is copied from a source. An exercise taken from a source names it in its `source` attribute.
- **Primary sources for history and data.** A claim about who measured or found what, and when, cites the original paper or a reliable history. A data set cites its publisher and its version.
- **A number has the paper behind it.** A measured number cites the paper that measured it, with the organism and the condition. BioNumbers and a review point to the paper and do not replace it.
- **Recent results with care.** A result from 2020 or later is cited from its paper (journal, or bioRxiv with its DOI). If a result is not yet refereed, the notes say so.
- **Look for a retraction.** Before a paper enters this folder, look at its page for a correction or a retraction. A retracted paper is cited only as a part of the history, and the text says that it is retracted.
- **Open sources first.** Where two sources are equal, the book cites the one that the reader can get for free. No tool reads the text of OpenStax, because its publisher does not allow this; a person may read it and cite it.

## The record of a work

```yaml
key: ruxton2016
type: book                      # book, article, chapter, inproceedings, thesis, report, standard, software, web
authors: [Graeme D. Ruxton, Nick Colegrave]
title: Experimental Design for the Life Sciences
edition: 4
publisher: Oxford University Press
year: 2016
isbn: 978-0-19-871735-5
doi: 10.1093/hesc/9780198717355.001.0001
open: false                     # true when the reader can get it for free
note: One line on what the reader gets from the work.
```

| Type | Required fields |
| --- | --- |
| book | authors, title, publisher, year, and isbn or doi or url |
| article | authors, title, journal, volume, year, pages, and doi or url; a preprint gives its DOI |
| chapter, inproceedings | authors, title, booktitle, publisher, year, pages |
| thesis | authors, title, school, year |
| report, standard | title, publisher, year, and number or url |
| software | title, version, url; biology-lean and Mathlib also give the commit |
| web | title, url, accessed |

When a paper has more than ten authors, the record names the first seven and then `others`. A scientific name in a title is in italics, as `*Escherichia coli*`. A data set is a `web` or `software` record with its version. Its licence goes in `note`, and its fetch script and checksums go in `data/<code>/`. The other allowed fields are `last_names`, `number`, `series`, `address`, `commit` and `open`; a field outside the list is a warning.

## Checks

`bhb check` fails when a key in the text has no file here, and warns when a file here is not cited. `bhb refs check` runs with network access on a server. A DOI must resolve and agree with the title and year in Crossref. An ISBN must have a valid check digit, and a URL must answer. The same work under two keys is a fault.

## Printing

A citation prints as "[Milo and Phillips 2015]" or "[Alberts et al. 2023, Chapter 7]"; three or more authors print as "[Alberts et al. 2023]". Each chapter ends with the works it cites, and each volume has a bibliography in the order of the keys.
