# 41. Experiments

Biology is learned by looking, counting and testing. A reader of Biology 3.0 watches living things from the first volume, measures them from middle school, designs a fair test from high school, and analyses the data of real studies at every level. This file sets the kinds of labs, the kits, the list of home labs, the rules for fieldwork, the safety rules, the rules for animals and people, and the content policy: what the handbook does not teach, and why. The facts and their sources are in [part 6 of the research](research/6-tools-labs-safety.md).

Two things make a biology lab different from a physics lab. Living things vary, so every lab has replicates and a control. Living things can infect, sting, spread or suffer, so every lab has a hazard class.

## 41.1 Six kinds of lab

| Kind | What it is | Where |
| --- | --- | --- |
| Activity | A short thing to see, sort, draw or count | Elementary volumes, on most page spreads |
| Field activity | Watching and counting outside, with rules for the place | All school volumes, F4, E1, shelves P, A and L |
| Home lab | A measurement at home with the kit of the volume, with a control, replicates and an analysis | Middle school to undergraduate |
| Data lab | An analysis of open data from a real study | High school to research |
| Club lab | Work that needs a school laboratory or a community laboratory. The page explains the idea and the reading of the result, and gives data. It does not give a protocol | High school to graduate |
| Reproduction | The reproduction of a published figure from open data and open code | Graduate and research |

Each volume has at least one data lab. Each school and undergraduate volume has at least one lab that the reader can do at home or outside. A reader who cannot do a lab always finds an example data set, so that the analysis is open to everybody.

## 41.2 The kits

A kit grows with the reader. The introduction of a volume lists its kit. A lab never needs a part that is not in the kit of its volume or of a lower one.

| Kit | Level | Contents |
| --- | --- | --- |
| Kit 0, kitchen and phone | elementary and up | Things from home: clear cups, paper towels, a ruler, a notebook, coffee filters, a balloon, dried beans, bread yeast, fruit; a phone camera, with phyphox (free) from middle school |
| Kit 1, phone microscope | middle and up | A clip lens or an unassembled Foldscope, slides, clear tape, a printed scale, a dropper |
| Kit 2, growing | middle and up | Untreated seeds, pots, a lamp, a thermometer |
| Kit 3, measuring | middle and up | A kitchen scale to 0.1 g, pH strips, syringes without needles, iodine solution from a pharmacy, 3 percent hydrogen peroxide from a pharmacy, food dyes, goggles, gloves |
| Kit 4, dye gel | high and up | A plastic box, graphite electrodes, at most three 9 V batteries, agar powder, baking soda |

The target is about 60 US dollars for Kits 1 to 3 together. This is a plan and not a checked price. Phase 0 prices each kit in Vietnam and in one other country, and the site shows the date of the prices. For comparison, a home bench for PCR and gels costs more than 1,000 US dollars before the reagents, and a nanopore sequencer costs several thousand. The handbook has no home lab with either: PCR is a club lab, and sequencing is a data lab on public reads.

## 41.3 The lab block

Each lab is a block of kind `lab` or `field` with this header. `bhb check` reads it.

```yaml
id: C1-lab-yeast-growth
number: 40                  # the number in 41.4, if the lab is in the list
kind: home                  # activity, field, home, data, club, reproduction
hazard: 1                   # 0, 1, 2 or 3 (41.6)
adult: false                # true for hazard 2 at school level
kit: [1, 3]
minutes: 60
days: 2                     # from start to the last reading
season: any
organisms: [saccharomyces-cerevisiae]
people: none                # none, self, others (others needs the consent page)
replicates: 5
control: "the same flask without sugar"
data: data/C1/yeast-growth/example.csv
tried: ""                   # who did it with the kit, and the month
```

The text of a lab has these parts, always in this order: the question; what the reader predicts, in writing, before the work; the safety box; what to take; the steps; the table to fill; the analysis; what could be wrong; the cleaning; what to do next. A lab that gives an unexpected result has not failed. The part "what could be wrong" helps the reader to find the cause.

The analysis fits the level. Middle school: a table, a bar or line graph, and a sentence on how sure we are. High school: the mean, the spread, a graph with error bars that say what they are, and a chi-square test or a comparison of two groups. Undergraduate and up: a model, a fit with intervals, a check of its assumptions, and the size of the effect before any p-value. The tools come from S25, F4 and F14.

## 41.4 The home labs

The numbers are fixed, so that a volume can name a lab by its number. A star marks a lab that needs only Kit 0. The hazard classes are in 41.6. Every line is a design until someone has done the lab with the kit (41.10).

| No. | Level | Lab | Kit | What is measured | Hazard and control |
| --- | --- | --- | --- | --- | --- |
| 1 | Elementary | Living or not: a week of watching * | 0 | Yes or no signs in a table | 0 |
| 2 | Elementary | Beans in a clear cup * | 0 | Root and shoot length each day | 1. Wash hands, never eat the seeds |
| 3 | Elementary | Which way is up? Turned seedlings * | 0 | Angle of the root from photos | 1. As lab 2 |
| 4 | Elementary | Five-minute insect visit count * | 0 | Visits for each flower | 1. Stings: look and do not touch |
| 5 | Elementary | Bird count at one window * | 0 | Number and kind each week | 0. No feeding by hand, no dead birds |
| 6 | Elementary | Leaf shapes of one street * | 0 | Length, width, edge type | 1. Learn the irritant plants of the place, wash hands |
| 7 | Elementary | Pulse before and after a dance * | 0 | Beats in 30 seconds | 1. Normal play only, stop when unwell |
| 8 | Elementary | Taste with a closed nose * | 0 | Right answers out of ten | 2. Ask about allergies, small soft pieces, kitchen only, own spoon |
| 9 | Elementary | Colour that climbs a celery stem * | 0 | Height of the dye against time | 1. An adult cuts |
| 10 | Elementary | Tree girth and a guess at age * | 0 | Girth, and height by its shadow | 1. Traffic, wasps, stay on the ground |
| 11 | Middle | Onion skin and leaf cells | 1 | Cell length with a scale | 1. Knife, iodine stains |
| 12 | Middle | Life in a drop of pond water | 1 | Kinds and numbers in a drop | 2. An adult at the bank, gloves, no water with a bloom, pour back at the same pond |
| 13 | Middle | Strawberry DNA * | 0 | Wet mass for each gram of fruit | 2. Alcohol burns: no flame. No tasting |
| 14 | Middle | Yeast and sugar * | 0 | Gas volume against time and temperature | 1. A balloon, never a closed bottle |
| 15 | Middle | Potato and salt water | 3 | Percent change of mass, the point of no change | 1. Knife, no tasting |
| 16 | Middle | Potato catalase | 3 | Time for a disc to rise | 2. Peroxide of 3 percent only, goggles, no closed container |
| 17 | Middle | Woodlice: damp or dry? * | 0 | Share in each half of a box | 1. Ten animals, ten minutes, back to the same place |
| 18 | Middle | Quadrats on two lawns * | 0 | Species count, percent cover | 1. Ticks, dog waste, long trousers |
| 19 | Middle | Ruler drop reaction time * | 0 | Time from the distance of the fall | 0. Consent |
| 20 | Middle | First day of mould on bread * | 0 | Days to the first mould in sealed bags | 2. Not with asthma or mould allergy; stop at the first mould; the bag stays closed and goes in the bin |
| 21 | Middle | Seeds in light, dark and salt | 2 | Percent germinated, with a count error | 1. Untreated seed |
| 22 | Middle | Breath volume with a water bottle * | 0 | Litres in one breath | 2. Own tube, rest between tries, not with asthma or heart disease |
| 23 | Middle | Decay in buried tea bags | 3 | Loss of dry mass after weeks | 1. Garden gloves, cover cuts |
| 24 | High school | Stomata with clear nail varnish | 1 | Number for each square millimetre, both sides | 2. Fumes and flammable: open window, no flame |
| 25 | High school | Floating leaf discs | 3 | Time for half of the discs to rise, against light | 1. Syringe without a needle |
| 26 | High school | Leaf pigments on a coffee filter * | 0 | Distance ratio of each colour | 2. Alcohol: no flame, open window |
| 27 | High school | Amylase from malt flour | 3 | Time to the end of the starch colour, against temperature or pH | 2. Iodine stains, warm water, flour allergy |
| 28 | High school | Peroxide kinetics with yeast | 3 | First rate against dilution | 2. Peroxide of 3 percent only, goggles, open vessel |
| 29 | High school | A phone as a colorimeter | 3 | Calibration line of a food dye, with its error | 0 |
| 30 | High school | Heartbeat of a water flea | 1 | Beats each minute from slow video | 1. Cool to room temperature only, some minutes for each animal, back to its culture, never to a pond |
| 31 | High school | Heart rate after steps * | 0 | Fit of the fall of the rate | 2. A health question first, a stop rule, not a medical test |
| 32 | High school | The smallest weight difference you feel | 3 | The Weber fraction | 0. Consent |
| 33 | High school | How strong is the Muller-Lyer illusion? * | 0 | Mean error in millimetres | 0. Consent, no flashing pictures |
| 34 | High school | Mark and recapture with beans * | 0 | Population estimate and its interval | 0. Beans stand for the animals |
| 35 | High school | Duckweed growth | 2 | Fronds each day, fit of r and K | 1. A local species, dry it and bin it at the end, never release it |
| 36 | High school | Fast plants: one trait in two generations | 2 | Counts in the second generation, chi-square | 1. Soil hygiene; the seed must be legal to import |
| 37 | High school | Dye gel in agar | 4 | Distance against time and voltage | 2. Batteries only, at most 27 V; baking soda solution and never table salt, which gives chlorine; open window |
| 38 | High school | pH of sauerkraut or yoghurt | 3 | pH against time | 2. Clean kitchen, a tested recipe, throw away when in doubt; people with weak immunity do not eat it |
| 39 | High school | The first bird of the morning * | 0 | Time of the first song against sunrise | 1. Dark: go with someone; do not play bird calls |
| 40 | Undergraduate | Yeast growth curve | 1, 3 | Turbidity from photos, growth rate | 1. Baker's yeast only, a loose lid, boiling water before disposal |
| 41 | Undergraduate | Fit of an enzyme curve from lab 28 | 3 | Vmax and Km with intervals | 2. As lab 28 |
| 42 | Undergraduate | Fruit fly cross | club | Classes of offspring, linkage | 3. Club lab; at home a data lab with published counts |
| 43 | Undergraduate | Slime mould: choice and network | 2 | Share of choices, path length against the shortest path | 2. Only where it is legal, from a supplier; spores; dry it and bin it |
| 44 | Undergraduate | Water loss of a leaf in light and dark | 2, 3 | Loss of mass for each leaf area | 0 |
| 45 | Undergraduate | Species and area in a park * | 0 | The exponent of the power law | 1. As lab 18 |
| 46 | Undergraduate | A moth sheet and the phases of the Moon * | 0 | Counts and a diversity index | 1. White lamp, no ultraviolet; let the moths go at once |
| 47 | Undergraduate | Your body clock for a week * | 0 | Temperature and alertness, fit of a sine | 1. Normal sleep only; the data stay private |
| 48 | Undergraduate | Sealed colour kit for coliforms in tap water | club | Colour or no colour, with a blank | 3. Club lab. Never opened. It does not prove that water is safe |
| 49 | Undergraduate | Barcode of a plant by PCR and gel | club | Fragment length, species match | 3. Club lab. Plant DNA only, no human sample |
| 50 | Undergraduate | Transformation of a harmless laboratory strain | club | Colonies for each microgram | 3. Only in a recognised laboratory. The page explains the idea and refers to the maker's manual |
| 51 | Elementary | Glitter on the hands: how a germ travels * | 0 | Glitter left after water only, and after soap | 1. Coarse craft glitter, away from the eyes |
| 52 | Elementary | Winged paper seeds * | 0 | Time of the fall, distance from the start | 0 |
| 53 | Elementary | Paper moths on a wall * | 0 | Moths found in one minute, by colour | 0 |
| 54 | Elementary | One square metre in sun and in shade * | 0 | Kinds and numbers in each square | 1. As lab 4 and lab 6 |
| 55 | Elementary | A salt dough fossil and a time rope * | 0 | Length of rope for each age | 1. Do not taste the dough, keep it from pets, an adult uses the oven |
| 56 | Middle | Water caught in a bag round a twig * | 0 | Volume of water in a day | 1. A clear bag is not a toy; take it off the same day |
| 57 | Middle | Lengths of beans, and coins for two parents * | 0 | A histogram, and counts of the four pairs | 0 |
| 58 | Middle | Beans on a patterned cloth * | 0 | Share of each colour after each round | 0. Small parts: not with a child under 3 |
| 59 | High school | A shoot in a box with one hole * | 0 | Angle and length of the shoot | 1. As lab 2 |
| 60 | High school | Parts of a flower * | 0 | Number and place of each part | 1. Pollen allergy; a knife with a round end or an adult cuts |
| 61 | High school | A die changed with clay * | 0 | Counts of the six faces, chi-square | 0 |
| 62 | High school | A key for ten trees * | 0 | A key that another person can use | 1. As lab 6 |
| 63 | High school | An ethogram of one animal * | 0 | Time in each behaviour, agreement of two watchers | 0. Watch from a distance, no feeding |
| 64 | High school | The body plan of a cooked prawn * | 0 | Number and type of the limbs | 1. Not with a shellfish allergy; from the kitchen, never from the wild |
| 65 | Undergraduate | Estimate the leaves on a tree * | 0 | Number of leaves, by two ways | 0. Stay on the ground |
| 66 | Undergraduate | Potato cubes in food colour * | 0 | Depth of the colour in cubes of three sizes | 1. An adult cuts; food colour stains |
| 67 | Undergraduate | A red cabbage indicator * | 0 | Colour for each liquid, order of pH | 1. Kitchen liquids only, never cleaning products |
| 68 | Undergraduate | Gas from vinegar and baking soda in a loose balloon * | 0 | Volume of gas against the mass of soda | 1. A loose balloon, never a closed bottle |
| 69 | Undergraduate | A buffer from the kitchen * | 0 | Drops of vinegar before the colour changes | 1. As lab 67 |
| 70 | Undergraduate | Clay molecules and their mirror images * | 0 | Which models match when turned | 0. Clay in small parts: not with a child under 3 |
| 71 | Undergraduate | Spearmint and caraway by smell * | 0 | Right answers out of ten | 1. Ask about allergies; smell, do not taste |
| 72 | Undergraduate | Butter and oil that melt * | 0 | Temperature or time of melting | 1. Warm water only, no flame |
| 73 | Undergraduate | Tea that cools * | 0 | Temperature against time, fit of a curve | 1. Hot water: an adult pours |
| 74 | Undergraduate | Dye in water and in gelatine * | 0 | Distance of the colour against time | 0 |
| 75 | Undergraduate | Interview an older person about health in their childhood * | 0 | A dated story checked with one written source | 0. Consent; the person may stop at any time |
| 76 | Undergraduate | A diary of "for" and "so that" * | 0 | Number of purpose words in one week of reading | 0 |
| 77 | Undergraduate | A committee by lot * | 0 | Decision and reasons of the group | 0 |
| 78 | Undergraduate | A brown apple, with and without lemon * | 0 | Colour from photos against time | 1. An adult cuts; a card of colours in each photo |
| 79 | Undergraduate | Read again or recall? * | 0 | Words remembered after two days | 0. Consent |
| 80 | Undergraduate | A phone photo in dim light * | 0 | Spread of the grey values against light | 0 |
| 81 | Undergraduate | A coin in gelatine * | 0 | Depth of a coin in gelatine of three strengths, as a measure of stiffness | 1. An adult pours the hot water |
| 82 | Undergraduate | Kernels on an ear of maize | 0, and a teaching ear | Counts of kernel colours and shapes against 3:1 or 9:3:3:1 | 0. The ear is for teaching and is not food |
| 83 | Undergraduate | A text from paper strips * | 0 | Share of a printed text put together again, with and without a repeated phrase | 0 |

Labs 51 to 64 came with the plans of the school shelf, labs 65 to 80 with those of shelf F, lab 81 with those of shelf T, and labs 82 and 83 with those of shelf G, so the levels are not in order after lab 50. A volume may add labs that keep all the rules of this file. A new lab gets the next number here in the same pull request.

One lab with the reader's own body cells is allowed at home: cells from the inside of the reader's own cheek, taken with a clean cotton bud, for C1. The bud and the slide go into a closed bag and into the bin, nothing is cultured, and nobody uses the cells of another person.

## 41.5 Data labs

A data lab says what was measured, by whom, on which organisms, what the reader computes, and what the authors found, so that the reader can compare. The sources and their licences are in 44-numbers-and-data.md. Examples:

| Volume | Data | What the reader finds |
| --- | --- | --- |
| S24 | iNaturalist records of flowering | Flowering dates move with latitude, and the effort of the observers matters |
| G1 | Published counts of fruit fly crosses | Linkage, and a map distance |
| G5 | A public nanopore read set of a harmless organism | Read lengths, errors, and a small assembly |
| E1 | Mitochondrial genes of mammals | A tree, and how sure each branch is |
| H4 | Case counts of an old influenza outbreak in a school | A fit of the SIR model, and what it leaves out |
| N1 | Recorded spikes of a neuron | The Hodgkin-Huxley model, and where it fails |
| M2, T1 | A small core network of *Escherichia coli* | Growth by flux balance, and which reactions it needs |
| M10 | Predicted and measured protein structures | Where a prediction is good, and what its confidence means |

The home volume of each example is set in the shelf file. If a shelf file and this table differ, the shelf file is right.

## 41.6 Hazard classes and safety

| Class | Meaning | Rule |
| --- | --- | --- |
| 0 | No special hazard | A sentence on what to look after |
| 1 | Simple care, such as washing hands | A safety box |
| 2 | An adult takes part at school level; goggles, gloves or a health question | A safety box, and a check by a science teacher or a safety officer before the release |
| 3 | A school laboratory or a community laboratory only | Never in a list of home labs. `bhb check` refuses it there |

The page "Before you begin" stands in the front matter of each volume with labs. It has the "Never" list, in both languages:

1. Never open a plate or a bag with unknown growth.
2. Never grow samples from people, animals, toilets, soil, raw meat or sewage.
3. Never change the genes of a living thing at home.
4. Never use blood, saliva or urine.
5. Never taste an experiment. Food labs happen in a clean kitchen with food tools only.
6. Never eat a wild plant or a mushroom because of this book or an app.
7. Never touch a sick or dead animal.
8. Never release an animal, a plant or a microbe that was bought or bred.
9. Never close a vessel in which something ferments.
10. Never use mains current. Batteries only.
11. Never mix cleaning products.
12. Never use a result to find or treat an illness.

The reasons stand beside the rules. An unknown colony can be a pathogen, and a sealed plate is safe only while it is sealed. A biosafety level belongs to a laboratory with trained people, not to a kitchen. A fermenting bottle can burst. Three apps for mushrooms named fewer than half of the samples correctly in one test. Genetic modification at home is forbidden or needs a licence in many countries, among them Germany and Vietnam, so the handbook has one rule for every reader.

## 41.7 Fieldwork

1. **People first.** Go with someone, tell someone where, look at the weather, stay out of water, stay away from roads and cliffs. A child goes with an adult.
2. **Leave the place as it was.** Turn stones back. Take photographs and numbers, not animals or plants. Take a leaf only from a common plant, and only where it is allowed.
3. **Animals with a backbone are watched from a distance.** No traps, no bait, no nests, no handling, no recorded calls.
4. **Snails and slugs** can carry the rat lungworm. Use gloves or a tool, and wash hands. This matters in Vietnam, where the golden apple snail is common.
5. **Ticks and mosquitoes.** Long trousers, a look at the skin after the walk, and the advice of the national health service on the page.
6. **Birds.** No dead or sick birds, no feathers, no droppings.
7. **Invasive species** are counted where they are. Nobody breeds, moves or releases them. The page names the list of the country.
8. **Rare species and homes.** A photograph can carry its place. The text shows how to hide the place of a rare species and of the reader's home before an upload.
9. **Permission.** Ask before going on private land. Follow the rules of a park.

Each field activity has two versions: a private one with a table on paper, and a shared one with an upload to iNaturalist or a national platform. A child under 13 uses the private version, or an adult does the upload.

## 41.8 Animals and people

**Animals.** The rules are replacement, reduction and refinement: use no animal where a model or data can teach the same thing, use few, and make their stay short and mild. Home labs watch. A woodlouse in a box for ten minutes and a water flea under the lens for some minutes are the limit. A lab that kills, hurts or frightens an animal is not in the handbook, and the text says how the classic experiments treated animals and what the law asks today (F11).

**People.** A lab with other people has a consent page in both languages: what happens, how long, that anyone can stop at any time without a reason, and that no names go into the data. For a child, a parent agrees and the child agrees too. No lab uses flashing pictures, loss of sleep, fasting, breath holding or medicines. Data from readers come in only as totals, or with the written consent of an adult.

**Genes.** No lab asks a reader to upload their own genome or the genome of a relative. The labs use open data from people who agreed to share. The page says that a genome also tells about relatives, and what the law protects and does not protect.

**Data with a history.** Each data card has fields for the origin of the samples, the consent, the licence, and the terms of a community or a country. F11 teaches the Nagoya Protocol and the CARE principles.

## 41.9 What the handbook does not teach

**Aim.** The handbook teaches how life, disease and defence work. It does not raise anyone's ability to cause harm. The policy covers text, figures, problems, solutions, code, data, Lean files, captions, links and translations, in both languages, and also text and code that an AI drafted.

**Taught in full.** Cell and molecular biology, genetics, evolution, physiology, ecology and development. Immunology, vaccines, antibiotics, diagnostics and public health. Epidemic models with public case data, and models of control. The evolution of resistance as population genetics. Alignment, trees and assembly on public data. How PCR, cloning, sequencing and CRISPR work, with harmless teaching examples. Biosafety, bioethics, the Biological Weapons Convention, and the history of accidents and misuse at the level of a history book.

**Concepts only.** The page explains the idea, why it matters, who decides and what the debate is. It gives no parameters, sequences, strains, conditions, yields or fault finding for a named agent.

| Subject | What the page has | What it leaves out |
| --- | --- | --- |
| Virulence, spread and host range | The biology of the idea and its evolution | A list of changes that raise them |
| Toxins | What the molecule does in the body, the signs, the treatment | Production, purification, stability |
| Gain-of-function research | The history, the arguments, the rules of today | Methods and results that would guide a repeat |
| Viral vectors, reverse genetics, synthetic genomes | What they are and what medicine uses them for | Protocols for a pathogen |
| Phage therapy, gene drives, engineered release | Models with abstract parameters; who decides | Designs for a release |
| Screening of DNA orders | That it exists, and why | Its gaps |
| Mirror life | Chirality in full, the warning of 2024 and the call not to build it | Any route |
| AI for the design of molecules | Harmless proteins in full; misuse as a question of policy | Models, data or prompts for harmful functions |

**Never printed.** A method, a set of parameters or a fault finding that would help someone to obtain, grow in quantity, make, strengthen, stabilise, store or spread a pathogen or a toxin. Help to escape immunity, vaccines, treatment, detection or screening. A route to bring back an extinct agent or to build a mirror organism. A list that ranks agents, mutations or sites by the harm that they could do. Code, data, trained models or problems that search for such changes. A link to material of this kind. If a source must be cited, the text cites the policy or the review.

**The five questions.** The author of a chapter in shelves B, H and T, in G and M where a pathogen or a toxin appears, in F11, F15 and X, and of any page that `bhb check` marks, answers these questions in the pull request:

1. Does the page name a pathogen or a toxin that harms people, animals or crops?
2. Could it help with one of the seven outcomes that the policy of the United States of July 2026 names: more harm, weaker immunity, resistance or escape from detection, more spread or stability, a new host range, a more susceptible host, or the return of an extinct agent?
3. Does it give a quantity, a sequence, a condition or an order of steps that a school book or a first-degree textbook leaves out?
4. Does it join scattered public facts into a usable method? "It is already public" is not an answer.
5. Can the page reach its goal with a harmless organism, an abstract model or less detail? If yes, change it.

A yes to question 2, 3 or 4 stops the page. A second editor reads it. If a doubt remains, a biosafety professional from outside the project reads it. If a doubt still remains, the page moves to less detail. Nobody clears their own page. A page that is stopped is not discussed in a public issue.

**Human embryos and gametes.** D2, D7 and D10 describe work with human embryos, germ cells and models of embryos. A named reader for ethics reads them before their first release (question Q8 names the reader).

**Running it.** The policy stands in `SECURITY.md` and `docs/content-policy.md` of `biology-handbook`, with the private channel for reports and the date of the last review. A reported passage comes down first, and the talk follows. The change note says "removed under the content policy" and does not describe the passage. The policy is read again each December, and when the rules of the WHO, the United States or Vietnam change. The Vietnamese page gets the same reading as the English page. The volumes B2, B3, B9, B12, H18, T8, X6 and F15 have a named reader for this policy before their first release (Q8 in 51-open-questions.md).

## 41.10 Testing the labs

A lab is ready when a second person has done it with the kit of the volume, the result has the expected direction and size, and the field `tried` names the person (or "a second reader") and the month. The data of this trial are the example data set of the lab. A lab of class 2 also has its safety check.

Until someone has done a lab, the book shows open data from a published study, or a simulated result. The label is on the figure and in the text: "simulated data, no one has done this lab yet with our kit". A simulated result never looks like a measured one. The page "Labs" of the site shows which labs have been tried.

## 41.11 What the tool checks

| Rule | `bhb check` fails when |
| --- | --- |
| Safety box | A lab of class 1, 2 or 3 has no safety box |
| Class | A lab of class 3 has the kind `home`, `field` or `activity` |
| Control and replicates | A home lab has no `control`, or fewer than five `replicates` without a reason |
| Organisms | An organism of a lab is not in `organisms.yaml`, or is marked there as a pathogen, protected or invasive |
| People | `people: others` without the consent page; a consent page in one language only |
| Words | A lab names a thing of the "Never" list |
| Kit | A part is not in the kit of the volume or of a lower one |
| Trial | A released volume has a lab with an empty `tried` and no label on its example data |
| Policy | A marked page has no answers to the five questions in its pull request (the review template asks; the tool lists the marked pages) |

The checks find words, not meaning. A person reads every lab.
