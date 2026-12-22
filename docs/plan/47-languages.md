# 47. Languages

This file gives the languages of Biology 3.0, the glossary, and the rules for the names of living things. Decision K24 holds: English is the source text, and each chapter is written in English and in Vietnamese in the same pull request.

## The order of work

1. A chapter is written in English in `content/<volume>/<chapter>/`.
2. In the same pull request the Vietnamese text is written in `i18n/vi/<volume>/<chapter>/`, with the same file names. Each Vietnamese file names its English file in `source` and the hash of that file in `source_hash`.
3. `bhb check --lang vi` fails if the two texts do not have the same blocks, labels, figures and problems in the same order.
4. Figures with words get their Vietnamese labels from the glossary or from the sidecar of the figure.
5. A release has both languages. A volume whose Vietnamese text is behind is left out of the Vietnamese edition of that release, and the notes say so.

A person who teaches biology in Vietnamese reads each volume before its first minor release. Until such a reader is found, the release notes say that the Vietnamese text has had no such reading.

## The glossary

`i18n/vi/glossary.yaml` fixes one Vietnamese word for each term. The sources, in order: the textbooks of the general education programme of 2018 for school terms, the standard Vietnamese university textbooks, the Vietnamese Pharmacopoeia and the Ministry of Health for medicines and diseases, the Vietnamese standards (TCVN). Where a research term has no Vietnamese word in use, the English word stays in italics with a short explanation at first use, and the glossary marks it `kept`.

One decision is needed at the start, because Vietnamese biology uses two systems at the same time.

| Item | The two forms in use | The rule |
| --- | --- | --- |
| Names of chemicals | The English forms of the 2018 programme (*glucose*, *oxygen*, *amino acid*) and the older forms (*glucôzơ*, *ôxi*, *axit amin*) | The forms of the 2018 programme, with the older form in the glossary, because the current school books use them |
| Cell parts and processes | Vietnamese words (*ti thể*, *lục lạp*, *nguyên phân*, *giảm phân*, *phiên mã*, *dịch mã*) and English words | The Vietnamese words of the current school books |
| Protein and gene symbols | International symbols | International symbols, never translated |

## Names of living things

1. **The scientific name is the same in both languages**: *Oryza sativa*, in italics, in full at first use in a chapter and short after that (*O. sativa*).
2. **Each species has one common name in each language** in `organisms.yaml`. A common name that means two species is given with its scientific name.
3. **Common names follow the reader.** The school volumes use species that a child can find: the English text gives examples from several parts of the world, and the Vietnamese text may use a local species in place of a foreign one when the lesson stays the same. Such a change is marked in the source, and it is the one place where the two texts may differ in content.
4. **Groups have fixed names.** The glossary fixes the Vietnamese name of each phylum, class and order that the handbook uses.
5. **Names of diseases follow the World Health Organization.** A disease is not named after a place or a people when it has a neutral name.
6. **Old names are explained.** When a name has changed (*Lactobacillus plantarum* is now *Lactiplantibacillus plantarum*), the text uses the current name of the pinned taxonomy and gives the old one once.

## Rules for both languages

1. Symbols and equations are the same in both languages.
2. The decimal mark follows the language: a point in English, a comma in Vietnamese. `bhb` sets it from the number in the source.
3. Names of people keep their own spelling, with Vietnamese names in full with their marks.
4. Data files, code and the comments in code are in English only.
5. The safety boxes and the health chapters are translated first and checked twice, because a mistake there can hurt someone.

## Later languages

The structure allows more languages. A new language needs a glossary, a reader who knows biology in that language, and the author's decision. None is planned before v2.0.0.
