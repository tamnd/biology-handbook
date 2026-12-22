# Languages

This file gives how Biology 3.0 is written in English and Vietnamese. English is the source text. Each chapter is written in both languages in the same pull request, so that every release has both (K24). The system is that of Math 3.0 and Physics 3.0, with rules for the names of living things. The reasons are in [plan/47-languages.md](plan/47-languages.md).

## 1. Principles

- **English is the source of truth.** Each change starts in English. A translation never adds, removes or reorders content. The one exception is a local species (section 5). An error found by a translator becomes a fix of the English text.
- **Structure is shared, prose is translated.** Labels, numbers, math, units, figures, citations, problem levels, the concept graph and the Lean ties are the same in both languages.
- **A translation is never silently out of date.** Each translated file records the English file and its hash. The toolchain knows which files are current, stale or missing.
- **One term for each concept.** The glossary fixes one Vietnamese term for each biology term (section 4).
- **Each language has its own style** in the spirit of [writing.md](writing.md): short sentences, one term for each concept, no filler.

## 2. Languages and their tags

| Tag | Folder and URL | Name shown | State | Terms follow |
| --- | --- | --- | --- | --- |
| `en` | `content/`, `/` | English | source | the English literature, the codes of nomenclature and ISO 80000 |
| `vi` | `i18n/vi/`, `/vi/` | Tiếng Việt | active | the sources of section 4 |

`i18n/languages.yaml` holds the tags, the folders, the fonts and the reviewer of each language. Tags follow BCP 47. A new language needs a glossary, a reader who knows biology in that language, and the decision of the author. None is planned before v2.0.0.

## 3. The order of work

1. **Write the chapter in English** in `content/<volume>/<chapter>/`.
2. **In the same pull request, write the Vietnamese text** in `i18n/vi/<volume>/<chapter>/`, with the same file names. Start with the safety boxes and the health notes.
3. **Name the English file** in the front matter field `source` and its hash in `source_hash`. Fill `translator`, and leave `reviewed_by` empty until a review.
4. **Run `bhb check --lang vi`.** It fails when the two texts differ in blocks, labels, equations, figures or problems, or in their order.
5. **A fix of the meaning changes both texts** in the same pull request. A fix of style only may leave the Vietnamese text one release behind, with a warning.
6. **A release has both languages.** A volume whose Vietnamese text is behind is left out of the Vietnamese edition, and the release notes say so.

A person who teaches biology in Vietnamese reads each volume before its first minor release. Until such a reader is found, the release notes say that the Vietnamese text has had no such reading.

### Front matter of a translated file

```markdown
---
title: Vì sao tế bào nhỏ
source: content/C1-cell-biology/02-why-cells-are-small/index.md
source_hash: 9c1f4e2a
translator: agent:vi-2027-01
reviewed_by: ""
---
```

## 4. The glossary

`i18n/vi/glossary.yaml` fixes one Vietnamese term for each biology term, so that a term has the same name in every volume. Each entry has:

| Field | Example |
| --- | --- |
| `en` | mitochondrion |
| `vi` | ti thể |
| `home` | C1, the volume that defines it |
| `source` | the textbook or standard that the Vietnamese term follows |
| `note` | other terms in use, and why this one was chosen (optional) |
| `kept` | true when the English word is kept (optional) |

The sources, in this order:

1. the textbooks of the general education programme of 2018 (GDPT 2018), for school terms;
2. the standard Vietnamese university textbooks;
3. the Vietnamese Pharmacopoeia and the Ministry of Health, for medicines and diseases;
4. the Vietnamese standards (TCVN), for quantities and units.

Vietnamese biology uses two systems of words at the same time. The rule is:

| Item | The form in the text | Example |
| --- | --- | --- |
| Names of chemicals | The forms of the 2018 programme; the glossary keeps the older form in `note` | *glucose*, *oxygen*, *amino acid*; older: *glucôzơ*, *ôxi*, *axit amin* |
| Parts and processes of the cell | The Vietnamese words of the school books | *ti thể*, *lục lạp*, *nguyên phân*, *giảm phân*, *phiên mã*, *dịch mã* |
| Symbols of genes and proteins | The international symbols, never translated | *TP53*, p53 |

- **The concept registry uses the glossary.** The `term.vi` of a concept in `concepts/<shelf>.yaml` is its glossary term.
- **A term that is not sure stays out** of the glossary until a source fixes it.
- **A research term with no Vietnamese word in use** keeps the English word in italics, with a short explanation at first use. The glossary marks it `kept: true`.
- **A term of mathematics or physics** has its entry in Math 3.0 or Physics 3.0. Use that term.
- **Fix the terms of a volume before its Vietnamese text starts,** in one pull request that the reviewer of the language approves. Translators do not choose their own terms.
- **The names of the quantities** in the table `::: quantities` come from `i18n/vi/quantities.yaml`, else from the glossary ([content-format.md](content-format.md), section 6).

## 5. Names of living things

1. **The scientific name is the same in both languages:** *Oryza sativa*, in italics, in full at first use in a chapter and *O. sativa* after that.
2. **Each species has one common name in each language** in `organisms.yaml` (from bhb 0.2.0). A common name that means two species stands beside its scientific name.
3. **A local species can replace a foreign one** in the Vietnamese text of a school volume, when the lesson stays the same. The source marks the change. This is the only place where the two texts may differ in content.
4. **Groups have fixed names.** The glossary fixes the Vietnamese name of each phylum, class and order in use.
5. **Diseases follow the World Health Organization.** Do not name a disease after a place or a people when it has a neutral name.
6. **An old name is given once:** *Lactiplantibacillus plantarum*, before called *Lactobacillus plantarum*.

## 6. What is shared and what is translated

| Part | Shared | Translated |
| --- | --- | --- |
| Labels, numbers, cross references | yes | |
| Math, symbols and units | yes | words inside `\text{}` go through the strings |
| Block structure (kinds, labels, attributes, order) | yes, checked | |
| Prose, titles, captions, alt text, goals, summaries | | yes |
| Problems and solutions | levels, kinds and labels | text |
| Labs | the kit, the method and the numbers | the text, with the safety box first |
| Figures | the program and the data | the labels, in the sidecar |
| Images | the file and its record | the caption and the alt text |
| Citations | keys and records | the print style follows the language |
| Lean boxes | the Lean statement | the words around it |
| Data files, code, comments in code | in English only | |
| Fixed words of the toolchain | | the strings of the language |

## 7. Rules for both languages

1. **Symbols and equations are the same** in both languages.
2. **Units use the same symbols** in both languages. The Vietnamese text explains M and mol/L together, because school books use mol/L.
3. **The decimal mark follows the language:** a point in English, a comma in Vietnamese (0,25 mm). `bhb` sets it from `\qty{}`, `\const{}` and `\num{}`. Never type it.
4. **Names of people keep their own spelling.** Vietnamese names are in full, with their marks.
5. **Translate the safety boxes and the health chapters first, and check them twice.** A mistake there can hurt someone.
6. **No idioms and no word play in English,** so that the Vietnamese text can say the same thing.
7. **All text is in Unicode NFC.** The check fails on text that is not NFC.

## 8. States and outputs

| State | Meaning |
| --- | --- |
| missing | no translated file |
| draft | a file exists, and `reviewed_by` is empty |
| current | reviewed, and `source_hash` is the hash of the English file now |
| stale | reviewed, but the English file has changed since |

- **`bhb i18n status --lang vi`** prints the states of each volume. Add `--files` to see each file.
- **`bhb build --volume C1 --lang vi`** writes the Vietnamese PDF and EPUB.
- **The website** will show English at the root of `biology.tamnd.com` and Vietnamese under `/vi/`, with the same paths and anchors.
