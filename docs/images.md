# Images

This file gives the rules for real pictures in Biology 3.0: photographs, micrographs, scans and historic plates. A drawing of our own is the first choice ([figures.md](figures.md)). A real image is used where only a real picture will do. No picture comes from an image generator, because such pictures show cells and bones that look right and are wrong (K12). The reasons are in [plan/42-figures-and-code.md](plan/42-figures-and-code.md) and [plan/44-numbers-and-data.md](plan/44-numbers-and-data.md).

The checks and the list of credits come with `bhb images`, **from bhb 0.3.0**. Until then a figure block cannot name an image, and `bhb` 0.1.0 does not read the folder `images/`. You can collect images with their records now.

## 1. Which licence

A person opens the page of the image and reads its licence before the image enters the repository. The licence of a website is not always the licence of each file on it.

| Licence of the image | Shown whole, with its notice | Cut, labelled or put into a figure of ours |
| --- | --- | --- |
| Public domain, CC0 | Yes | Yes |
| CC BY | Yes | Yes |
| CC BY-NC, CC BY-NC-SA | Yes | Yes |
| CC BY-SA | Yes, as a separate work beside the text | No |
| CC BY-ND, CC BY-NC-ND | Yes | No |
| "Free for education", all rights reserved, or no licence page | No | No |

The text of the handbook is under CC BY-NC-SA 4.0. For this reason a picture for non-commercial use can go into it. A CC BY-SA picture keeps its own licence and its own credit, and it is never merged into a figure under another licence. If you need labels on such a picture, draw a figure of your own beside it.

## 2. Where to look

Look in this order:

1. **Our own figures.** Can a program draw it?
2. **Collections with one set of terms:** Health Icons, the paintings of David Goodsell at PDB-101, Servier Medical Art, NIH BioArt, BodyParts3D (the archive copy) and NASA.
3. **Collections with a licence like ours:** the NIGMS gallery and newer works of the Biodiversity Heritage Library. A person can take a figure of OpenStax by hand, with its credit. No agent and no tool reads the text of OpenStax, because its owner does not allow that without permission.
4. **Collections where each file has its own licence:** old plates of the Biodiversity Heritage Library, CDC PHIL, PhyloPic, Bioicons, SciDraw, iNaturalist, Smithsonian Open Access, EMPIAR, the BioImage Archive and Wikimedia Commons. Read the licence of each file.

Never use BioRender, KEGG maps, the Allen atlases, scans of textbooks, or a picture from a search engine that has no licence page.

## 3. The file and its record

An image is in `images/<code>/`, with a record of the same name beside it: `images/C1/c1-01-onion-skin.jpg` and `images/C1/c1-01-onion-skin.yaml`. The name has the form of a figure name.

```yaml
# An example of the form, not a real image.
file: c1-01-onion-skin.jpg
title: Cells of the skin of an onion
author: the name that the source gives
source: https://example.org/the-page-of-the-image     # the page, not the address of the file
licence: CC BY 4.0
licence_checked_on: 2026-12-22
organism: allium-cepa          # an id of organisms.yaml
method: light microscopy, stained with iodine
magnification: 100
scale_bar: 100 µm
changed: true
changes: cut at the left side; a scale bar added from the magnification in the source
original: https://example.org/the-file.tif             # where a script can fetch it again
sha256: the checksum of the original
```

| Field | Needed |
| --- | --- |
| `file`, `title`, `author`, `source`, `licence`, `licence_checked_on`, `changed` | Always |
| `organism` | When the image shows a living thing or a part of one |
| `method`, `magnification`, `scale_bar` | For a micrograph; the magnification when the source gives it |
| `changes` | When `changed` is true |
| `original`, `sha256` | When the file in the repository is smaller than the original |

- **The size.** At most 400 KB for each photograph, at 300 dots per inch at print size. The original is not in the repository. A script fetches it with its checksum when it is needed again.
- **The credits.** `bhb` writes the list of picture credits at the end of each book from these records.
- **The build fails** on a missing field, on a changed image whose licence does not allow a change, and on a micrograph with no scale bar.

## 4. What you may change

- You can cut an image, and you can make it brighter or darker **as a whole**. Write it in `changes`.
- Never paint something in or take something out. Never join two images as if they were one. Two gels or two fields of view have a clear gap between them.
- A scale bar comes from the source or from a known magnification. Never guess it.
- Put labels in a figure program that reads the image, not into the image file. Then the Vietnamese picture comes from the same file.

## 5. The caption

The caption says what to see, and then what the image is: the organism, the part, the method, and the scale. Say which colours are real, which are stains, and which a computer added. The colours of an electron micrograph are always added. The alt text says what the picture teaches.

## 6. Pictures of people

- **Consent.** Use a picture of a person who can be recognised only when the source says that the person agreed to its publication. An open licence covers the rights of the photographer and says nothing about this consent. For a child, a parent must have agreed. When in doubt, draw a figure.
- **No private facts.** No name, no date of birth, no hospital number in the image, in the file or in its hidden data.
- **All kinds of people.** Across a chapter, show different ages, sexes and skin colours.
- **Old pictures.** Many pictures of patients, prisoners and colonised peoples were taken with no consent. Use one only when the history itself is the subject. The caption says what was done to the person.

## 7. Pictures of disease, wounds and dissection

- A person looks at each image of disease or anatomy before it enters a school volume.
- Choose the mildest picture that teaches the point. Never use a picture to shock.
- A sign on the skin is shown on dark and on light skin.
- A picture that may upset some readers, such as a wound, a dissection or a large spider, has a note before it. On the site it can stay closed.
- A picture of disease is not a tool to find one. The health note of the chapter says so (K17).
- A picture of a pathogen or a toxin follows [content-policy.md](content-policy.md).

## 8. Pictures of living things and places

- Give the scientific name, and check it. A photograph on the web often has the wrong name.
- Take out the place of a rare species, also from the hidden data of the file.
- Do not use a picture that shows someone who handles or feeds a wild animal, or a nest that was disturbed.
- For your own photographs, follow the rules for fieldwork in [writing.md](writing.md), section 6. Give them CC BY 4.0 or CC0, and write yourself as the author.

## 9. Before you open the pull request

1. The licence page is read, and its date is in the record.
2. The record has all its fields.
3. The scale bar and the method are there for a micrograph.
4. The species and the parts agree with a reference.
5. The image is at most 400 KB, and its hidden data have no place and no name of a private person.
6. The caption and the alt text exist in English and in Vietnamese.

The licences are read again once a year. When a source changes its licence or takes an image back, open an issue with the label `kind/image`.
