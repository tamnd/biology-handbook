# 42. Figures and code

Most of biology is seen before it is measured. A reader who cannot see a ribosome, a gill or a food web learns only words. So the picture system is the largest tool of Biology 3.0, and the pictures of a chapter are planned before its text. This file sets the kinds of pictures, how each is made, how many a chapter has, the rules that keep them honest, and the simulations.

## 42.1 Two sources, and no third

A picture in the handbook has one of two sources.

1. **A program.** The picture is drawn by a program in `figs/<code>/` from numbers, coordinates, sequences, trees or measured data. The program is printed under the picture in the web edition.
2. **A real image with an open licence.** A photograph, a micrograph, a scan, a historic plate. It has a credit, a licence, a source link and a sidecar file with the organism, the method, the magnification and any change that was made (`images/<code>/<name>.yaml`).

There is no third source. **No picture comes from an image generator.** Such pictures show cells, bones and molecules that look right and are wrong, and a learner cannot tell. A figure copied by hand from a textbook or a paper is not allowed either: the handbook draws its own from the data or from the known structure.

## 42.2 How many

| Level | Pictures, at least | Of these, real photographs or micrographs |
| --- | --- | --- |
| elementary | One on every page, large | Half |
| middle | One for each 200 words | A third |
| high | One for each 300 words | A quarter |
| undergraduate | One for each 400 words | A fifth |
| graduate | One for each 600 words | As the subject needs |
| research | One for each 700 words, most of them data | As the subject needs |

A chapter of 9,000 words at undergraduate level has about 22 pictures: one opening plate, one map of the chapter, five to eight mechanism strips, four to six plots of data, three to five photographs, and the rest structures, trees or maps. The plan of a chapter lists its pictures with their kind before the text is written, and `bhb check` counts them.

## 42.3 The kinds of pictures and how each is made

| Kind | What it shows | How it is made |
| --- | --- | --- |
| Data plot | Points, distributions, survival curves, dose response, time series | A program that reads `data/<code>/`; shows each data point when there are fewer than about 100, and the uncertainty always |
| Model plot | A model beside the data, a phase portrait, a bifurcation | A program that reads the output of a Go simulation |
| Mechanism strip | A process in 3 to 8 numbered panels | The parts library (42.4) |
| Molecule | A protein, a complex, DNA, a drug in its pocket | Drawn by a program from coordinates of the Protein Data Bank, with the entry code in the caption; styles: ribbon, surface, atoms, outline |
| Chemical structure | Small molecules, reactions, pathways | Drawn by a program from a line notation (SMILES), so that the structure is checked |
| Cell and tissue | A cell cut open, an epithelium, a synapse | The parts library, with true relative sizes; the volume "at scale" pictures are drawn from counted numbers |
| Body and organ | The heart, the gut, the skeleton, a flower, a leaf in section | The body library: outlines drawn as curves by a program, checked by a reader who knows anatomy |
| Organism | A species, a life stage, a behaviour | A photograph, or an outline from the library of silhouettes with its licence |
| Micrograph | What a microscope shows | A real image with a scale bar and the method (light, fluorescence, electron, cryo) |
| Gel, blot, sequence, reads | The raw result of a method | Drawn from data; a real image where the text teaches the reading of a real image |
| Genome | A gene model, a track, a synteny plot, an alignment | Drawn from annotation files by a program |
| Tree | A phylogeny, a pedigree, a cell lineage | Drawn from a tree file, with a time axis or a scale and support values |
| Network | A food web, a pathway, a regulation circuit | Drawn from a table of links; laid out by hand positions in the program, not at random |
| Map | A range, an outbreak, a biome | Drawn from open occurrence data and open base maps |
| Plate | A full-page picture that opens a chapter | A photograph, or a program that composes many parts, such as the inside of a bacterium with its proteins at true size and number |

## 42.4 The parts library

`bhb.figlib.bio` holds the parts that every volume uses. A part has one drawing, one colour family and one name, so that the reader knows it again.

| Group | Parts |
| --- | --- |
| Membranes | Bilayer along any curve, channels, pumps, receptors, vesicles, cell walls |
| Nucleic acids | Double helix, flat ladder, single strand, replication fork, chromosomes at each stage, nucleosomes, plasmids, gene models |
| Proteins | Generic shapes with sites, enzymes with a pocket, motors on tracks, antibodies, complexes traced from real coordinates |
| Cells | Bacterium, archaeon, animal cell, plant cell, yeast, neuron, muscle fibre, blood and immune cells, sperm and egg, epithelium |
| Organelles | Nucleus, endoplasmic reticulum, Golgi body, mitochondrion, chloroplast, lysosome, vacuole, cytoskeleton |
| Viruses | Icosahedral, helical, enveloped, phage with tail |
| Bodies | Human outline and organ systems, heart, kidney, lung, gut, brain, eye, ear; fish, bird, insect and worm plans; flower, leaf, stem, root |
| Ecology | Silhouettes with a scale, pyramids, cycles, webs, soil and water columns |
| Laboratory | Tubes, plates, gels, columns, microscope, sequencer, mouse and fly symbols, flow of an experiment |

Rules of the library:

1. **Colour means a thing.** DNA, RNA, protein, membrane, energy carriers, water and signals each have one colour family in all 260 volumes, and each has a pattern or a shape too, so that the picture works in grey and for readers who do not see all colours.
2. **Size means size.** Each part knows its real size in nanometres or metres. A picture is to scale, or it says "not to scale". A `scale` strip beside the picture shows the size on the ladder from atom to biosphere.
3. **Each part has a source.** The outline of a part comes from a structure, a micrograph or an anatomy reference that its file names.
4. **Labels come from the glossary**, so that the Vietnamese picture is made from the same program.

## 42.5 Mechanism strips

A strip is the main teaching picture of the handbook.

- Each panel has a number, and the text beside it has the same number.
- Only one thing changes from one panel to the next, or the text says that two things happen at once.
- What moves has an arrow, what changes has the accent colour, and the rest is quiet.
- The strip says what drives each step: diffusion, a gradient, ATP, a signal, chance.
- The strip says how long the process takes and how many of the parts there are, when that is known.
- On the web the strip plays as a slow animation that the reader can stop, step and turn back. In print it is complete without the animation.

## 42.6 Honest pictures

1. **Molecules are crowded and always moving.** At least one picture in each cell volume shows the real crowding. The tidy drawings say that they leave out the crowd.
2. **Colours in micrographs are added.** The caption says which colours are real, which are stains and which were put in by a computer.
3. **A typical cell, body or flower does not exist.** Drawings say what they are a model of. Pictures of people show different ages, sexes and skin colours, above all where a sign of disease looks different on dark and light skin.
4. **Trees do not rank.** Trees are drawn so that humans are not always at the end, and some are turned to show that rotation at a node changes nothing.
5. **A plot shows its data.** Bars alone never stand for a small sample. The number of samples and what the error bars mean are in the caption.
6. **A real image may be cut or made brighter as a whole**, and the sidecar says so. Nothing is painted in or taken out.
7. **Alt text says what the picture teaches**, not only what it is.

## 42.7 Simulations

- **Go is the language of the simulations.** Each one is a Go program in `sims/<code>/<name>/` with a `main.go`, a test file and a short README. Numerics use the standard library and gonum.
- **Every simulation has a test against a known result**: an exact solution (the logistic curve, the Michaelis-Menten steady state), a conserved quantity (the total of a closed cycle, the constant of the Lotka-Volterra model), a known distribution (Wright-Fisher, birth and death), or a published number.
- **Random models are tested as random models.** The seed is fixed for figures. The test runs many seeds and compares the mean and the spread with the theory, with a stated chance of a false alarm.
- **The model says what it leaves out.** A box in the text lists the assumptions, and one problem asks the reader to break one of them.
- **The reader changes it.** Each simulation names two or three things to change and what the reader should see.
- **The output feeds the figures.** The build runs the simulation, writes CSV or JSON, then draws the figure.
- **On the web** the same Go source runs as WebAssembly with sliders. School volumes show the animation. Higher volumes show the code too.

The main families, each with a shared package so that volumes do not write it twice:

| Package | Models | First home |
| --- | --- | --- |
| `sims/lib/walk` | Diffusion and random walks | C1 |
| `sims/lib/kinetics` | Reaction rates, enzymes, Gillespie simulation | F5, M1 |
| `sims/lib/popgen` | Wright-Fisher, Moran, coalescent, selection, linkage | E2 |
| `sims/lib/pop` | Growth, competition, predators, age classes | L2 |
| `sims/lib/epi` | SIR and its family, networks | H4, H9 |
| `sims/lib/neuro` | Cable, Hodgkin-Huxley, integrate and fire | N1, N7 |
| `sims/lib/seq` | Sequences, alignment, trees, reads | F6, G5, E3 |
| `sims/lib/agents` | Agents on a grid or in space: tissue, flocks, forests | D6, N20 |
| `sims/lib/net` | Gene and metabolic networks | T1 |

## 42.8 Code in the text

Short Go listings in the text come from `sims/` or `examples/<code>/` and are included by `bhb`, never typed by hand, so that the printed code is the tested code. Listings longer than 40 lines are shown in part with a link to the full file. Research volumes name the codes of the field with their versions and licences; the handbook does not ship them.

## 42.9 Checks

`bhb check` fails on: a figure without its program or its sidecar; an image without a licence, a credit or a source; a licence that does not allow use in this book; a picture of a real thing without a scale or the words "not to scale"; a mechanism strip whose numbers do not match its text; a molecule without its entry code; a simulation without a test or with a failing test; a listing that differs from its source; a figure without alt text; a chapter with fewer than two thirds of the pictures of its level.
