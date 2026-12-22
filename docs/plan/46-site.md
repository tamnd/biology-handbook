# 46. The website

This file gives the web edition of Biology 3.0. The site is built by `bhb site build` from the same source as the PDF and the EPUB, so that the three editions never disagree. It reuses the site of Physics 3.0: the bookshelf, the reader, the search, the packs of the deploy, the light and dark themes. This file gives only what is new for biology.

## Approval

The author approved the domain and the hosting on 22 December 2026: biology.tamnd.com on a Cloudflare Worker `biology` with static assets, as for the two siblings. Each build is tested on a server and in a browser before it is deployed. The credentials stay in the env file on the Mac and are never printed, copied or committed.

## The pages

| Page | What it shows |
| --- | --- |
| Landing | The 15 shelves as a bookshelf, by level from school to research, with the volumes that are released, in progress and planned; "Where to start" with the placement questions |
| Shelf | The volumes of a shelf in reading order, with level, prerequisites and status |
| Volume | The contents, the prerequisites with links, the pictures of the chapters, the lab kit, the data sets, the downloads |
| Chapter | The text, the pictures, the strips that move, the simulations, the labs, the problems with hidden hints and solutions, the evidence blocks, the Lean boxes |
| Tree of life | One zoomable tree with the organisms of `organisms.yaml`; each leaf opens its profile card and the chapters that use it |
| Scale of life | One ladder from the atom to the biosphere, with the pictures of the handbook at their place |
| Paths | The reading paths of roadmap/paths.md, each with the status of its volumes |
| Labs | All home labs and field activities, sortable by level, season, kit and time; all data labs by source |
| Numbers | The table of `numbers.yaml`: each number with its organism, condition, range and source |
| Glossary | The terms in English and Vietnamese, with word roots and pictures |
| Credits | Each photograph with its author, licence and source |
| Status | The build log: what is released, what failed, the open doubts |

## What is new for biology

**Strips that move.** A mechanism strip plays as a slow animation, one step at a time, with "back", "stop" and "next". It never starts by itself. Without JavaScript, or in print, it is the strip of numbered panels.

**Molecules that turn.** A molecule can be turned and zoomed when the reader asks for it. The page first shows the drawn figure. The viewer loads only then, from the site itself and not from another server.

**Terms on touch.** A tap on a term shows its short meaning, its root and its small picture, and a link to its home. The reader never leaves the page to understand a word.

**Recall that comes back.** The recall questions of the chapters that a reader finished come back after days and weeks. The list of finished chapters stays in the browser. The site has no accounts and stores nothing about the reader.

**Local living things.** The field activities ask for the region of the reader and show common species of that region from a small table that ships with the page. The page does not ask for the exact place and sends nothing.

**Dated research.** The research parts show the `state` month of the volume.

## Size and speed

Photographs make biology pages heavier than physics pages. The rules: images in a modern format with three sizes, loaded when the reader comes near; the text readable within 2 seconds on a 4G link on a mid-range phone; no layout shift when an image arrives; page weight under 1.5 MB before simulations start.

## Accessibility

The rules of the siblings hold: MathML with a text form, alt text for every picture, enough contrast in both themes, all controls usable by keyboard. Biology adds three. A picture never carries a meaning by red against green alone, although many papers in biology do. A picture that may upset a reader (a dissection, a wound, a large spider) has a note before it and can stay closed. A long description, with the numbers of the panels, stands behind each mechanism strip.
