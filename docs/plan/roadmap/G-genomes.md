# Shelf G: Genes and genomes

Shelf G holds the science of genes: how they pass from parents to offspring, how a cell copies, reads, repairs and changes them, how whole genomes are read and compared, and how people now edit them. Five undergraduate volumes make the main path. G1 Genetics teaches crosses, maps and pedigrees, G2 Molecular Biology the path from DNA to protein, G3 Genomics the reading of whole genomes, G4 Human Genetics the genetics of people, and G5 Bioinformatics Algorithms the programs that compare and assemble sequences. Six graduate volumes go deeper: gene regulation (G6), chromatin (G7), RNA (G8), replication, repair and recombination (G9), quantitative and statistical genetics (G10) and genome editing (G11). Ten research volumes, G12 to G21, follow the new work: single cells, the folded genome, sequence models, complex traits, rare variants, mobile DNA, new kinds of RNA, pangenomes, translation and new editing tools. The borders are these. S18 and S19 teach heredity and DNA at school level. Shelf C has the cell, and mitosis and meiosis as events (C1); shelf G has everything between DNA and protein. Shelf M has protein structure and enzymes. Shelf E has allele shares in populations, drift, the coalescent and linkage disequilibrium (E2), and the history of descent. D10 has crossovers, interference and the making of eggs and sperm. B3 has the genetics of bacteria and B10 has CRISPR as an immune system of bacteria. H6, H8 and H19 have disease, cancer and gene therapy. F6, F7, F11, F14 and F15 have code, laboratory tools, ethics, statistics and machine learning. Shelf T has circuits and synthetic genomes, X6 has the governance of biology and X8 has gene drives. The mathematics comes from Math 3.0: probability (math3:S21) and algorithms (math3:D12).

## Summary

| Code | Title | Level | Year | Pages | Milestone |
| --- | --- | --- | --- | --- | --- |
| G1 | Genetics | undergraduate | 1 | 460 | Predict and test crosses; map three genes from fly counts |
| G2 | Molecular Biology | undergraduate | 2 | 460 | Follow one gene from DNA to protein in a real record |
| G3 | Genomics | undergraduate | 3 | 420 | Judge how complete a genome is; annotate one gene |
| G4 | Human Genetics | undergraduate | 3 | 400 | Risk from a pedigree with Bayes; read a variant record |
| G5 | Bioinformatics Algorithms | undergraduate | 4 | 430 | Prove an alignment correct; search a Burrows-Wheeler index |
| G6 | Transcription and Gene Regulation | graduate |  | 430 | Model a promoter; test that an enhancer controls a gene |
| G7 | Chromatin and Epigenetics | graduate |  | 420 | Test whether a mark causes a change; judge inheritance claims |
| G8 | RNA Biology | graduate |  | 400 | Fold an RNA by program; compare RNA medicines |
| G9 | DNA Replication, Repair and Recombination | graduate |  | 400 | Time a genome copy; choose the repair path for a damage |
| G10 | Quantitative and Statistical Genetics | graduate |  | 450 | Split trait variance; run and read a GWAS |
| G11 | Genome Editing | graduate |  | 380 | Explain editors and their errors; read an editing trial |
| G12 | Single-Cell and Spatial Genomics | research |  | 390 | Same test per cell and per donor, and why they differ |
| G13 | The Genome in Three Dimensions | research |  | 360 | Loops before and after cohesin loss, with an extrusion model |
| G14 | Genome Language Models | research |  | 380 | Small sequence models tested fairly against a baseline |
| G15 | The Genetics of Complex Traits | research |  | 390 | A scan with false signals from structure removed |
| G16 | Rare Variants and Genomic Medicine | research |  | 370 | New variants, a burden test and the bias of penetrance |
| G17 | Mobile DNA and Genome Conflict | research |  | 360 | Bursts of mobile DNA dated, and a drive model |
| G18 | Non-Coding RNA and RNA Modification | research |  | 370 | Ten long RNAs sorted by the evidence for function |
| G19 | Pangenomes and Genome Assembly | research |  | 370 | A yeast genome assembled and judged, and a graph region |
| G20 | Translation and Proteomics | research |  | 380 | Footprints, peptides with decoys, and protein against mRNA |
| G21 | Frontiers of Genome Engineering | research |  | 370 | Outcomes of edits measured, and one trial reviewed |

Totals: 21 volumes, 8,390 pages. Undergraduate: 5 volumes, 2,170 pages. Graduate: 6 volumes, 2,480 pages. Research: 10 volumes, 3,740 pages.

## Undergraduate

### G1 Genetics

```yaml
code: G1
title: Genetics
slug: genetics
shelf: G
level: undergraduate
year: 1
prereqs: [C1, S18]
math3: [math3:S21]
physics3: []
pages: 460
fields: ["Genetics", "Evolutionary Biology"]
status: planned
```

**Why read it.** In his paper of 1866 Gregor Mendel reported 7,324 seeds from hybrid peas: 5,474 round and 1,850 wrinkled, close to three to one. From counts like these, long before anyone knew what a gene is made of, geneticists found that heredity comes in units, that the units lie in a line on chromosomes, and how far apart they lie. This volume teaches that way of thinking: from crosses and counts to genes, and from genes to predictions that a new count can test. It also tells how the same science was used against people, so that you can tell the science from its misuse.

**Milestone.** You can predict the offspring of a cross with up to three genes, test the prediction with chi-square, find the order of three linked genes and the distances between them from published fly counts, and give the likely mode of inheritance and a risk from a pedigree.

**Chapters.** 1 Like and unlike: why do offspring resemble their parents but never copy them? Johannsen's pure lines of beans (1903), and why blending cannot explain a trait that skips a generation. 2 Mendel's factors: what explains the return of a hidden form? Two factors in each plant, one given at random, so two hybrids give 1:2:1 and 3:1 (Th27). 3 Chance and evidence: when does a count fit a ratio? Product and sum rules, the binomial and chi-square; Fisher's claim of 1936 that Mendel's fit was too good is still debated. 4 Genes on chromosomes: why do genes act as Mendel said? Homologues separate in meiosis; Morgan's white-eyed fly (1910), Bridges' exceptional flies (1916), and XY, ZW and haplodiploid sex. 5 What alleles do: does dominant mean strong or common? Neither: incomplete dominance, ABO, the yellow mouse allele that gives 2:1, penetrance and expressivity. 6 Genes that act together: why does a cross give 9:7 or 9:3:4? Epistasis in one pathway, and one gene for one enzyme (Beadle and Tatum, 1941). 7 One gene or two? The complementation test, and Benzer's map of *rII* in phage T4 (1961). 8 Linkage: why do some genes travel together? Sturtevant's first map (1913) and the exchange seen in maize (Creighton and McClintock, 1931). 9 Three genes at once: how do we find order and true distance? Double crossovers, interference, and the map functions of Haldane and Kosambi (Th30 to Th32); D10 has the cause of interference. 10 Tetrads: what do the four products of one meiosis show? Centromere distances in *Neurospora* and yeast, and gene conversion (G9). 11 Mutation: where do new alleles come from? Muller's X-rays (1927), rates, more new mutations in children of older fathers (Kong and colleagues, 2012), and screens; E1 shows that need does not direct mutation. 12 Changed chromosomes: deletions, inversions that hide recombinants, half-sterile translocations, and polyploid wheat and bananas. 13 Outside Mendel's rules: organelle genes from the mother, a snail shell that follows the mother's genotype, imprinting (G7) and selfish genes (G17). 14 Pedigrees: how can we study people, whom nobody may cross? The main patterns, and the 2/3 for a healthy sibling; G4 goes further. 15 Many genes: how do Mendel's units make a smooth curve? Nilsson-Ehle's wheat (1909), and the yarrow of Clausen, Keck and Hiesey that grows differently at each altitude; G10 measures heritability. 16 Genetics misused: could sterilisation remove a recessive allele? No, most copies are in healthy carriers (E2); forced sterilisation in the United States from 1907, Buck v. Bell (1927), the German law of 1933 and Lysenko, with F9 for the full history.

**Pictures.** 1 Opening plate: the seven traits of Mendel's peas, drawn from life, with his counts. 2 A Punnett square and a branch diagram for one two-gene cross. 3 Chi-square curves for one and three degrees of freedom. 4 Two pairs of homologues that line up in meiosis in two ways. 5 Morgan's cross and its reciprocal as a strip of flies. 6 Sturtevant's map of 1913, redrawn. 7 The eight classes of a three-point cross as a bar chart. 8 Recombination against map distance, raw and with the functions of Haldane and Kosambi. 9 Ordered spores of *Neurospora* with first and second division patterns. 10 Benzer's deletion map of *rII*, redrawn. 11 Deletion, inversion loop and translocation cross in meiosis. 12 One pedigree for each main pattern. 13 Wheat colour classes for one, two and three genes. 14 A time line of genetics and its misuse, 1866 to 1948.

**Labs.** Home: coins for two parents (lab 57 of 41-experiments.md), extended to three genes. Home: a die weighted with clay, to learn when chi-square sees a bias (lab 61). Home: count kernel colours and shapes on a teaching ear of maize and test 3:1 or 9:3:3:1 (lab 82). Home or school, with legal seed: fast plants for one trait over two generations (lab 36). Club: a fruit fly cross (lab 42). Data: Mendel's counts from the text of 1866; Sturtevant's fly counts (1913) for a map; Benzer's deletion tests (1961). No lab changes the genes of a living thing or uses the reader's DNA, blood group or family: pedigrees are invented or historical.

**Simulations.** `cross`: random gametes from independent genes; check: the selfed triple heterozygote gives 27/64 offspring with all three dominant forms. `chisq`: chi-square and its tail; check: Mendel's 6,022 yellow and 2,001 green seeds give 0.015 with one degree of freedom. `crossover`: crossovers as a Poisson process; check: at 0.5 Morgan the recombinant share is (1 - e^(-1))/2, about 0.316, and never above one half. `threepoint`: order, distances and coincidence from eight counts; check: the outer frequency equals the two inner frequencies minus twice the double crossover share. `pedigree`: chances by listing genotypes; check: a healthy child of two carriers is a carrier with chance 2/3. `polygene`: check: two equal additive genes give five classes in the ratio 1:4:6:4:1. `selfing`: check: after five generations of selfing the share of heterozygotes is 1/32.

**Sources.** Anthony Griffiths, John Doebley, Catherine Peichel and David Wassarman, Introduction to Genetic Analysis (12th edition, 2020). Todd Nickle and Isabelle Barrette-Ng, Online Open Genetics (open, CC BY-SA 3.0). Alfred Sturtevant, A History of Genetics (1965). Elof Axel Carlson, Mendel's Legacy (2004). Daniel Kevles, In the Name of Eugenics (1985). Gregor Mendel, Versuche über Pflanzen-Hybriden (1866, free). The Genetics Concept Assessment (Smith, Wood and Knight, 2008) and the Dominance Concept Inventory (Abraham and colleagues, 2014), linked and not copied.

**Lean.** Two hybrids give 1:2:1 and 3:1, and two independent genes 9:3:3:1 (Th27). Selfing halves the share of heterozygotes in each generation (Th28). With crossovers as a Poisson process, recombination has chance (1 - e^(-2d))/2 (Th30); without interference two intervals combine as r1 + r2 - 2r1r2 (Th31); Kosambi's function tanh(2d)/2 solves dr/dd = 1 - 4r^2 (Th32). Lean checks these sums of chance, not that real flies follow them.

**Links.** Needs C1 and S18. Uses math3:S21 for probability. Opens G2, E1, B1 and F11. Meiosis as an event is in C1, crossovers and interference in D10, allele shares in populations in E2, heritability in G10, human pedigrees in depth in G4, and the full history of ideas and of harm in F9.

### G2 Molecular Biology

```yaml
code: G2
title: Molecular Biology
slug: molecular-biology
shelf: G
level: undergraduate
year: 2
prereqs: [G1, M1]
math3: []
physics3: []
pages: 460
fields: ["Molecular Biology", "Biochemistry"]
status: planned
```

**Why read it.** Before a human cell divides, it copies about six billion bases of DNA, and every day it reads only the genes that it needs. This volume shows how DNA is copied, read into RNA and translated into protein, and how a cell chooses which genes to read. Each idea comes with the experiment that tested it, so that you can judge a new claim in the same way.

**Milestone.** You can follow one gene from DNA to protein: find the promoter, the exons and the reading frame in a real gene record, predict what a change of one base does to the protein, and explain from data how a bacterium switches a set of genes on and off.

**Chapters.** 1 What genes are made of: how was DNA shown to be the genetic material? Griffith (1928), Avery, MacLeod and McCarty (1944), and Hershey and Chase (1952), read for their controls. 2 The double helix: what does the structure explain? Chargaff's ratios, the photograph of Franklin and Gosling, base pairs and opposite strands, and the credit owed to Franklin. 3 Copying DNA: how is each strand a template? Meselson and Stahl (1958), growth only at a 3' end, and Okazaki fragments (1968); G9 has the machine. 4 Genes and proteins: how does a gene fix a protein? Sickle cell haemoglobin differs in one amino acid (Ingram, 1957), and mutations and protein changes lie in the same order (Yanofsky and colleagues, 1964). 5 Transcription: RNA polymerase, promoters, sigma factors, and three polymerases in eukaryotes. 6 RNA processing: why is the message shorter than the gene? Caps, tails, and splicing, found in 1977 by the groups of Sharp and of Roberts. 7 The genetic code: how were the words read? Frameshifts showed triplets (Crick, Brenner and colleagues, 1961), Nirenberg and Matthaei read UUU, and mitochondria have exceptions (Th54). 8 Translation: tRNA, synthetases as the true decoders, and a catalytic centre of RNA. 9 Mutation in molecules: silent, missense, nonsense, frameshift and splice changes in real gene records. 10 Gene control in bacteria: how does *Escherichia coli* choose its sugar? Partial diploids gave Jacob and Monod (1961) the *lac* repressor and operator; glucose acts partly through cAMP and CAP; phage lambda holds one of two states. 11 Gene control in eukaryotes, a first look: how can one genome make many kinds of cell? Gurdon's frogs (1962), and enhancers and chromatin (G6, G7). 12 Small RNAs: RNA interference (Fire, Mello and colleagues, 1998) and the first microRNA (Ambros and Ruvkun, 1993); G8 goes further. 13 Cutting and joining DNA: restriction enzymes, recombinant DNA of 1972 and 1973, Asilomar (1975), and human insulin from bacteria (1982); F7 has the methods. 14 Genes that move: McClintock's elements in maize, and reverse transcriptase (Temin and Baltimore, 1970); G17 has mobile DNA. 15 Molecules and evolution: why is the code nearly the same in all life? A common ancestor, and ribosomal RNA that puts the domains on one tree (E3, E6).

**Pictures.** 1 Opening plate: B-DNA (1BNA) with both grooves and one base pair in full. 2 Hershey and Chase as a strip. 3 Meselson and Stahl: density curves beside the predictions of three models. 4 A replication fork. 5 The human beta-globin gene from an Ensembl record: promoter, three exons, two introns. 6 RNA and DNA hybrid with intron loops, after the micrographs of 1977. 7 The code as a wheel, with the mitochondrial exceptions. 8 Yeast phenylalanine tRNA (1EHZ) as a cloverleaf and in three dimensions. 9 The ribosomal subunits (1J5E, 1FFK), RNA and protein in two colours. 10 The *lac* operon in four states of glucose and lactose. 11 Lambda repressor and Cro on the operators. 12 A plasmid map and its gel, drawn by program.

**Labs.** Home: strawberry DNA, with no flame (lab 13 of 41-experiments.md). Home: food dyes in an agar gel, at most 27 V (lab 37). Club: a plant barcode by PCR and gel (lab 49). Only in a recognised laboratory: transformation of a harmless strain (lab 50). Data: the human beta-globin gene from Ensembl: exons, frame and the sickle cell change. Data: the band densities of Meselson and Stahl (1958). Data: public RNA sequencing of *E. coli* K-12 on glucose and on lactose from GEO. No genetic change of any living thing at home.

**Simulations.** `meselson`: semiconservative copying; check: after n rounds in light medium, n at least 1, the hybrid share is 2/2^n. `codons`: random sequence with equal bases; check: the mean number of codons up to and including the first stop is 64/3, about 21.3. `mrna`: constant synthesis and first-order decay; check: the steady level is the rate over the decay constant, and the half-life is ln 2 over the decay constant. `lac`: a logic model of repressor, operator, CAP and inducer; check: a partial diploid with one broken repressor gene stays inducible, and a broken operator on the same DNA as the *lac* genes keeps them on whenever glucose is absent, with or without lactose.

**Sources.** James Watson, Tania Baker, Stephen Bell, Alexander Gann, Michael Levine and Richard Losick, Molecular Biology of the Gene (7th edition, 2013). Bruce Alberts and colleagues, Molecular Biology of the Cell (7th edition, 2022). Horace Freeman Judson, The Eighth Day of Creation (1979). Mark Ptashne, A Genetic Switch (3rd edition, 2004). Brenda Maddox, Rosalind Franklin: The Dark Lady of DNA (2002). The Central Dogma Concept Inventory (Newman and colleagues, 2016) and the Lac Operon Concept Inventory (Stefanski and colleagues, 2016), linked and not copied.

**Lean.** Words of two bases give only 16, too few for 20 amino acids and a stop, and with words of three the map from 64 codons to 21 meanings cannot be one to one (Th54). A base carries at most two bits, so a sequence of n bases holds at most 2n bits (Th112). After n rounds of semiconservative copying, exactly two of the 2^n molecules hold an old strand. Lean checks the counting, not the chemistry.

**Links.** Needs G1 and M1. Opens G3, G4, C2, D1, B2, B3, N1, H1, T1 and T2. Protein structure is in M1, the cell around the gene in C2, copying and repair in depth in G9, gene control in G6, chromatin in G7, RNA in G8, mobile DNA in G17, laboratory methods in F7, and trees in E3.

### G3 Genomics

```yaml
code: G3
title: Genomics
slug: genomics
shelf: G
level: undergraduate
year: 3
prereqs: [G2, F6]
math3: []
physics3: []
pages: 420
fields: ["Genomics", "Bioinformatics", "Evolutionary Biology"]
status: planned
```

**Why read it.** The Human Genome Project ran from 1990 to 2003, yet the reference that followed still lacked about 8 percent of our genome. The first complete human sequence came only in 2022. This volume shows how genomes are read, put together, annotated and compared, what the data can and cannot tell, and how to check a genome before you trust it.

**Milestone.** You can take a public genome and its reads, say how complete and how accurate the genome is, find and annotate one gene, compare the region with another species, and judge a claim about how much of a genome has a function.

**Chapters.** 1 What a genome is: why do sizes differ so much? From about 160,000 bases in the bacterium *Carsonella* to an onion with about five times the human genome; size does not follow complexity. 2 How bases are read: Sanger's chain termination (1977), short reads by synthesis, and long single molecules, each with its own errors. 3 From reads to a genome: why is assembly hard? Repeats longer than the reads, and gaps at random (Lander and Waterman, 1988; Th52); G5 has the algorithms. 4 The human genome: what did the drafts of 2001 miss? GRCh38, the complete T2T-CHM13 of 2022 with 3.055 billion bases and about 200 million new ones (Nurk and colleagues), and the complete Y of 2023. 5 Finding genes: about 20,000 human protein genes from RNA, conservation and models, and annotation errors that spread. 6 Repeats: about half of our genome comes from mobile elements, most long dead; G17 goes further. 7 Comparing genomes: shared gene order, conserved elements, gene families and whole-genome duplications; E6 has the birth of genes. 8 Differences: how do two people differ? About 4 to 5 million sites from the reference (1000 Genomes, 2015), structural variants, and a pangenome of 47 people (Liao and colleagues, 2023); G19 goes further. 9 Reading activity: RNA-seq, ChIP-seq and ATAC-seq as read counts with controls. 10 How much of the genome has a function? ENCODE's 80 percent of 2012, the reply of Graur and colleagues (2013), and the much smaller share from conservation; F10 has the meaning of function. 11 Genomes of microbes: core and accessory genes and gene transfer; B5 has communities. 12 Genomes of all life: the Earth BioGenome Project and the public archives. 13 When data mislead: DNA 6mA in animals came mostly from bacteria (Kong and colleagues, 2022), and reference bias and batch effects teach the same lesson. 14 Genomes and people: who may use sequence data? The Bermuda principles of 1996, surnames found from public genomes (Gymrek and colleagues, 2013), and the CARE principles; F11 has the ethics.

**Pictures.** 1 Opening plate: genome sizes on a log scale, from *Carsonella* to onion. 2 A Sanger read, a short read and a long read of one region. 3 Coverage along a bacterial genome beside the Lander and Waterman curve. 4 Human chromosomes with the parts added by T2T-CHM13 in colour. 5 One gene as tracks: reads, gene model, conservation. 6 The human genome by class of sequence as 100 squares. 7 A human and mouse dot plot. 8 A variation graph from the pangenome. 9 RNA reads on the exons of one gene. 10 Two estimates of the functional share, each with its definition. 11 Reads by source in a set with contamination.

**Labs.** Home: strawberry DNA (lab 13 of 41-experiments.md), and why the yield says nothing about genome size. Club: a plant barcode by PCR and gel (lab 49). Data: the genome of phage lambda, 48,502 bases, from ENA: GC content, genes and k-mers. Data: a public read set of *E. coli* K-12: coverage and gaps. Data: one chromosome in GRCh38 and in T2T-CHM13: count the gaps. Data: one ENCODE RNA-seq set: the expressed genes of one tissue. Human genomes come only from open, consented sets.

**Simulations.** `coverage`: reads placed at random on a genome; check: the share of bases with no read is e^(-c) at mean coverage c, about 5 percent at c = 3. `kmers`: counts of words of length k; check: a sequence of length L has L - k + 1 words of length k. `bh`: the Benjamini and Hochberg procedure on many tests; check: when all null hypotheses are true and the tests are independent, the share of runs with any discovery is q, within sampling error. `mix`: reads from two sources; check: the share of reads assigned to the contaminant estimates the true share within binomial error.

**Sources.** Greg Gibson and Spencer Muse, A Primer of Genome Science (3rd edition, 2009). Arthur Lesk, Introduction to Genomics (3rd edition, 2017). T. A. Brown, Genomes 4 (2017). Papers: Lander and colleagues (2001), Nurk and colleagues (2022), Liao and colleagues (2023), the ENCODE Project Consortium (2012) and Graur and colleagues (2013).

**Lean.** If reads start at random as a Poisson process, the chance that a base is not covered is e^(-c) (Th52). A base carries at most two bits (Th112). Little more: most of genomics is measurement and statistics, and Lean checks only the formulas.

**Links.** Needs G2 and F6. Opens G5, G7, G11, E6 and B5. Algorithms are in G5, human genetics in G4, mobile DNA in G17, pangenomes in G19, single cells in G12, community sequencing in B5, ancient DNA in E13, statistics in F14, the meaning of function in F10, and ethics in F11.

### G4 Human Genetics

```yaml
code: G4
title: Human Genetics
slug: human-genetics
shelf: G
level: undergraduate
year: 3
prereqs: [G2, F4]
math3: []
physics3: []
pages: 400
fields: ["Genetics", "Genomics"]
status: planned
```

**Why read it.** In 1989 three groups found the gene behind cystic fibrosis without knowing what its protein did. Thirty years later, in 2019, a combination of three medicines that helps the faulty protein was approved for most people with the disease. Human genetics joins family histories, genomes and medicine, and it works with people who cannot be crossed and who have rights. This volume teaches its methods, its numbers and its duties.

**Milestone.** You can compute a carrier risk from a pedigree and a test result with Bayes' rule, compute a LOD score for linkage in families, read a variant in ClinVar and gnomAD with its evidence, and explain what a genetic test can and cannot tell a family.

**Chapters.** 1 People as subjects: what makes human genetics different? No planned crosses, small families, long generations, and rights; after eugenics (G1, F9), consent comes first. 2 Our variation: how much do two people differ? About one base in a thousand, mostly inside populations; E5 explains why a ranking of groups is not valid. 3 Risk in families: what is the chance for the next child? Bayes' rule on pedigrees, and the bias from the way families are found. 4 Linkage in families: where is the gene? The LOD score (Morton, 1955), and Huntington disease mapped to chromosome 4 (Gusella and colleagues, 1983). 5 From a place to a gene: how was the cystic fibrosis gene found? Positional cloning (1989), the change F508del, and the carrier share from the rate of disease (E2). 6 How variants cause disease, a first look: lost function, new function or a faulty copy that spoils the good one, told with sickle cell disease, the thalassaemias and fetal haemoglobin; H6 has the mechanisms. 7 Repeats that grow: why does Huntington disease start earlier in some children? CAG repeats (1993), anticipation and fragile X. 8 Chromosomes in people: what does an extra or missing chromosome do? Trisomy 21 (Lejeune and colleagues, 1959, with the credit owed to Marthe Gautier), Turner and Klinefelter syndromes, told with respect. 9 When the parent matters: why do two syndromes come from one region of chromosome 15? Prader-Willi and Angelman syndromes, and mitochondrial disease with mixed copies. 10 Tests: what can a test tell? Newborn screening since Guthrie (1963), carrier and prenatal tests on cell-free DNA, predictive value, and counselling. 11 Reading a variant: is this change the cause? gnomAD, ClinVar, segregation and the five classes (Richards and colleagues, 2015); H6 grades in full and G16 at scale. 12 Common disease, a first look: why does diabetes run in families without a pattern? Many small effects, the genome-wide studies of 2007, failed candidate genes (Border and colleagues, 2019), and doses that depend on genes (H2); G10 has the methods. 13 Ancestry, identity and the law: what can a genome say about who you are? Ancestry estimates, DNA profiles in court, the genealogy search that found a suspect in California in 2018, GINA and its gaps, and the 23andMe bankruptcy of 2025 that put customer data up for sale. 14 Harm, consent and trust: what went wrong? Henrietta Lacks (cells taken in 1951, genome published in 2013 without asking her family), the Havasupai samples, and a retracted claim of 2019 that a *CCR5* variant shortens life, which came from a genotyping error.

**Pictures.** 1 Opening plate: a family of cartoon figures with their pedigree drawn under them. 2 Variation within and between groups on one scale. 3 A Bayes table for an X-linked pedigree as areas. 4 LOD score against recombination fraction. 5 Positional cloning as a zoom from chromosome 7 to one exon. 6 The switch from fetal to adult globin in the first year. 7 Repeat length against age at onset, with the scatter. 8 A karyotype drawing with trisomy 21. 9 The imprinted region of chromosome 15. 10 A screening test as 10,000 dots. 11 A ClinVar record redrawn. 12 A time line of research consent, 1947 to 2025.

**Labs.** Home: coins for two parents (lab 57 of 41-experiments.md): 100 families of two carriers, and the bias when families are found through an affected child. Data: gnomAD frequencies (CC0) in the cystic fibrosis gene across populations. Data: one ClinVar variant with conflicting reports. Data: one region of the 1000 Genomes Project. Data: the published haemophilia pedigree of the royal families of Europe. No lab uses the reader's DNA, blood or family.

**Simulations.** `bayesrisk`: check: a woman whose mother carries an X-linked recessive allele, and who has three healthy sons, is a carrier with chance 1/9. `lod`: check: ten informative meioses with no recombinant give 10 log10 2, about 3.01, at recombination fraction 0. `ascertain`: check: in two-child families of carriers with at least one affected child, the affected share is 4/7, not 1/4. `screen`: check: with sensitivity and specificity 0.99 and prevalence 1 in 1,000, the positive predictive value is about 0.09. `carrier`: with the rule of E2; check: 1 affected birth in 2,500 gives q = 0.02 and a carrier share of 0.0392, about 1 in 25.

**Sources.** Tom Strachan and Andrew Read, Human Molecular Genetics (5th edition, 2018). Robert Nussbaum, Roderick McInnes and Huntington Willard, Thompson and Thompson Genetics in Medicine (8th edition, 2016). Peter Harper, Practical Genetic Counselling (7th edition, 2010). Rebecca Skloot, The Immortal Life of Henrietta Lacks (2010). Papers: Gusella and colleagues (1983), Riordan and colleagues (1989), Richards and colleagues (2015), Border and colleagues (2019).

**Lean.** The positive predictive value from sensitivity, specificity and prevalence by Bayes' rule (Th115, used from H4). The carrier chance of 1/9 in the pedigree above, as a small exact sum. For k recombinants in n meioses the LOD score is largest at the recombination fraction k/n when k/n is below one half. Lean checks the arithmetic of risk, not the biology of a family.

**Links.** Needs G2 and F4. Opens G10 and H6. Allele shares are in E2, human variation in E5, archaic mixing in E14, haemoglobin in M1, disease mechanisms and variant grading in H6, medicines and genes in H2, rare variants in G16, heteroplasmy in C8, and ethics in F11. This volume is not medical advice: a genetic result belongs with a genetic counsellor.

### G5 Bioinformatics Algorithms

```yaml
code: G5
title: Bioinformatics Algorithms
slug: bioinformatics-algorithms
shelf: G
level: undergraduate
year: 4
prereqs: [G3]
math3: [math3:D12]
physics3: []
pages: 430
fields: ["Bioinformatics", "Genomics"]
status: planned
```

**Why read it.** A sequencer gives billions of short reads in a day, and each one must be put at its place in a genome of three billion letters. A program that compares each read with each position would take years. Programs such as BWA and Bowtie do it in hours because of a transform of text from 1994 and an index built on it. This volume teaches the algorithms behind daily genomics: why they are correct, how fast they run, and where they fail.

**Milestone.** You can write and prove correct a dynamic program for global and local alignment, build a Burrows-Wheeler index and search it by hand, assemble a small genome from k-mers with a de Bruijn graph, decode a hidden Markov model with the Viterbi algorithm, and read the E-value of a BLAST hit.

**Chapters.** 1 Sequences as data: how sure is each base? Formats, the Phred score (Ewing and Green, 1998) and two bits per letter; F6 has the first steps. 2 Distance between words: how many edits turn one word into another? Edit distance and the proof that it is a metric (Th47). 3 Global alignment: how do we line up two whole genes? Needleman and Wunsch (1970), BLOSUM62 (Henikoff and Henikoff, 1992), and the proof that the table finds the best score (Th44, Th45). 4 Local alignment and gaps: how do we find one shared domain? Smith and Waterman (1981), and affine gaps with three tables (Gotoh, 1982; Th46). 5 Search at scale: how do we search a database in seconds? Seeds in BLAST (Altschul and colleagues, 1990), and E-values that grow with the size of the database. 6 Indexes of text: suffix trees and suffix arrays, built in linear time (Ukkonen, 1995). 7 The Burrows-Wheeler transform: how can a scrambled text be searched? The transform (1994), its inverse (Th48), the FM-index (Ferragina and Manzini, 2000) and backward search (Th49), as in the read mappers of 2009. 8 Long and noisy reads: minimizers and chaining as in minimap2 (Li, 2018). 9 Assembly as a graph: why do repeats break assemblies? Overlap graphs, de Bruijn graphs and Euler paths (Pevzner, Tang and Waterman, 2001; Th50), and the proof that k-mers fix a genome only when no word of length k - 1 repeats (Th51). 10 Hidden Markov models: how do we find genes and protein families? Viterbi and forward (Th53), gene finders and Pfam profiles. 11 Many sequences at once: why is multiple alignment hard? Progressive alignment and its errors; trees are in E3. 12 Variants from reads: how sure is a call? Pileups, genotype likelihoods, and errors near repeats. 13 Hard problems: shortest common superstring and multiple alignment are NP-hard, so heuristics are used. 14 Programs we can trust: how do we know that a tool is right? Simulated reads, the Genome in a Bottle truth sets, and analyses that others can run again.

**Pictures.** 1 Opening plate: a cartoon sequencer pours out strips of paper, and a cartoon figure lays them on a long genome by a printed index. 2 An edit distance table with the path back. 3 Global and local alignment of one pair. 4 Three tables for affine gaps as linked layers. 5 A BLAST hit with its E-value. 6 The suffix tree of a short word. 7 The sorted rotations of "banana$". 8 Backward search as a shrinking range of rows. 9 A de Bruijn graph with one repeat and its two Euler paths. 10 A two-state hidden Markov model and its Viterbi path. 11 Read coverage and a variant call, redrawn.

**Labs.** Home: assemble a printed text from overlapping paper strips cut at random, without and then with a repeated phrase, and see where the repeat breaks the order (lab 83). Data: a public nanopore read set of a harmless organism (data lab G5 of 41-experiments.md): map, measure error, call variants. Data: assemble the 48,502 bases of phage lambda from simulated reads. Data: build a profile from a Pfam family and search UniProt.

**Simulations.** `editdist`: check: "kitten" to "sitting" is 3. `align`: Needleman-Wunsch against a search of all alignments; check: with match +1, mismatch -1 and gap -1, GATTACA and GCATGCU score 0, and the two methods agree on every pair up to length 6. `bwt`: check: "banana$" gives "annb$aa", the inverse gives "banana$" back, and "ana" is found 2 times. `debruijn`: check: ATGCTGGTGA and ATGGTGCTGA have the same eight 3-mers, so no assembler can tell them apart. `viterbi`: a fair and a loaded die; check: the Viterbi path equals the best of all 2^10 paths for 10 rolls. `phred`: check: Q30 is an error chance of 1 in 1,000. `evalue`: check: with the same score, a database twice as large gives twice the E-value.

**Sources.** Richard Durbin, Sean Eddy, Anders Krogh and Graeme Mitchison, Biological Sequence Analysis (1998). Phillip Compeau and Pavel Pevzner, Bioinformatics Algorithms: An Active Learning Approach (3rd edition, 2018). Dan Gusfield, Algorithms on Strings, Trees and Sequences (1997). Veli Mäkinen and colleagues, Genome-Scale Algorithm Design (2015). Papers: Needleman and Wunsch (1970), Smith and Waterman (1981), Altschul and colleagues (1990), Burrows and Wheeler (1994), Pevzner, Tang and Waterman (2001), Li (2018).

**Lean.** Edit distance is a metric (Th47). The alignment table gives the best score, and traceback finds an alignment with it (Th44, Th45); local alignment and affine gaps (Th46). The Burrows-Wheeler transform can be inverted (Th48), and backward search counts the occurrences of a pattern (Th49). Euler circuits (Th50) and unique assembly from k-mers (Th51). Viterbi and forward are correct (Th53). Coverage (Th52) is in G3. These are proofs about algorithms; whether an alignment shows shared descent is a question of biology.

**Links.** Needs G3 and math3:D12. Opens G14 and G19. Sequence as text is in F6, trees from sequences in E3, the confidence of predicted protein structures in M3, statistics of many tests in F14, pangenome graphs in G19, and learning from sequence in G14.

## Graduate

### G6 Transcription and Gene Regulation

```yaml
code: G6
title: Transcription and Gene Regulation
slug: transcription-and-gene-regulation
shelf: G
level: graduate
prereqs: [C2]
math3: []
physics3: []
pages: 430
fields: ["Molecular Biology", "Genetics", "Systems Biology"]
status: planned
state: 2026-12
```

**Why read it.** A change of one base in an enhancer about a million bases from the gene *Shh* gives people and mice extra fingers or toes (Lettice and colleagues, 2003), and the protein itself does not change. Most variants that genome studies link to disease lie outside genes, in DNA that controls when and where genes are read. This volume teaches how cells decide which genes to transcribe, how much, and how we measure and model that decision.

**Milestone.** You can explain the steps from a bound activator to a polymerase in elongation, model a promoter with a Hill function and a two-state burst model, design a test that shows an enhancer controls a gene, and judge a claim about loops, condensates or a sequence model against its evidence.

**Chapters.** 1 Polymerases: why do eukaryotes have three? Sigma factors, and the structure of polymerase II (Cramer, Bushnell and Kornberg, 2001). 2 Start, pause and stop: where is the control? The preinitiation complex, Mediator, promoter-proximal pausing and termination. 3 Transcription factors: how does a protein find its site? Weight matrices, and why most matching sites are not bound. 4 Enhancers: how does DNA far away act? The SV40 enhancer (Banerji, Rusconi and Schaffner, 1981), the limb enhancer of *Shh*, and the *BCL11A* enhancer that the first CRISPR medicine disrupts (G11). 5 Contact: does an enhancer touch its promoter? Cohesin loops stopped by CTCF, and how rare they are; G13 has the genome in three dimensions. 6 Bursts and noise: why do identical cells differ? (Elowitz and colleagues, 2002). 7 Circuits: what do small networks compute? Cooperative binding, feed-forward loops, the toggle switch (Gardner, Cantor and Collins, 2000) and the memory of winter in plants (P5); T4 builds circuits in depth. 8 Signals to genes: nuclear receptors, pulses of NF-κB, and oxygen sensing through HIF. 9 Condensates: do droplets control genes, and what tests must a claim pass? 10 Measurement: ChIP-seq, CUT&RUN, ATAC-seq, parallel reporter assays and CRISPR screens of enhancers. 11 Prediction: can we predict what a change does? Perturb-seq, sequence models, and the baselines a model must beat (G14). 12 Regulation in disease and evolution: how do non-coding variants act? Fine mapping, *BCL11A*, and enhancer change in evolution (D3).

**Pictures.** 1 Opening plate: a cartoon cell with a hand on a mixing desk of genes. 2 Polymerase II with its clamp and DNA, from the PDB. 3 A weight matrix as a sequence logo. 4 The *Shh* enhancer and its gene on a one-megabase map. 5 Loop extrusion as a series of frames. 6 Burst traces of single cells and their histogram. 7 A toggle switch as a phase plane with two stable states. 8 A perturb-seq matrix.

**Labs.** Data: CTCF peaks from ENCODE against motif matches from JASPAR: how many motifs are bound? Data: a public contact map with its CTCF sites. Data: a public perturb-seq set: predict first with the mean of all cells, then with a model that must beat it. Reading: Banerji, Rusconi and Schaffner (1981).

**Simulations.** `hill`: promoter output; check: the inputs for 90 and 10 percent response differ by 81^(1/n), so 81 for n = 1 and 3 for n = 4. `telegraph`: a two-state promoter; check: a promoter that never turns off gives a Poisson count with Fano factor 1. `pwm`: motif scan; check: an exact 10-base motif comes about once in 4^10 = 1,048,576 random bases on one strand. `toggle`: two genes that repress each other; check: with Hill coefficient 1 and equal genes there is one steady state only. `extrude`: loop extrusion with barriers, compared with a contact map.

**Recent research.** Live imaging showed that one loop in mouse stem cells is fully formed only 3 to 6.5 percent of the time, for about 10 to 30 minutes (Gabriele and colleagues, 2022), and fine contact maps find small enhancer contacts that remain without loop extrusion (Goel and colleagues, 2023); what contact does is open. Perturb-seq reached all expressed genes in 22 million primary human T cells (Zhu and colleagues, 2026). AlphaGenome reads a million bases and equalled or beat other models in 25 of 26 tests of variant effects (Avsec and colleagues, 2026), while in 2025 none of seven deep models beat simple linear baselines for perturbation effects (Ahlmann-Eltze, Huber and Anders). Condensates at super-enhancers (Sabari and colleagues, 2018) are disputed as a cause; McSwiggen and colleagues (2019) set out the tests.

**Sources.** Mark Ptashne and Alexander Gann, Genes and Signals (2002). Michael Carey, Craig Peterson and Stephen Smale, Transcriptional Regulation in Eukaryotes (2nd edition, 2009). Uri Alon, An Introduction to Systems Biology (2nd edition, 2019). The papers above.

**Lean.** The Hill function rises strictly and EC90/EC10 = 81^(1/n) (Th57). Positive feedback with a Hill term has two stable states in a stated range of parameters (Th63). Proofs hold for the model; whether a promoter follows it is measured.

**Links.** Needs C2. Opens G13, G14 and T4. Operons are first in G2 and B3, chromatin in G7, the genome in three dimensions in G13, sequence models in G14, enhancer evolution in D3, noise in T5 and T7, and condensates in M13.

### G7 Chromatin and Epigenetics

```yaml
code: G7
title: Chromatin and Epigenetics
slug: chromatin-and-epigenetics
shelf: G
level: graduate
prereqs: [C2, G3]
math3: []
physics3: []
pages: 420
fields: ["Molecular Biology", "Genetics", "Developmental Biology"]
status: planned
state: 2026-12
```

**Why read it.** Almost every calico cat is female. In each cell of a female cat one X chromosome is shut down early in the embryo, by chance, and the daughter cells keep the choice, so the coat becomes a map of that choice (Lyon, 1961). Cells with one genome keep different states of their genes through many divisions. This volume teaches how chromatin holds such states, how we measure them, and which claims of inheritance by "epigenetics" the evidence supports.

**Milestone.** You can explain how a nucleosome, a histone mark or a methylated CpG can be copied through a division, read a bisulfite or nanopore methylation track, design a test that shows a mark causes a change in gene activity and does not only follow it, and judge a claim of inheritance across generations.

**Chapters.** 1 The nucleosome: how do two metres of DNA fit in a nucleus? The particle (Kornberg, 1974) and its structure (Luger and colleagues, 1997). 2 Histone marks: are they a code? Writers, readers and erasers, acetylation (Allfrey, 1964), and the debate on what a mark means. 3 DNA methylation: how is a pattern copied? Maintenance, new methylation, TET enzymes, and why 6mA in animals and plants was mostly a signal from bacteria (Kong and colleagues, 2022). 4 Heterochromatin: why are some eye cells of a fly white and others red? Position effect variegation (Muller, 1930) and HP1. 5 Memory of identity: Polycomb and trithorax, and the memory of winter in plants (P5). 6 X inactivation: how does a cell count its X chromosomes? Lyon's rule, *Xist*, and the calico coat. 7 Imprinting: why does a mouse embryo need a mother and a father? Nuclear transfer of 1984, *Igf2* and *H19*, and parental conflict; G4 has the disorders. 8 Reprogramming: can a cell forget? Gurdon (1962) and Takahashi and Yamanaka (2006); D2 has pluripotency. 9 Inheritance across generations: what is proven? Paramutation in maize, toadflax (P5), small RNAs in worms, the *agouti* mouse, and why claims in people are weak (Heard and Martienssen, 2014). 10 Measurement: bisulfite and nanopore methylation, ChIP-seq, CUT&Tag and ATAC-seq, with their controls. 11 Cause or mark: does a mark cause the change? Epigenome editing with dead Cas9, and mutants of histone residues. 12 Age and disease: methylation clocks (D5), mutant histones in tumours of children, and the silencing of transposons (G17).

**Pictures.** 1 Opening plate: a calico cat beside a field of cells, half with one X switched off. 2 The nucleosome from PDB 1AOI, with the tails drawn out. 3 CpG methylation copied at the fork. 4 Variegated fly eyes. 5 The *Igf2*-*H19* region from mother and father. 6 Marks along an active and a silent gene. 7 A bisulfite read against its reference. 8 Inheritance claims as a table of species and evidence.

**Labs.** Home: photograph the coat of a calico or tortoiseshell cat that you know, map the patches, and compare two cats; a male calico is rare and usually XXY. Data: marks and methylation at an active and a silent gene in Roadmap and ENCODE tracks. Data: methylation calls from a public nanopore read set of a human cell line. Reading: Lyon (1961), one page.

**Simulations.** `maintenance`: methylation copied with fidelity f and no new marking; check: the share after n divisions is f^n, so 0.95 gives about 0.599 after 10. `marks`: nucleosomes with recruitment and random change (after Dodd and colleagues, 2007); check: with recruitment off and equal rates, each nucleosome is marked half the time. `xpatch`: random X choice in N founder cells; check: the standard deviation of the share is 1/(2√N), so 0.125 for 16 founders. `imprint`: a gene read only from the father's copy; check: a carrier father has half affected children, a carrier mother none.

**Recent research.** Lactate gives a histone mark, lactylation (Zhang and colleagues, 2019); whether it causes changes in gene activity is open. HP1 forms liquid-like drops (Larson and colleagues; Strom and colleagues, 2017), and McSwiggen and colleagues (2019) set the tests such claims must pass. The 6mA story shows how contamination can make a mark. Methylation clocks work across mammals (Lu and colleagues, 2023) and predict age without showing cause. Epigenome editing now allows direct tests of cause; one approach that silences hepatitis B virus DNA is in an early trial [company data].

**Sources.** David Allis, Marie-Laure Caparros, Thomas Jenuwein and Danny Reinberg (editors), Epigenetics (2nd edition, 2015). Eva Jablonka and Marion Lamb, Evolution in Four Dimensions (2nd edition, 2014), read with its critics. Heard and Martienssen, Cell 157, 95 (2014). The papers above.

**Lean.** No theorem of the list fits well. A short proof that a mark kept with fidelity below 1 and no new marking falls as f^n is possible but adds little; the volume rests on measurement.

**Links.** Needs C2 and G3. Opens G12, G13 and G17. Methylation clocks are in D5, pluripotency and reprogramming in D2, the memory of winter in P5, imprinting disorders in G4, the three-dimensional genome in G13, mobile DNA in G17, small RNAs in G8 and G18, and the meaning of "function" in F10.

### G8 RNA Biology

```yaml
code: G8
title: RNA Biology
slug: rna-biology
shelf: G
level: graduate
prereqs: [C2]
math3: []
physics3: []
pages: 400
fields: ["Molecular Biology", "Biochemistry"]
status: planned
state: 2026-12
```

**Why read it.** In 1982 Thomas Cech found an intron that cut itself out of RNA with no protein, and in 2000 the structure of the ribosome showed that the site that joins amino acids is made of RNA. RNA is a messenger, a catalyst, a guide and a switch. It is also a medicine: an antisense drug for spinal muscular atrophy since 2016, small interfering RNA since 2018, and the mRNA vaccines. This volume teaches how RNA folds, works and is controlled.

**Milestone.** You can predict a simple RNA secondary structure by dynamic programming and support it with covariation in an alignment, follow an mRNA from cap to decay, explain how microRNAs and siRNAs find their targets, and compare antisense, siRNA, mRNA and RNA editing medicines by mechanism and delivery.

**Chapters.** 1 The molecule: what does the 2' hydroxyl change? G-U pairs, stems, loops and RNA in three dimensions. 2 RNA as enzyme: can RNA work without protein? The self-splicing intron (Cech, 1982), RNase P (Altman, 1983) and the ribosome as a ribozyme (Nissen and colleagues, 2000); E10 has the RNA world. 3 Riboswitches: can an mRNA sense a small molecule? (Winkler, Nahvi and Breaker, 2002). 4 Splicing: how is an intron found? The spliceosome, alternative splicing, and the 38,016 possible forms of the fly gene *Dscam* (Schmucker and colleagues, 2000). 5 Ends, export and place: why does a message go to one corner of a cell? Cap, tail, export, and local translation in axons and synapses, honoured by the Kavli Prize of 2026. 6 Decay: how long does an mRNA live? Half-lives and nonsense-mediated decay. 7 Small RNAs: how does a short RNA silence a gene? RNA interference (Fire and Mello, 1998), microRNAs (Lee, Feinbaum and Ambros, 1993) and piRNAs. 8 Long non-coding RNAs: how many have a function? *Xist* and a few others have firm genetic evidence; many do not. 9 Modified bases: why did modified uridine make mRNA vaccines possible? (Karikó and colleagues, 2005); G18 has modifications in depth. 10 Predicting structure: maximum pairing (Nussinov, 1978), free energy (Zuker), covariation, and why RNA is still hard. 11 RNA viruses: how do RNA genomes copy with errors? B2 has the classes. 12 RNA medicines: how do they reach the cell? Nusinersen (2016), patisiran (2018), mRNA and RNA editing, and why the liver is the easiest target.

**Pictures.** 1 Opening plate: a cartoon RNA strand that folds itself into scissors, a switch and a messenger. 2 A tRNA from PDB 1EHZ. 3 The peptidyl transferase centre from PDB 1FFK, RNA and protein in two colours. 4 A riboswitch in its two states. 5 The splicing cycle in frames. 6 The *Dscam* exon clusters. 7 The microRNA path. 8 An arc diagram with covarying pairs. 9 Four RNA medicines side by side.

**Labs.** Data: find a helix by covarying pairs in an Rfam alignment and compare with the prediction. Data: splice junction counts from public RNA-seq reads. Data: a published table of mRNA half-lives. Reading: Kruger and colleagues (1982), with the controls that ruled out protein.

**Simulations.** `fold`: maximum pairing with loops of at least three bases; check: GGGGAAAACCCC gives 4 pairs, and the result equals a search of all nested structures up to 14 bases. `splice`: forms from exon clusters; check: 12 × 48 × 33 × 2 = 38,016 for *Dscam*. `decay`: synthesis and first-order decay; check: a doubled half-life doubles the steady level, and 1/8 remains three half-lives after synthesis stops. `seed`: microRNA seed match; check: a given seven-base word comes about once in 4^7 = 16,384 random bases.

**Recent research.** The Nobel Prizes of 2023 (Karikó and Weissman) and 2024 (Ambros and Ruvkun) went to RNA. Personal neoantigen mRNA vaccines primed long-lived CD8 T cells in pancreatic cancer (Sethna and colleagues, 2025). An RNA editing medicine reports corrected alpha-1 antitrypsin at up to about 60 percent of the total [company data in a review]. Delivery beyond the liver, the function of most long non-coding RNAs and structure prediction remain open. The 2021 claim of sugar-carrying RNA on the cell surface (glycoRNA) received a correction in 2025, so the link needs care.

**Sources.** Raymond Gesteland, Thomas Cech and John Atkins (editors), The RNA World (3rd edition, 2006). David Elliott and Michael Ladomery, Molecular Biology of RNA (2nd edition, 2016). Durbin and colleagues (1998), chapters on RNA structure. The papers above.

**Lean.** No theorem of the list fits. A new candidate is proposed: the Nussinov recursion gives the largest number of nested pairs. The proof concerns the model; real folding depends on energies.

**Links.** Needs C2. Opens G18 and G20. The ribosome and the code are first in G2, translation in depth in G20, modifications and non-coding RNA in G18, the RNA world in E10, virus genome classes in B2, CRISPR RNA in B10 and G11, and RNA medicines in the clinic in H19.

### G9 DNA Replication, Repair and Recombination

```yaml
code: G9
title: DNA Replication, Repair and Recombination
slug: dna-replication-repair-and-recombination
shelf: G
level: graduate
prereqs: [C2]
math3: []
physics3: []
pages: 400
fields: ["Molecular Biology", "Biochemistry", "Genetics"]
status: planned
state: 2026-12
```

**Why read it.** Each human cell copies about six billion bases at each division and makes, after all its checks, fewer than one error in a billion bases. Each day the same DNA also suffers many thousands of damaged bases from water, oxygen and light (Lindahl, 1993). People who lack one repair path, as in xeroderma pigmentosum, get skin cancers early in life. This volume teaches how cells copy DNA, how they repair it, and how they use breaks and exchange to make new combinations.

**Milestone.** You can explain how a replisome copies both strands and why the error rate is so low, compute the time a genome takes to copy from its origins and fork speed, choose the repair path for a given damage, draw the double-strand break repair model with its two outcomes, and explain why PARP inhibitors kill cells that lack BRCA genes.

**Chapters.** 1 The replisome: how are two strands copied at one fork? Helicase, primase, the clamp, and Okazaki fragments. 2 Fidelity: how is the error so low? Base selection, proofreading, mismatch repair, and kinetic proofreading (Hopfield, 1974; Th59). 3 Origins and licensing: why is each base copied once only? One origin in *E. coli*, thousands in our cells, licensing before S phase, and the base skew that marks an origin. 4 Ends: why do linear chromosomes shorten? Telomerase (Greider and Blackburn, 1985), and the limits of the story that telomeres set lifespan. 5 Damage: loss of bases, deamination, oxidation, light and chemicals. 6 Excision repair: how is a damaged base cut out? Base excision, nucleotide excision and mismatch repair (Nobel Prize in Chemistry 2015, Lindahl, Sancar and Modrich), and the diseases when a path fails. 7 Double-strand breaks: join or copy, and how the cell cycle sets the choice. 8 Recombination: how does a strand find its partner? RecA and Rad51, the Holliday junction (1964) and the double-strand break repair model (Szostak and colleagues, 1983); D10 has meiotic crossovers. 9 Tolerance: how does a fork pass damage? Lesion bypass polymerases and the SOS response. 10 Checkpoints: ATM, ATR and p53; C10 has genome stability in division. 11 Repair as a target: why do PARP inhibitors kill cells without BRCA? (Bryant and colleagues; Farmer and colleagues, 2005). 12 Mutation as outcome: rates per generation (G1), signatures (H13), and mutations in normal tissues. 13 Moving DNA on purpose: site-specific recombination and transposition (G17), and how editing uses repair (G11).

**Pictures.** 1 Opening plate: a cartoon fork as a small factory, one worker on each strand and a third who checks. 2 The lagging strand loop. 3 Errors at three stages as a staircase on a log scale. 4 The cumulative GC skew of *E. coli*, lowest at the origin. 5 Telomerase with its RNA template. 6 Common damage on one helix. 7 Three excision paths side by side. 8 The double-strand break repair model with two outcomes. 9 Synthetic lethality as a two-by-two square.

**Labs.** Data: the cumulative GC skew of the public *E. coli* K-12 genome: find origin and terminus. Data: a published ultraviolet survival curve fitted with a hit model. Data: new mutations in published family genomes against the age of the father. Reading: Holliday (1964) and Szostak and colleagues (1983).

**Simulations.** `fork`: replication from origins; check: 4.64 million bases copied by two forks at 1,000 bases per second take 2,320 seconds, about 39 minutes. `proofread`: kinetic proofreading; check: with discrimination 0.01 per step and one discard step, the error stays above 0.0001 and comes near it in the slow limit. `hits`: damage as a Poisson process; check: with a mean of one lethal hit, e^-1, about 37 percent, survive. `holliday`: two junctions each cut in one of two planes at random; check: half of the products are crossovers. `skew`: check: on a made-up genome with one origin, the minimum lies at the origin.

**Recent research.** A small RNA polymerase ribozyme can make both itself and its complementary strand (Gianni and colleagues, 2026), and a related ribozyme copies with more fidelity by a repair step that uses pyrophosphate (Kent and colleagues, 2026); E10 places this in the origin of life. A bridge RNA guides a recombinase that inserts, inverts or removes DNA (Durrant and colleagues, 2024); high-yield insertion of a whole gene at a chosen place in human cells is still open (G21). A region of the mammalian X chromosome with little recombination keeps the species tree best (Foley and colleagues, 2025). The survey for this plan found few other new results, so the writer searches again.

**Sources.** Arthur Kornberg and Tania Baker, DNA Replication (2nd edition, 1992). Errol Friedberg and colleagues, DNA Repair and Mutagenesis (2nd edition, 2006). Lindahl, Nature 362, 709 (1993). The papers above.

**Lean.** Kinetic proofreading: n discard steps give an error above f^(n+1), and the bound is sharp in the slow limit (Th59). The time to copy from evenly spaced origins is simple arithmetic. Lean checks the model, not the enzyme.

**Links.** Needs C2. Opens C10, D10, G21 and T8. Meiotic breaks, crossovers and PRDM9 are in D10, genome stability in division in C10, mutation signatures in H13, transposons in G17, editing in G11 and G21, the fluctuation test in B3, and the RNA world in E10.

### G10 Quantitative and Statistical Genetics

```yaml
code: G10
title: Quantitative and Statistical Genetics
slug: quantitative-and-statistical-genetics
shelf: G
level: graduate
prereqs: [G4, E2, F14]
math3: []
physics3: []
pages: 450
fields: ["Genetics", "Genomics", "Evolutionary Biology"]
status: planned
state: 2026-12
```

**Why read it.** A study of 5.4 million people found 12,111 independent variants that affect height, and together they explain about 40 percent of its variance in people of European ancestry but only 10 to 20 percent in others (Yengo and colleagues, 2022). Most traits that matter, from yield in maize to the risk of heart disease, depend on many genes and on the environment. This volume teaches the models that link them, the methods that find the genes, and the limits of what the numbers mean.

**Milestone.** You can split the variance of a trait into additive, dominance and environmental parts, predict a response to selection, run and read a genome-wide association study with control for structure, and explain what heritability and a polygenic score do and do not tell about a person or a group.

**Chapters.** 1 Two traditions: how did Mendel and the biometricians meet? Galton's regression and Fisher (1918). 2 Parts of variance: additive and dominance effects at one gene (Th24), epistasis, and genes with environment. 3 Relatives: why do relatives look alike? Covariances (Th25), and twin designs with their assumptions. 4 Heritability: what does the word mean? A ratio for one population in one environment, not a share of a person, and silent on differences between groups (Lewontin's seeds in two pots, 1970). 5 Selection: how fast can a trait change? The breeder's equation (Th23), the Illinois oil lines in maize since 1896, and the selection gradient (Lande and Arnold, 1983; Th26). 6 Inbreeding and heterosis: why do inbred lines lose vigour and hybrids gain it? P7 has hybrid seed. 7 Mapping in crosses: interval mapping (Lander and Botstein, 1989). 8 Association: how does a GWAS work? The linear model, linkage disequilibrium (E2), the threshold of 5 × 10^-8, and mixed models. 9 Structure: how can ancestry fake a signal? The claim of selection on height in Europe that was mostly structure (Berg and colleagues; Sohail and colleagues, 2019). 10 Missing heritability: where did it go? LD score regression and whole genomes. 11 Candidate genes: why did they fail? (Border and colleagues, 2019). 12 Polygenic scores: what does a score predict, across ancestries, and for an embryo? 13 Genomic selection in cattle and crops (Meuwissen, Hayes and Goddard, 2001). 14 Genes as instruments: Mendelian randomization and its assumptions (F20). 15 Selection in the past: what do ancient genomes show, and with what cautions? E16 has adaptation.

**Pictures.** 1 Opening plate: cartoon figures sorted by height into a bell curve, each with a few coloured beads for alleles. 2 Galton's regression, redrawn. 3 Additive and dominance values at one gene. 4 Seeds in two pots. 5 The Illinois oil lines over a century. 6 A QTL profile. 7 A quantile-quantile plot before and after control for structure. 8 Polygenic score accuracy by ancestry.

**Labs.** Home: weigh 100 beans of one commercial variety, sow the 10 heaviest and the 10 lightest, and weigh their seeds; a near pure line gives little response, as Johannsen found. Data: principal components of the 1000 Genomes genotypes. Data: open summary statistics from the GWAS Catalog: a Manhattan plot and one region. Data: fit the response in the published Illinois oil lines.

**Simulations.** `onelocus`: check: with complete dominance (a = d = 1) and allele frequency 0.5, the additive variance is 0.5 and the dominance variance 0.25. `relatives`: check: offspring on one parent has slope h²/2, and a child of first cousins has inbreeding coefficient 1/16. `breeder`: check: h² = 0.3 and S = 10 give R = 3, within sampling error. `gwas`: check: under the null, 5 percent of tests have p below 0.05, and 0.05 over a million independent tests gives 5 × 10^-8. `twins`: Falconer's estimate; check: correlations 0.8 and 0.5 give 2(0.8 - 0.5) = 0.6.

**Recent research.** With 347,630 whole genomes and 34 traits, common variants capture 68 percent and rare variants 20 percent of pedigree heritability, about 88 percent in sum, in people of European ancestry only (Wainschtein and colleagues, 2026; a correction of 8 December 2026 left these numbers). Scores that work in all populations are open. Genomes of 15,836 ancient and modern West Eurasians point to many hundreds of alleles under directional selection in the last 10,000 years, and the authors warn that scores from industrial societies have an unclear meaning in the past (Akbari and colleagues, 2026). A BMJ editorial of December 2026 calls embryo screening for complex traits scientifically and ethically dubious (Badini and colleagues).

**Sources.** Douglas Falconer and Trudy Mackay, Introduction to Quantitative Genetics (4th edition, 1996). Michael Lynch and Bruce Walsh, Genetics and Analysis of Quantitative Traits (1998). Bruce Walsh and Michael Lynch, Evolution and Selection of Quantitative Traits (2018). The papers above.

**Lean.** The breeder's equation under linear regression (Th23, home G10). Orthogonal additive and dominance parts at one gene (Th24). Parent and offspring covariance is half the additive variance (Th25). Lande's gradient form (Th26). Hardy-Weinberg (Th1) is used from E2. Proofs hold for the models; heritability is measured in a population and an environment.

**Links.** Needs G4, E2 and F14. Opens G15, G16, P7 and E16. Population genetics is in E2, false discovery in F14, Mendelian randomization in F20, genomic selection in crops in P7, complex traits in G15, rare variants in G16, adaptation in E16, and the misuse of heritability in F9.

### G11 Genome Editing

```yaml
code: G11
title: Genome Editing
slug: genome-editing
shelf: G
level: graduate
prereqs: [F7, F11, G3]
math3: []
physics3: []
pages: 380
fields: ["Molecular Biology", "Bioengineering", "Genetics"]
status: planned
state: 2026-12
```

**Why read it.** In 2012 Jinek, Charpentier, Doudna and colleagues showed that a bacterial immune protein, Cas9, cuts DNA at a place set by a short RNA. By the end of 2023 the first medicine based on it, Casgevy, was approved for sickle cell disease; in 2018 the same tool had edited human embryos that were then born, against all rules. This volume teaches how editing works, what it does by mistake, how it reaches the body, and how societies decide where it may be used.

**Milestone.** You can explain how Cas9, base editors and prime editors make a change and what each cannot do, estimate how many near matches a guide has in a genome, read the efficacy and safety data of an editing trial, and state the main rules on heritable human editing and their reasons.

**Chapters.** 1 Before CRISPR: how were genes changed at a chosen place? Gene targeting in mouse stem cells (Nobel Prize 2007), zinc fingers and TALENs. 2 From immunity to tool: CRISPR in bacteria (B10), Jinek and colleagues (2012), human cells (2013), the Nobel Prize in Chemistry of 2020, and the patent fight. 3 How Cas9 finds its site: what does the PAM do? Search, the RNA-DNA hybrid, the cut, and Cas12a. 4 After the cut: repair paths from G9, small insertions and deletions, and large unwanted changes. 5 Base editing: can one base change without a break? (Komor and colleagues, 2016), and nearby bystander edits. 6 Prime editing: can a short new sequence be written? (Anzalone and colleagues, 2019), and its limits. 7 Control without a sequence change: CRISPR interference, activation and epigenome editing (G7). 8 Errors: where else does an editor act? Off-target sites in general terms, and mosaic cells. 9 Delivery: cells edited outside the body against inside it, lipid particles that go to the liver, and immune responses. 10 Medicines: Casgevy (Frangoul and colleagues, 2024), the first editing inside the body (Gillmore and colleagues, 2021), and a base editor made for one baby (Musunuru and colleagues, 2025); H19 has the clinic. 11 Screens: genome-wide knockout screens as a way to find gene function. 12 Crops and animals: edited crops (P11), pigs for organ transplant, and laws that do or do not treat a small edit as a new organism. 13 Gene drives as a concept: why could an edit spread through a wild population, and who decides? Idea, debate and rules only; X8 has the volume. 14 Heritable editing: why did the 2018 births shock the world? He Jiankui, the reports of 2017 and 2020, and the WHO framework of 2021; F11 holds the ethics. 15 When claims fail: what do NgAgo (retracted 2017) and a retracted mouse study of 2026 teach about proof?

**Pictures.** 1 Opening plate: cartoon scissors held by an RNA guide, reading a long strip of letters for one word. 2 Cas9 with guide and target from PDB 4UN3, the PAM marked. 3 The outcomes of a cut as branches. 4 Base and prime editing side by side. 5 Near matches of a guide counted by mismatches. 6 The path of edited cells from patient back to patient. 7 A time line of editing medicines and rules, 2012 to 2026. 8 A world map of rules on heritable editing, with a date.

**Labs.** All labs are data or reading labs. Data: count PAM sites in a public gene of *Arabidopsis thaliana* and rank 20-base words by how unique they are in its genome. Data: editing trials at ClinicalTrials.gov by phase and status. Data: published counts of editing outcomes. Reading: the report on heritable human genome editing (2020) and the WHO framework (2021).

**Simulations.** `pam`: NGG sites; check: a chance of 2/16 per position on the two strands, about one site every 8 bases. `nearmatch`: check: 32,551 words lie within three mismatches of a 20-base guide, so a random genome of 3 billion bases on both strands holds about 178 near matches, and an exact match about 0.005 times. `alleles`: check: each copy edited with chance 0.8 on its own gives 64 percent of cells with both copies edited. `bystander`: check: with three editable bases each changed with chance 0.5, 12.5 percent of products change the target base alone.

**Recent research.** Lonvo-z, one infusion for hereditary angioedema, cut attacks by 87 percent against placebo in 80 patients (Cohn and colleagues, 2026); the FDA decision is due in March 2027, and no CRISPR medicine given inside the body was approved as of December 2026. A baby with CPS1 deficiency received a base editor made for him (Musunuru and colleagues, 2025), and the paper asks for longer follow-up. A 2026 review reports 45 of 45 evaluable sickle cell patients free of severe crises for at least 12 months after Casgevy [secondary]. Nature retracted a mouse study of base editing of *Chd3* on 15 December 2026, and some editing and cell therapy trials reported deaths in 2026 [secondary]. G21 has the newer tools.

**Sources.** Jennifer Doudna and Samuel Sternberg, A Crack in Creation (2017). Kevin Davies, Editing Humanity (2020). Henry Greely, CRISPR People (2021). National Academies, Human Genome Editing: Science, Ethics, and Governance (2017). International Commission, Heritable Human Genome Editing (2020). WHO, Human Genome Editing: A Framework for Governance (2021). The papers above.

**Lean.** No theorem of the list fits. The count of words within k mismatches, the sum over i of C(20, i)·3^i, is a small exact candidate. Proofs say nothing about safety; that is measured in cells and people.

**Links.** Needs F7, F11 and G3. Opens G21, P11 and H19. CRISPR as immunity is in B10, repair in G9, epigenome editing in G7, the school level in S19, gene and cell therapy in H19, crop editing in P11, gene drives in X8, the governance of biosecurity in X6, and the ethics of heritable editing in F11 and D10.

## Research

### G12 Single-Cell and Spatial Genomics

```yaml
code: G12
title: Single-Cell and Spatial Genomics
slug: single-cell-and-spatial-genomics
shelf: G
level: research
prereqs: [G7, F15]
math3: []
physics3: []
pages: 390
fields: ["Genomics", "Bioinformatics", "Cell Biology"]
status: planned
state: 2026-12
```

**Why read it.** A sample of tissue is a crowd, and its average describes no real cell. We can now count the RNA of single cells, and count it in place, but each count is a small sample with many zeros. This volume teaches what these counts can tell you, and how to test a claim made from them.

**Milestone.** From an open atlas you repeat one published difference between two groups of donors, once with each cell as a sample and once with one sum per donor, and explain in one page which answer you trust.

**Chapters.** 1 The average hides the cell: why did tissue samples miss rare cells? One mouse blastomere was read in 2009, and droplets with barcodes read thousands of cells in 2015. 2 What a zero means: is the gene off, or was the RNA not caught? Molecular identifiers and capture rates make most zeros a result of sampling. 3 Size and noise: why scale counts before you compare cells? Size factors and the negative binomial. 4 Clusters: how many kinds of cell are there? A neighbour graph and a resolution that you choose set the number; the idea of a cell type is in D11. 5 Faults: what makes false cells and false groups? Two cells in one droplet, free RNA and batches; correction can also erase real biology. 6 More than RNA: what else can one cell give? Open chromatin, surface proteins read with tagged antibodies, and several layers from one nucleus. 7 Where the cell was: how do you keep the map? Barcoded spots, beads and single molecules in images trade the number of genes against detail in space. 8 Donors, not cells: why are 10,000 cells from 2 people only 2 samples? Sums per donor, and false discovery across genes. 9 Atlases: what does a map of every cell give? Reference and context, but not cause. 10 One broken gene in each cell: what does Perturb-seq measure? The guide and the transcriptome are read together, from 2016 to primary human T cells. 11 Predict a change: can a model beat a linear baseline? Not yet, in the fair tests; the virtual cell is in X2.

**Pictures.** 1 Opening plate: one tissue as an average bar and as 3,000 cells. 2 Strip of four: a cell and a barcoded bead meet in a droplet, and the RNA is caught, copied and pooled. 3 Counts of one gene beside a Poisson curve with the same mean. 4 One data set clustered at three resolutions. 5 Two batches before and after integration, with one true group lost. 6 A brain section with single RNA molecules as dots, and a similar section as spots of 55 µm. 7 A 2D map of cells, with a note that its distances are not real distances.

**Labs.** Data labs: blood cells from CELLxGENE (CC BY 4.0), scaled and clustered at three resolutions; one gene set tested per cell and per donor; a spatial set mapped back to tissue; a public Perturb-seq set from GEO, with a linear baseline before any deep model. Human tissue stays a data lab, no lab uses the cells of the reader, and you do not try to name a donor.

**Simulations.** `capture-zeros`: each of n molecules is caught with probability p; check: the fraction of zeros is (1 - p)^n, 0.0059 for n = 100 and p = 0.05. `droplet-load`: cells enter droplets as a Poisson count with mean λ; check: among filled droplets the fraction with two or more cells is (1 - e^(-λ) - λe^(-λ))/(1 - e^(-λ)), about 0.049 at λ = 0.1. `per-cell-test`: donors differ at random and groups do not; check: the donor test rejects in about 5 percent of runs, and the per-cell test rejects more often whenever donors differ.

**Recent research.** A taxonomy of the mouse brain has 5,322 clusters (Yao 2023). Stereo-seq mapped organs as they form in the mouse embryo (Chen 2022). Perturb-seq reached 22 million primary CD4 T cells from four donors (Zhu 2026). No deep model beat simple linear baselines at predicting perturbations (Ahlmann-Eltze, Huber and Anders 2025). Open: which clusters are stable across methods, and whether a model can predict a change that it did not see.

**Sources.** Heumos and others, Best practices for single-cell analysis across modalities, Nature Reviews Genetics 24 (2023). Moses and Pachter, Museum of spatial transcriptomics, Nature Methods 19 (2022). Chari and Pachter, The specious art of single-cell genomics, PLoS Computational Biology 19 (2023).

**Lean.** The zero fraction and the doublet fraction are short exact lemmas. Positive predictive value of a marker (Th115, Th116) applies when a few markers name a cell. Processing cannot add information (Th113), so no scaling recovers a molecule that was not caught. Lean cannot decide what a cell type is.

**Links.** Needs G7 and F15. F4 has pseudoreplication and F14 false discovery. D11 has cell types and lineages, N4 the cells of the brain, H13 tumours, H22 tissue maps in pathology, and X2 the virtual cell.

### G13 The Genome in Three Dimensions

```yaml
code: G13
title: The Genome in Three Dimensions
slug: the-genome-in-three-dimensions
shelf: G
level: research
prereqs: [G6, G7]
math3: []
physics3: []
pages: 360
fields: ["Genomics", "Molecular Biology", "Biophysics"]
status: planned
state: 2026-12
```

**Why read it.** Two metres of DNA fit in a human nucleus 10 µm wide, and a gene can obey a switch one million bases away. Maps of contacts show squares and checkerboards, but each map is an average of millions of cells. This volume teaches how the maps are made, which motors fold the fibre, and how much the fold matters for genes.

**Milestone.** You take an open Hi-C map before and after the loss of cohesin, count loops and domains, fit a one-dimensional extrusion model to the map, and explain why few genes changed.

**Chapters.** 1 Two metres in a nucleus: is the fibre folded at random? No: painted nuclei show each chromosome in its own territory. 2 Counting contacts: how does a join between two cut ends become a map? Capture of conformation (2002), Hi-C (2009) and Micro-C give contact frequencies over many cells. 3 Two neighbourhoods: why do active and silent parts separate? A and B compartments, the lamina and the nucleolus. 4 Squares on the map: what are domains and loops? Domains (2012), and loops between CTCF sites that point at each other (2014). 5 A motor that makes loops: how could a ring fold DNA? Single condensin (2018) and human cohesin (2019) extrude DNA, and loop domains vanish when cohesin goes (Rao 2017). 6 Rare and brief: how long does a loop last? In mouse stem cells a domain is fully looped 3 to 6.5 percent of the time, for 10 to 30 minutes. 7 Enhancer meets promoter: does contact turn a gene on? The limb enhancer of *Shh* acts from one million bases away, yet most genes hardly change when loops go. 8 When borders break: what happens if a domain wall moves? Deletions at *EPHA4* rewire limb genes, and a lost border activates a gene in gliomas. 9 Droplets in the nucleus: is transcription done in condensates? The evidence and its critics; condensates in general are in M13. 10 Fold for division: how does condensin build a mitotic chromosome? Loops around an axis. 11 Other genomes: do bacteria, flies and plants fold the same way? SMC rings in bacteria, insulators in flies, and the inactive X. 12 One cell at a time: what shape does one chromosome have? Single-cell Hi-C, tracing with many probes, and polymer models.

**Pictures.** 1 Opening plate: a Hi-C map of one human chromosome, with the checkerboard and the squares marked. 2 Strip of four: fix, cut, join and read two distant pieces of DNA. 3 Strip: a cohesin ring makes a loop that grows until it meets two CTCF sites that point in. 4 One region before and after loss of cohesin. 5 The distance between two loop anchors in one live cell over two hours. 6 The *EPHA4* region in normal and mutant mice, with the new contact. 7 A painted human nucleus.

**Labs.** Data labs: Hi-C maps from the 4DN Data Portal and ENCODE, read after their terms; the fall of contact with distance; compartments from the first eigenvector; domain borders from an insulation score; one map before and after cohesin loss from GEO, with loops and gene changes compared. All work with human material stays a data lab.

**Simulations.** `extrude`: two-sided extrusion at speed v per side, release at rate k, and blocks at CTCF sites that face in; check: with no blocks the mean loop length is 2v/k. `loop-time`: a loop forms at rate a and opens at rate b; check: the fraction of time looped is a/(a + b). `ideal-chain`: a random walk on a cubic lattice; check: the contact probability falls with separation with a log-log slope near -1.5. `checkerboard`: check: the sign of the first eigenvector of a two-kind correlation matrix splits the bins exactly by kind.

**Recent research.** Cohesin and CTCF meet in a fixed orientation (Li 2020). Live imaging showed loops to be rare and brief (Gabriele 2022), so a loop is a process, not a fixed structure. Microcompartments persist without extrusion (Goel 2023). Claims that condensates drive transcription remain under test (McSwiggen 2019). Open: how a far enhancer finds its promoter, and why the loss of most loops changes so few genes.

**Sources.** Davidson and Peters, Genome folding through loop extrusion by SMC complexes, Nature Reviews Molecular Cell Biology 22 (2021). Dekker and Mirny, The 3D genome as moderator of chromosomal communication, Cell 164 (2016). Lupiáñez and others, Cell 161 (2015), as a full case.

**Lean.** The fraction a/(a + b) is the stationary law of a two-state Markov chain, easy to prove. Mean squared displacement grows in proportion to time (Th99), the base of polymer models. The eigenvector split is finite linear algebra in Mathlib. Lean cannot say whether a map shows a loop.

**Links.** Needs G6 and G7; G7 has histone marks and the memory of chromatin. C6 has the nuclear pore, C10 chromosomes in division, M13 condensates, and D1 the *Hox* genes.

### G14 Genome Language Models

```yaml
code: G14
title: Genome Language Models
slug: genome-language-models
shelf: G
level: research
prereqs: [G5, G6, F15]
math3: []
physics3: []
pages: 380
fields: ["Genomics", "Bioinformatics"]
status: planned
state: 2026-12
```

**Why read it.** Models trained on trillions of bases now score variants and predict the activity of DNA that no one has tested. They learn patterns from sequence, not mechanisms, and a high score on a bad test can look like understanding. This volume teaches how these models work, how to test them fairly, and what they have not yet shown.

**Milestone.** You build a Markov model and a small convolutional network in Go, test both on held-out chromosomes against a conservation baseline, and compare your scores with published scores of a large model on the same variant set.

**Chapters.** 1 DNA as text: what can a model learn from sequence alone? Word counts and Markov chains, then the first networks that predicted chromatin from sequence (2015). 2 Tokens and context: how far can a model see? Single bases or longer words, and windows from 1,000 bases to one million. 3 Two ways to learn: predict the next base, or predict measured signals? Self-trained models learn the statistics of genomes, and trained models learn assays such as ENCODE tracks. 4 Scores for variants: how can a model judge a change it never saw? Likelihood ratios and predicted change in signal, for DNA and for missense changes. 5 Fair tests: why do held-out chromosomes and related sequences matter? Leakage through shared ancestry, and baselines that a model must beat. 6 What the model saw: whose genomes are in the data? Human and mouse dominate, so scores are weakest where data are thin. 7 Inside the model: can we read rules from the weights? Attribution maps find known motifs, but a pattern is not a mechanism. 8 Proteins as sentences: what do protein models add? Embeddings, missense scores, and limits; structure prediction is in M10. 9 Models that write: what changes when a model makes sequence? Designed regulatory DNA, the first reports of generated genomes, and the debate on misuse; biosecurity is in X6. 10 Rules or statistics: does a model know biology? Reporter assays that test thousands of predicted sequences, and the open questions.

**Pictures.** 1 Opening plate: predicted and measured tracks over one human gene. 2 Strip of four: a sequence is cut into tokens, embedded, compared across the window, and the next base is guessed. 3 Three ways to split data: at random, by chromosome, and by gene family. 4 Variant scores for benign and pathogenic sets, with their overlap. 5 An attribution map over an enhancer, with the motif that it finds. 6 Scores of large models beside a conservation baseline.

**Labs.** Data labs: the human reference from Ensembl; ENCODE tracks as targets; ClinVar and gnomAD as test sets, with circular use of the same labels found and removed; published variant scores of large models, read after their terms. No lab scores or generates sequence from a pathogen or toxin, and design of genomes stays a reading lab. No result here is medical advice.

**Simulations.** `markov-k`: an order-k Markov model of DNA; check: on random sequence with equal base frequencies the cross-entropy tends to 2 bits per base. `perplexity`: check: a model that gives each base probability 1/4 has perplexity exactly 4. `family-split`: labels set at random per gene family, and a nearest-neighbour model; check: accuracy is near 1 with a random split and near 0.5 with a family split. `small-cnn`: one filter set to a motif's log-odds matrix; check: its top score on a sequence equals the best motif score at any position.

**Recent research.** Evo 2 learned from about 9 trillion bases with a context of one million tokens, and its weights are open (Brixi 2026). AlphaGenome reads 1 million bases and was best or equal in 25 of 26 variant tests, for human and mouse only (Avsec 2026). AlphaMissense scored all possible human missense changes (Cheng 2023), and ESM3 is a protein model that writes sequence (Hayes 2025). A 2025 preprint reported phage genomes designed with a genome model, which is now a case in policy debate. Open: whether a model learns rules or only statistics, and how to test it outside human and mouse.

**Sources.** Eraslan, Avsec, Gagneur and Theis, Deep learning: new computational modelling techniques for genomics, Nature Reviews Genetics 20 (2019). Benegas and others, Genomic language models: opportunities and challenges, Trends in Genetics 41 (2025).

**Lean.** Four bases carry at most two bits per position (Th112), the ceiling of every cross-entropy. The forward and Viterbi algorithms for hidden Markov models (Th53) are the older models with proofs. Positive predictive value falls with prevalence (Th115, Th116), which explains why rare pathogenic variants give many false alarms. Lean cannot judge whether a model knows biology.

**Links.** Needs G5, G6 and F15; F15 has leakage and baselines. M10 has structure prediction, M11 protein design, H6 the grading of a variant, X2 the virtual cell, X6 biosecurity and X10 the use of AI in research.

### G15 The Genetics of Complex Traits

```yaml
code: G15
title: The Genetics of Complex Traits
slug: the-genetics-of-complex-traits
shelf: G
level: research
prereqs: [G10]
math3: [math3:P15]
physics3: []
pages: 390
fields: ["Genetics", "Genomics", "Epidemiology"]
status: planned
state: 2026-12
```

**Why read it.** Height, blood pressure and the risk of schizophrenia depend on thousands of variants, each with a tiny effect, and on the world around each person. Biobanks of half a million genomes now find these variants, but a signal is not a cause and a score is not a fate. This volume teaches what the scans find, what they miss, and how their results are misused.

**Milestone.** You run a scan on simulated traits laid over real open genotypes, show the false signals that population structure makes, remove them, and write one page on what a polygenic score built from your scan can and cannot predict.

**Chapters.** 1 Many small effects: why is height not one gene? In 5.4 million people, 12,111 variants explain about 40 percent of the variance in people of European ancestry. 2 The scan at scale: how do biobanks find thousands of signals? Mixed models, a threshold of 5 × 10^-8, and replication. 3 False signals: when is a difference not genetic? Population structure, and the weakened claim that selection made northern Europeans taller. 4 Missing heritability: where did it go? Whole genomes now account for most of the heritability from pedigrees, in people of European ancestry. 5 Fine-mapping: which variant in a signal acts? Linkage, credible sets, and the *FTO* region that acts through *IRX3* and *IRX5*. 6 Omnigenic: why is nearly every gene near a signal? Networks in the relevant cells spread small effects to core genes. 7 Shared genetics: why do traits share variants? Genetic correlation, pleiotropy, and its traps for genes as instruments. 8 Direct and indirect: do parents' genes act through the home? Studies of siblings and of untransmitted alleles, and mating of similar partners. 9 Polygenic scores: what does a score predict, and for whom? Accuracy falls with distance from the people used to train it. 10 Failed candidates: why did single-gene stories for depression collapse? Small samples, and one biobank result retracted for a genotyping fault. 11 Beyond people: how do breeders use the same mathematics? Genomic selection in dairy cattle and maize. 12 Uses and misuses: who may use a score? Embryo selection, ranking of groups, and the history of eugenics.

**Pictures.** 1 Opening plate: a Manhattan plot for height with its thousands of peaks. 2 Q-Q plots of one scan with and without correction for structure. 3 Fine-mapping of one region, coloured by linkage, with the credible set. 4 Heritability from twins, from common variants and from whole genomes, side by side. 5 Accuracy of one score in five ancestry groups. 6 Strip of three: siblings separate direct effects from effects of the family.

**Labs.** Data labs: open genotypes from 1000 Genomes for principal components and linkage; a simulated trait scanned with and without correction; summary statistics from the GWAS Catalog for genetic correlation; one public score applied to simulated genomes. No lab ranks groups of people, no lab uses the genome of the reader or of a relative, and controlled biobank data stay out.

**Simulations.** `stratified-scan`: two populations differ in allele frequencies and mean trait, and no variant acts; check: with population as a covariate about 5 percent of tests have p below 0.05. `breeder`: check: the response equals h²S exactly when offspring regress linearly on parents. `ld-decay`: check: with recombination fraction 0.5 the disequilibrium falls by 1/1024 in 10 generations. `score-ppv`: prevalence 1 percent, sensitivity 0.2 and specificity 0.95; check: the positive predictive value is 0.0388.

**Recent research.** The height study (Yengo 2022) nearly saturated common variants in European ancestry, but explained 10 to 20 percent in other groups. Whole genomes of 347,630 people for 34 traits found common variants about 68 percent and rare variants about 20 percent of heritability from pedigrees (Wainschtein 2026), in European ancestry only; a correction in December 2026 leaves these numbers. A BMJ editorial in December 2026 called embryo screening for complex traits scientifically and ethically dubious. Open: why scores transfer poorly, and which gene acts at most signals.

**Sources.** Visscher and others, 10 years of GWAS discovery, American Journal of Human Genetics 101 (2017). Boyle, Li and Pritchard, An expanded view of complex traits: from polygenic to omnigenic, Cell 169 (2017).

**Lean.** The breeder's equation (Th23), the split of variance into additive and dominance parts (Th24), and the parent and offspring covariance (Th25) are clean targets, and linkage decays as (1 - r)^t (Th29). Predictive value and prevalence (Th115, Th116) show why a score for a rare disease gives many false alarms. Lean cannot say that a variant causes a trait.

**Links.** Needs G10; G10 has heritability and genes as instruments. Uses math3:P15 for many predictors at once. E2 has linkage in populations, E5 why ranking of groups is not valid, E16 adaptation, G16 rare variants, H15 HLA and autoimmunity, H21 the clinical use of scores, P7 breeding, and F9 the history of eugenics.

### G16 Rare Variants and Genomic Medicine

```yaml
code: G16
title: Rare Variants and Genomic Medicine
slug: rare-variants-and-genomic-medicine
shelf: G
level: research
prereqs: [G10]
math3: []
physics3: []
pages: 370
fields: ["Genetics", "Genomics", "Pathology"]
status: planned
state: 2026-12
```

**Why read it.** Most variants in any genome are rare, and a few of them cause disease in a child or protect an adult from it. Sequencing now finds the cause for a part of families with a rare disease, but many results stay uncertain. This volume teaches how rare variants are found, tested and judged, and what genomic medicine can promise today.

**Milestone.** With open trio genomes and gnomAD you find candidate new variants, test a burden of rare variants in a simulated study, and show by simulation how the choice of families makes penetrance look higher than it is.

**Chapters.** 1 How rare is rare? Most variants occur in few people, and each genome carries about 100 changes that break a gene (MacArthur 2012). 2 Constraint: which genes cannot lose a copy? Observed against expected breaks in large data. 3 New mutations: how many does a child carry that neither parent has? A few dozen, more with the age of the father, and a main cause of severe developmental disorders. 4 Many rare variants at once: how do you test them together? Burden and variance tests, and the exomes of schizophrenia. 5 The diagnostic search: how often does sequencing find the cause? In the 100,000 Genomes pilot, for about a quarter of families. 6 Beyond single letters: what do short reads miss? Repeats, structural changes, mosaic cells and the mitochondrion; long reads are in G19. 7 Penetrance: why do some people with a "pathogenic" variant stay well? Families chosen for disease against unselected biobanks, and people with both copies broken. 8 Uncertain results: what is a variant of uncertain significance? Grading from H6, reclassification over time, and false alarms where reference data were thin. 9 From variant to drug: how did a protective change in *PCSK9* lead to a medicine? Natural experiments, and treatments made for one child. 10 Screening: should every newborn be sequenced? Programmes in England and New York, and the questions they test. 11 Whose genomes? Consent, insurance law, founder populations, and data from Indigenous peoples.

**Pictures.** 1 Opening plate: a family tree with a new variant, and the reads that show it in the child only. 2 Observed against expected loss of function per gene, with named genes. 3 The frequency spectrum: most variants are rare. 4 Strip of four: sample, sequence, filter, report. 5 Penetrance of one variant in families and in a biobank. 6 LDL in people with and without a broken *PCSK9*.

**Labs.** Data labs: gnomAD v4.1 frequencies and constraint (CC0); open trios from 1000 Genomes, filtered for new variants; ClinVar records followed through their reclassifications; a burden test on simulated cases and controls; frequencies of variants once called pathogenic, compared across ancestry groups. No lab interprets the genome of the reader or of a relative, no result is medical advice, and a worry about a result goes to a genetic counsellor.

**Simulations.** `burden`: cases and controls with no true effect; check: the test rejects in about 5 percent of runs at α = 0.05. `ascertain`: carrier pairs of siblings are kept only if one or both are ill, with true penetrance f; check: the naive estimate tends to 1/(2 - f), 0.556 when f = 0.2. `de-novo`: new mutations as a Poisson count with mean μ; check: the fraction of children with none is e^(-μ). `mutation-balance`: a recessive harmful allele under mutation and selection; check: q tends to √(u/s).

**Recent research.** gnomAD v4.1 holds 730,947 exomes and 76,215 genomes. Sequencing in the 100,000 Genomes Project gave new diagnoses for 25 percent of pilot families (Smedley 2021). A base editor made for one infant with CPS1 deficiency was given in 2025 (Musunuru 2025), a single case. Variants once called pathogenic for heart muscle disease were benign in people of African ancestry (Manrai 2016). Open: penetrance in unselected people, and how to test a medicine made for one person.

**Sources.** Wright, FitzPatrick and Firth, Paediatric genomics: diagnosing rare disease in children, Nature Reviews Genetics 19 (2018). Karczewski and others, The mutational constraint spectrum quantified from variation in 141,456 humans, Nature 581 (2020).

**Lean.** Balance of mutation and selection q = √(u/s) (Th6) is a clean target. Predictive value against prevalence (Th115, Th116) shows why screening of healthy people gives false alarms. The ascertainment formula is a short new lemma. Lean cannot say that a variant causes a disease.

**Links.** Needs G10. H6 has the grading of a variant and mechanisms of disease, H19 gene and cell therapy, H21 evidence for single patients, A17 LDL and the heart, C6 storage diseases, C8 heteroplasmy, G15 common variants and G21 the editing tools. This volume is not medical advice.

### G17 Mobile DNA and Genome Conflict

```yaml
code: G17
title: Mobile DNA and Genome Conflict
slug: mobile-dna-and-genome-conflict
shelf: G
level: research
prereqs: [G7, E6]
math3: []
physics3: []
pages: 360
fields: ["Genomics", "Evolutionary Biology", "Molecular Biology"]
status: planned
state: 2026-12
```

**Why read it.** About 45 percent of the human genome comes from DNA that copies itself, and some of it still moves. Genes can spread while they harm the body that carries them, and the host fights back. This volume teaches the kinds of mobile DNA, the defences against them, and the many host functions that began as parasites.

**Milestone.** From open annotations you date the bursts of mobile DNA in three genomes by their divergence from a consensus, and you model a selfish allele with and without a cost to show when it spreads.

**Chapters.** 1 Jumping genes: how did spotted maize kernels reveal moving DNA? McClintock found elements that break and rejoin chromosomes in the 1940s. 2 Kinds of mobile DNA: cut and paste, or copy and paste? DNA transposons, LINEs, SINEs and elements with long terminal repeats. 3 Still moving: does mobile DNA jump in people today? New LINE-1 insertions can cause disease, and claims of many jumps in neurons are debated. 4 Viruses in the genome: what is an endogenous retrovirus? About 8 percent of our DNA, and a koala retrovirus that enters the germ line now. 5 Defence: how do cells silence mobile DNA? piRNAs in the germ line, methylation, and an arms race with KRAB zinc-finger proteins. 6 Selfish genes: can an allele spread while it harms its host? Meiotic drive in mice and flies, the *wtf* genes of fission yeast, and B chromosomes. 7 Tamed: what has the host made from mobile DNA? RAG from a transposon, syncytin in the placenta, and Arc capsids in neurons. 8 Switches from parasites: how did copies become enhancers? Retroviral repeats that control the interferon response. 9 Genome size: why does an onion carry five times more DNA than a person? Gain by copies and loss by deletions; the population view is in E6. 10 Finding copies: how are repeats found and dated? Consensus libraries, divergence as a clock, and complete genomes. 11 From parasite to tool: how did transposons become tools of the lab? Revived fish transposons, and the new RNA-guided transposons and recombinases.

**Pictures.** 1 Opening plate: spotted maize kernels beside McClintock's map. 2 The human genome as one bar, by class of mobile DNA. 3 Strip of four: cut and paste beside copy and paste. 4 Waves of copies by age in human, mouse and maize. 5 Transmission of a driver in a cross, against the expected half. 6 A placenta section with the fused cell layer that syncytin makes. 7 Map of koalas with and without the retrovirus in the germ line.

**Labs.** Data labs: repeat annotations from Ensembl for human, mouse and one plant; ages of copies from divergence; polymorphic insertions from open structural variant calls of 1000 Genomes; KRAB zinc-finger genes counted across mammals from UniProt. Outside: count spotted and plain kernels on an ear of ornamental maize. Work with viruses and vectors stays a reading lab.

**Simulations.** `copies`: each copy makes a new copy at rate u and is lost at rate d; check: the mean number grows exactly when u > d. `first-copy`: a new copy founds a branching process with mean offspring m; check: it is lost with probability 1 when m ≤ 1, and with a probability below 1 when m > 1. `drive`: heterozygotes pass a driver with probability k > 1/2 and there is no cost; check: from any start above 0 its frequency tends to 1. `clock`: copies diverge from the master at rate μ per year; check: mean divergence D gives an age of D/μ.

**Recent research.** The first complete human genome resolved every repeat, centromeres included (Nurk 2022). CRISPR systems carried by transposons insert DNA guided by RNA (Klompe 2019). The IS110 elements use a bridge RNA to recombine two chosen sequences (Durrant 2024). Fanzor proteins of eukaryotes are RNA-guided DNA cutters from mobile DNA (Saito 2023). Open: how often copies move in human somatic cells, and how many enhancers from copies matter.

**Sources.** Burt and Trivers, Genes in Conflict: The Biology of Selfish Genetic Elements (Harvard University Press, 2006). Bourque and others, Ten things you should know about transposable elements, Genome Biology 19 (2018). Craig and others, editors, Mobile DNA III (ASM Press, 2015).

**Lean.** The extinction probability of a branching process (Th80) gives the fate of a first copy. Neutral fixation with probability i/M (Th7) gives the fate of an insertion with no effect, and one-locus selection (Th3) is the base of drive models. Lean cannot say whether a copy is useful to its host.

**Links.** Needs G7 and E6; E6 has neutral theory and genome size in populations. E7 has incompatibility, H7 V(D)J joining, B2 satellites, B3 gene transfer, B10 CRISPR as immunity, C10 centromeres, D10 meiosis, G19 the assembly of repeats, G21 tools from transposons, and X8 gene drives.

### G18 Non-Coding RNA and RNA Modification

```yaml
code: G18
title: Non-Coding RNA and RNA Modification
slug: non-coding-rna-and-rna-modification
shelf: G
level: research
prereqs: [G8]
math3: []
physics3: []
pages: 370
fields: ["Molecular Biology", "Genomics", "Biochemistry"]
status: planned
state: 2026-12
```

**Why read it.** Most of the human genome is copied into RNA at some time, but only a small part codes for protein. Some of the other RNAs do clear work, and many may be noise. Cells also add more than 100 kinds of chemical marks to RNA, and one of them made mRNA vaccines possible. This volume teaches how to tell a function from an activity, and a mark from an artefact.

**Milestone.** You take ten long non-coding RNAs from GENCODE, test each for conservation and for genetic evidence, and sort them into "function shown", "function claimed" and "no evidence", with the reason for each call.

**Chapters.** 1 What is copied: is an RNA a function? The 2012 claim that 80 percent of the genome is functional, its critics, and the difference between "active" and "functional". 2 Tests of function: how do you show that a long RNA matters? Deletion, knockdown, rescue and conservation; mice without the abundant *Malat1* RNA look normal. 3 *Xist*: how does one RNA silence a whole X chromosome? The proteins that it gathers, found in screens of 2015. 4 Circles: what do circular RNAs do? Back-splicing, one circle that binds many copies of miR-7, and most circles at low levels. 5 Small guides: what do snoRNAs and tRNA fragments do? Guides of marks in ribosomal RNA, and fragments of uncertain role. 6 A mark on A: what is m6A? Writers, readers and the debate on erasers, and maps made with antibodies. 7 Pseudouridine: why did one changed base make mRNA medicines possible? Modified mRNA calms innate sensors (2005). 8 A to I: why do cells edit their own RNA? ADAR marks self RNA so that it is not taken as a virus, and squid recode many proteins. 9 Marks that tune decoding: how do marks in tRNA and ribosomes change reading of the code? Marks near the anticodon help exact reading, and their loss can cause disease. 10 Read the mark itself: can one molecule show its marks? Direct RNA reads with nanopores, and controls without the writer. 11 Claims under test: which findings have weakened? RNA with sugar on the cell surface, DNA 6mA in animals, and functions from knockdowns alone.

**Pictures.** 1 Opening plate: one genome region with its many RNAs and its few conserved bases. 2 *Xist* RNA that coats one X chromosome in a female cell. 3 Strip of three: back-splicing joins an exon end to its own start. 4 The m6A cycle with writer, reader and the disputed eraser. 5 Uridine and pseudouridine side by side. 6 Edited sites per gene in squid neurons and in human cells. 7 A nanopore current trace for a marked and an unmarked base.

**Labs.** Data labs: GENCODE annotation from Ensembl and conservation scores for ten long RNAs; ENCODE RNA data for where and when each is made; circular RNAs called from public RNA reads in GEO; m6A maps from public sets, checked against cells without the writer. All work with human cells and RNA medicines stays a data lab.

**Simulations.** `motif-chance`: random RNA with equal base frequencies; check: the m6A motif DRACH starts at a given place with probability 9/512, about once in 57 bases. `mark-turnover`: a mark is added at rate a and removed at rate r, and marked and plain RNA decay at the same rate; check: the marked fraction tends to a/(a + r). `circle-ratio`: circles and linear RNA are made at rates p_c and p_l and decay at rates d_c and d_l; check: the steady ratio is (p_c/d_c)/(p_l/d_l).

**Recent research.** MicroRNA was the subject of the 2024 Nobel prize in physiology or medicine (Ambros and Ruvkun), and modified bases in mRNA of the 2023 prize (Karikó and Weissman). A report of RNA with sugars on the cell surface (Flynn 2021) received a correction in 2025, and the claims stay under test. DNA 6mA in animals and plants was mostly bacterial contamination (Kong 2022). Open: which long RNAs have a function, and how many m6A sites matter.

**Sources.** Kopp and Mendell, Functional classification and experimental dissection of long noncoding RNAs, Cell 172 (2018). Roundtree and others, Dynamic RNA modifications in gene expression regulation, Cell 169 (2017). Graur and others, Genome Biology and Evolution 5 (2013), as the critique of the 80 percent claim.

**Lean.** The chance of a motif in random sequence is an exact count over 4^5 words, and four bases carry at most two bits (Th112). The marked fraction a/(a + r) is the stationary law of a two-state chain. Predictive value (Th115) shows why antibody maps give false marks when true sites are rare. Lean cannot show that an RNA has a function.

**Links.** Needs G8; G8 has splicing and microRNA. G7 has chromatin and X inactivation as a state, G17 piRNAs, G20 the ribosome, H7 the innate sensors of RNA, and H16 mRNA vaccines.

### G19 Pangenomes and Genome Assembly

```yaml
code: G19
title: Pangenomes and Genome Assembly
slug: pangenomes-and-genome-assembly
shelf: G
level: research
prereqs: [G5]
math3: []
physics3: []
pages: 370
fields: ["Genomics", "Bioinformatics"]
status: planned
state: 2026-12
```

**Why read it.** The human genome of 2001 had gaps, and the first sequence from telomere to telomere came only in 2022. One reference also hides the variation of everyone else. This volume teaches how genomes are put together from reads, how to judge an assembly, and how graphs of many genomes replace a single reference.

**Milestone.** You assemble a yeast genome from open long reads, measure its quality with k-mers and gene sets, find one contaminant or one false join, and compare a region of the human reference with the same region in a pangenome graph.

**Chapters.** 1 The puzzle: how do short pieces become a genome? Shotgun reads, overlaps, and the drafts of 2001 with their gaps. 2 Repeats: why do short reads fail? A repeat longer than the reads cannot be placed, and coverage follows the law of Lander and Waterman. 3 Long reads: how did accurate long reads and ultra-long reads close the gaps? Length against error, and how each was fixed. 4 Graphs: how do repeats tangle an assembly graph? Overlap and de Bruijn graphs from G5, and the paths that resolve them. 5 Telomere to telomere: what did the first complete human genome add? About 200 million bases, the centromeres and the arrays of ribosomal genes. 6 Two parents: how do you separate the two copies? Reads of the parents, contacts in Hi-C, and diploid assemblies. 7 Quality: how do you know an assembly is right? Base accuracy from k-mers, complete gene sets, and why N50 alone misleads. 8 Contamination: when is a foreign gene real? The tardigrade genome of 2015, where bacterial DNA was read as gene transfer. 9 One reference is not enough: what is reference bias? Reads unlike the reference map less well, and graphs of many people fix part of this. 10 Structural variants: what did short reads miss? Insertions, inversions and copies, now found at population scale. 11 Pangenomes across life: why did the idea begin with bacteria? Strains of one species share only part of their genes, and crops show the same in their genomes. 12 Every species: can we sequence all eukaryotes? The Earth BioGenome Project, sampling, and the sharing of benefits with source countries.

**Pictures.** 1 Opening plate: human chromosome 1 in 2001, with gaps, beside the complete sequence of 2022. 2 Strip of four: reads, overlaps, graph and path. 3 A repeat longer than the reads breaks the assembly; a longer read spans it. 4 A centromere as a dot plot of self-similarity. 5 A pangenome graph of one region, with bubbles for variants. 6 Mapped reads against divergence from the reference. 7 Contigs by GC content and coverage, with the bacterial cloud apart.

**Labs.** Data labs: long reads of yeast from the SRA, assembled with an open assembler on a laptop; quality from k-mers and complete gene sets; contigs from the public tardigrade data plotted by coverage and GC; one human region in GRCh38, T2T-CHM13 and an open pangenome graph. Human reads come only from open, consented samples.

**Simulations.** `coverage`: reads fall at random with coverage c; check: the fraction of bases not covered tends to e^(-c), 0.0067 at c = 5. `kmer-walk`: a genome is rebuilt from its k-mer list; check: the rebuild is unique for every test genome in which no word of length k - 1 repeats. `n50`: check: contigs of lengths 10, 8, 3, 2 and 1 have N50 equal to 8. `ref-bias`: reads of length L differ from the reference at rate p, and the aligner allows m mismatches; check: the mapped fraction equals P(Binomial(L, p) ≤ m).

**Recent research.** The T2T-CHM13 sequence has 3.055 billion bases (Nurk 2022), and a complete Y chromosome followed (Rhie 2023). A draft human pangenome joined 47 diploid assemblies (Liao 2023), and a second release with 460 haplotypes is a preprint of 2026. National pangenomes now appear, such as the Icelandic one (Holley 2026). Open: when clinics will use graph references, and how to assemble plants with many genome copies.

**Sources.** Eizenga and others, Pangenome graphs, Annual Review of Genomics and Human Genetics 21 (2020). Lewin and others, Earth BioGenome Project: sequencing life for the future of life, PNAS 115 (2018). Koutsovoulos and others, PNAS 113 (2016), as the case of the tardigrade.

**Lean.** The Lander and Waterman limit e^(-c) (Th52) and unique rebuild from k-mers when no (k - 1)-word repeats (Th51) are good targets. Euler circuits (Th50) have only the necessary direction in Mathlib. Edit distance is a metric (Th47), and the Burrows-Wheeler transform can be inverted (Th48), which Isabelle has proved. Lean cannot say that an assembly is true to the organism.

**Links.** Needs G5; G5 has alignment, indexes and de Bruijn graphs. G16 uses repeats and structural variants in disease, G17 the biology of repeats, C10 centromeres, E13 old and damaged reads, and P7 crop pangenomes.

### G20 Translation and Proteomics

```yaml
code: G20
title: Translation and Proteomics
slug: translation-and-proteomics
shelf: G
level: research
prereqs: [G8, M7]
math3: []
physics3: []
pages: 380
fields: ["Molecular Biology", "Biochemistry", "Genomics"]
status: planned
state: 2026-12
```

**Why read it.** The amount of an mRNA is a weak guide to the amount of its protein, because cells control where, when and how fast each message is read. Ribosome footprints and mass spectrometry now measure translation and proteins across the whole cell. This volume teaches both methods, their errors, and what they have shown about control after transcription.

**Milestone.** From open data you show the three-base rhythm of ribosome footprints, find one upstream reading frame that is translated, identify peptides in a public mass spectrometry run with a decoy test, and compare protein with mRNA levels for 1,000 genes.

**Chapters.** 1 The ribosome at work: how fast and how exact is it? A few to about 20 amino acids each second, about one error in 10,000 codons, and proofreading. 2 Footprints: what does ribosome profiling measure? Protected pieces of mRNA about 30 bases long, their three-base rhythm, and artefacts of drugs (Ingolia 2009). 3 Where reading starts: which frames are read that genomes did not list? Upstream frames, starts other than AUG, and small proteins. 4 Control at the start: how does a cell stop most translation and keep some? Phosphorylated eIF2 and the mTOR switch; the stress responses are in C7. 5 Codons: does a synonymous change matter? Supply of tRNA, speed, folding and mRNA decay, and codon bias in fast-growing microbes. 6 Traffic: what happens when a ribosome stalls? Collisions, quality control of the ribosome, and decay of the message. 7 In place: why make proteins at a synapse? Local translation in axons and dendrites. 8 A second code: how does the mitochondrion translate? Its own ribosomes, and UGA read as tryptophan. 9 Naming peptides: how does mass spectrometry identify a protein? Digest, separate, break, match spectra, and target-decoy false discovery. 10 How much: do mRNA levels predict protein levels? Labels, label-free and data-independent methods, and the 2011 estimate and its reanalysis. 11 Life span and partners: how long does a protein live, and with whom? Pulse labels, cross-links and tomograms of ribosomes inside cells. 12 One cell: can we measure the proteome of a single cell? Early methods and their limits.

**Pictures.** 1 Opening plate: a tomogram slice with ribosomes on a membrane inside a cell. 2 Strip of four: ribosome on mRNA, nuclease, protected piece, read. 3 Footprints along one gene with the three-base rhythm. 4 The spectrum of one peptide with its fragment ions labelled. 5 Scores of target and decoy matches. 6 Protein against mRNA levels for one human cell line. 7 A human ribosome map from EMDB with the A, P and E sites.

**Labs.** Data labs: ribosome profiling reads from GEO for periodicity and upstream frames; a public run from the PRIDE archive searched against UniProt (CC BY 4.0) with decoys; protein and RNA from the Human Protein Atlas (CC BY 4.0); codon usage from Ensembl coding sequences; ribosomes in public tomograms from the CryoET Data Portal, read after its terms. All work with human material stays a data lab.

**Simulations.** `proofread`: n discard steps, each with discrimination f; check: the error tends to f^(n+1) in the slow limit. `ribosome-traffic`: ribosomes hop along mRNA with entry rate α and exit rate β above α, with α below 1/2 and hop rate 1; check: on a long message the flow tends to α(1 - α). `turnover`: protein made at rate k_s, lost at rate k_d and diluted by growth at rate μ; check: the steady level is k_s/(k_d + μ). `decoy`: random spectra with decoys from the same law; check: decoy hits above a threshold match false target hits on average.

**Recent research.** The 2026 Gairdner awards went to Aebersold, Mann and Yates for proteomics and to Baumeister for cryo-electron tomography. The 2026 Kavli prize in neuroscience honoured work on local protein synthesis in neurons (Holt, Martin, Schuman and Steward). A public set holds 1,829 tomograms of *Chlamydomonas* (Kelley 2026). The 2011 claim that mRNA explains about 40 percent of protein variation (Schwanhäusser 2011) was reanalysed to a higher share (Li, Bickel and Biggin 2014). Open: how many small proteins have a function, and how the split between translation and decay varies across cells.

**Sources.** Ingolia, Hussmann and Weissman, Ribosome profiling: global views of translation, Cold Spring Harbor Perspectives in Biology 11 (2019). Aebersold and Mann, Mass-spectrometric exploration of proteome structure and function, Nature 537 (2016).

**Lean.** Kinetic proofreading gives an error above f^(n+1), sharp in the slow limit (Th59). The standard code maps 64 codons onto 21 meanings, so it cannot be injective (Th54). The steady level k_s/(k_d + μ) is an easy lemma. Lean cannot say that a spectrum came from a given peptide.

**Links.** Needs G8 and M7; M7 has cryo-electron microscopy. C7 has the stress responses, C8 mitochondria, M12 the ribosome as a machine, G18 marks in tRNA, and G14 protein language models.

### G21 Frontiers of Genome Engineering

```yaml
code: G21
title: Frontiers of Genome Engineering
slug: frontiers-of-genome-engineering
shelf: G
level: research
prereqs: [G9, G11]
math3: []
physics3: []
pages: 370
fields: ["Bioengineering", "Genetics", "Synthetic Biology"]
status: planned
state: 2026-12
```

**Why read it.** A cut by Cas9 is now one of many ways to change a genome. New editors change one letter, write short pieces or change marks, and edited cells are approved medicines. This volume teaches the new tools as ideas and evidence, their results in people, and the debate on their limits.

**Milestone.** From public reads of edited cells you measure precise edits, small insertions and deletions, and large losses, and you write a two-page review of one clinical trial and one claim that failed.

**Chapters.** 1 Beyond the cut: why can a break do harm? Large deletions, lost chromosome arms and selection of cells with weak p53. 2 One letter: how can a base change without a break? A deaminase joined to a nicking Cas (Komor 2016), and edits of nearby bases. 3 A guide with a template: how does prime editing write short changes? Its reach and its low yield in some cells (Anzalone 2019). 4 Whole genes: can we insert a gene at a chosen place? CRISPR-guided transposons and bridge RNA recombinases are early answers. 5 Marks without cuts: can a gene stay silent after the editor has gone? Epigenome editing that silenced *Pcsk9* in mice for months. 6 Editing RNA: why change the message and not the gene? A reversible change, with ADAR from G18. 7 Delivery: how does an editor reach a cell in the body? Lipid particles reach the liver, viruses some tissues, and many tissues not yet. 8 What else changed: how do you find unwanted edits? Genome-wide tests, long reads for large changes, and the limits of each. 9 First medicines: what has editing done for patients? Edited blood cells for sickle cell disease, liver editing in trials, a base editor for one infant, and serious harms in some trials. 10 Heritable editing: why did the births in China in 2018 cause a world response? Mosaic embryos, no medical need, a prison term, and the 2023 summit view that it remains unacceptable. 11 Other species: what can editing do in crops, farm animals and claims of de-extinction? Changed traits, not restored lineages. 12 Failed claims: what does a retracted editing paper teach? NgAgo (2016, retracted 2017) and a base-editing mouse study retracted in December 2026.

**Pictures.** 1 Opening plate: a time line from 2012 to 2026 with each class of editor. 2 Strip of four: a base editor binds, opens the DNA, changes one base and nicks the other strand. 3 Outcomes in one edited cell population as bars: precise, small changes, large losses. 4 Fetal haemoglobin in treated patients over time. 5 Attacks per month in a trial for hereditary angioedema, drug against placebo. 6 A world map of rules on heritable editing.

**Labs.** Data labs: public amplicon and long reads of edited cells from the SRA, analysed with open tools; a search for near matches of guides against a yeast gene in the yeast genome; trial records from ClinicalTrials.gov, planned against reported outcomes; the summit statements of 2015, 2018 and 2023, side by side. All editing of cells, animals and people stays a data or reading lab, and no lab edits a living thing.

**Simulations.** `re-cut`: a target is cut again after each perfect repair, and repair is perfect with probability r; check: every target ends changed, after 1/(1 - r) cuts on average. `bystander`: w editable bases in a window, each edited with probability p; check: the chance of the target alone is p(1 - p)^(w - 1). `exact-match`: random genome of G bases on two strands; check: a 20-base guide expects 2G/4^20 exact matches by chance, about 0.0056 for G = 3.1 × 10^9.

**Recent research.** Edited blood stem cells treat sickle cell disease (Frangoul 2024). In a trial in 80 patients with hereditary angioedema, one dose of a liver editor cut attacks by 87 percent against placebo (Cohn 2026); as of December 2026 no editor given in the body is approved. A base editor was made for one infant with CPS1 deficiency (Musunuru 2025). Bridge RNAs guide a recombinase (Durrant 2024). Open: one dose that reaches any tissue, and safe insertion of whole genes.

**Sources.** Anzalone, Koblan and Liu, Genome editing with CRISPR-Cas nucleases, base editors, transposases and prime editors, Nature Biotechnology 38 (2020). National Academy of Medicine, National Academy of Sciences and the Royal Society, Heritable Human Genome Editing (National Academies Press, 2020).

**Lean.** The mean of 1/(1 - r) cuts is a geometric series, and the chance match count 2G/4^20 is a counting lemma. Predictive value (Th115) shows why a screen for rare unwanted edits gives false alarms. Lean cannot say that an edit is safe.

**Links.** Needs G9 and G11; G11 has Cas9 and guide RNAs. H19 has gene and cell therapy in the clinic, G17 the transposons behind new tools, T8 synthetic genomes, X8 gene drives, L19 de-extinction, F11 and D10 heritable editing, and X6 governance. This volume is not medical advice.

## Concept homes

| Concept | Home | Also used in |
| --- | --- | --- |
| Segregation and independent assortment from counts, tested with chi-square | G1 | G4, G10, E2 |
| Incomplete dominance, codominance and lethal alleles | G1 | G4, H6 |
| Epistasis and modified ratios | G1 | G10, G15 |
| Complementation test | G1 | G2, B3, G16 |
| Maps from crosses: three-point cross and map functions | G1 | D10, G4, G10 |
| Tetrad analysis and gene conversion as seen in crosses | G1 | G9, D10 |
| Changed chromosomes in crosses: inversions, translocations, polyploids | G1 | G4, P7, E20 |
| DNA as the genetic material: the classical experiments | G2 | S19, F9 |
| Semiconservative copying | G2 | G9, S19 |
| How the genetic code was read, and its exceptions | G2 | G8, G20, E10 |
| The *lac* operon and the lambda switch | G2 | B3, G6, T4 |
| Recombinant DNA and Asilomar | G2 | F7, X6 |
| Genome size and its paradox | G3 | E6, G17, P1 |
| Coverage and the Lander-Waterman model | G3 | G5, G19 |
| Reference genomes, T2T and annotation | G3 | G4, G16, G19 |
| Evidence on the share of the genome with a function | G3 | F10, G6, G17 |
| Risk in pedigrees by Bayes' rule | G4 | G16, H6 |
| LOD score and linkage in families | G4 | G10, G16 |
| Positional cloning | G4 | H6 |
| Repeat expansion and anticipation | G4 | H6, N14 |
| Alignment by dynamic programming, scoring matrices | G5 | E3, F6, M3 |
| BLAST and E-values | G5 | E6, M3, B12 |
| Burrows-Wheeler transform and FM-index | G5 | G3, G12, G19 |
| Overlap and de Bruijn graphs for assembly | G5 | G19, B5 |
| Hidden Markov models for genes and families | G5 | G3, M3, E3 |
| Promoters, enhancers and transcription factors | G6 | D3, G13, G14 |
| Nucleosome and histone marks | G7 | G13, C10, H8 |
| DNA methylation and how it is copied | G7 | D5, G17, H8 |
| X inactivation | G7 | G4, D4 |
| Imprinting (mechanism) | G7 | G4, D4, E8 |
| Epigenetic inheritance across generations: the evidence | G7 | P5, E1, F10 |
| RNA catalysis and ribozymes | G8 | E10, G20 |
| Splicing and alternative splicing | G8 | G16, H6, G18 |
| RNA interference and microRNAs | G8 | G17, P5, H19 |
| RNA secondary structure and covariation | G8 | G18, E10 |
| The replisome, origins and telomeres | G9 | C10, D5 |
| Excision repair and double-strand break repair | G9 | H8, H13, G11 |
| Variance components, heritability and the breeder's equation | G10 | G15, E16, P7 |
| Genome-wide association: method and control for structure | G10 | G15, G16, F14 |
| Cas9 and Cas12a: PAM, cut and the outcomes of repair | G11 | G21, B10, H19 |
| Counts from single cells, doublets, batches | G12 | D11, N4, H13, X2 |
| Spatial transcriptomics and cell atlases as data | G12 | D11, H22, N4 |
| Perturb-seq and baselines for predicted perturbations | G12 | X2, F15 |
| Hi-C, compartments and domains | G13 | G7, C10 |
| Loop extrusion by cohesin and condensin | G13 | C10, D1 |
| Contact between far enhancers and promoters | G13 | G6, D1, H6 |
| Genome language models and sequence-based variant scores | G14 | G16, X2, X10 |
| Genome-wide scans at biobank scale, fine-mapping | G15 | E16, H15, H21, P7 |
| Polygenic scores and their poor transfer between groups | G15 | H21, E5, F11 |
| Direct and indirect genetic effects | G15 | E5, F20 |
| Constraint, new mutations and burden tests | G16 | H6, D10, G15 |
| Penetrance and the bias of choosing families | G16 | H21, H6 |
| Diagnostic and newborn sequencing | G16 | H21, F11 |
| Transposons and endogenous retroviruses | G17 | E6, B12, G19, H7 |
| piRNA defence of the germ line | G17 | G18, D10 |
| Selfish genetic elements and meiotic drive | G17 | D10, E7, X8 |
| Host functions taken from mobile DNA | G17 | H7, G21 |
| Long non-coding RNA and the tests of its function | G18 | G7, G8 |
| Chemical marks on RNA, A-to-I editing | G18 | G20, G21, H7, H16 |
| Long-read assembly, complete genomes, assembly quality | G19 | G16, G17, E13 |
| Pangenome graphs and reference bias | G19 | G16, P7 |
| Ribosome profiling and control of translation | G20 | C7, M12 |
| Mass spectrometry of proteomes | G20 | M7, C7, X2 |
| Base, prime and epigenome editors, insertion of whole genes | G21 | H19, L19, T8, X8 |
| Measurement of unwanted edits | G21 | G11, H19 |

## Notes for the writers

S18 already uses Mendel's chi-square values 0.263 and 0.470, so G1 uses other checks (0.015 for yellow and green seeds). G1 teaches the Hardy-Weinberg rule only as a link: its home is E2. G4 recalls ascertainment and penetrance at the level of one family and leaves them at scale to G16; it uses predictive value (H4) and does not teach it again. G6 uses bursts and noise (home T5), the toggle switch (T2) and kinetic proofreading (T5) as tools and leaves the theory to them; G9 uses kinetic proofreading for DNA copying only. G6 and G13 share loops: G6 asks what a loop does to one gene, G13 owns the folded genome. G8 gives long non-coding RNA one chapter of evidence and leaves the full case to G18. G11 teaches base and prime editing at graduate level as uses; the home of the newer editors and of the measurement of unwanted edits is G21. G11 treats gene drives as a concept only and points to X8. The Recent research of G9 rests on few new items; the writer should search again. G3 and G7 both tell the DNA 6mA story: G7 tells it as biology, G3 as a lesson about contamination.

G12 to G21 assume that G5 teaches alignment, indexes and de Bruijn graphs, G7 histone marks and X inactivation, G8 splicing and microRNA, G10 heritability, linkage mapping and genes as instruments, and G11 Cas9 and guide RNAs.

The piRNA pathway has its home in G17, as a defence against mobile DNA. G21 chapter 10 treats the 2018 births in China as a full case; G11 and D10 name the case and point to G21 and F11.

The large genome models (Evo 2, AlphaGenome) need large graphics processors. The labs of G14 use published scores and small models in Go, and do not ask the reader to run the large models.

G14 chapter 9 and G21 chapters 4 and 7 stay at the level of concepts, history and policy: no designs, no sequences, no steps of delivery. Labs with human material use open genomes and summary statistics only; UK Biobank and other controlled data stay out.

Check before print: the editions of Elliott and Ladomery (G8) and of Allis and others (G7), Lewontin (1970) as the source of the seeds in two pots (G10), and each item marked [secondary] or [company] in the Recent research of G1 to G11.
