# 7. The state of biology in December 2026: molecules, cells, genomes and medicine

This section covers about 2015 to 22 December 2026. Each item gives the main number and the paper. The label says how strong the evidence is: no label means a peer-reviewed paper or an official page, [preprint] means no peer review yet, [company] means a press release or a sponsor's own data, and [secondary] means a news report or a search excerpt that we did not trace to its origin. The handbook should use the same four levels.

## 7.1 Prizes

| Year | Physiology or Medicine | Chemistry, where it matters for biology |
| --- | --- | --- |
| 2015 | William Campbell and Satoshi Ōmura (roundworm therapy); Tu Youyou (malaria therapy) | Tomas Lindahl, Paul Modrich, Aziz Sancar (DNA repair) |
| 2016 | Yoshinori Ohsumi (autophagy) | Jean-Pierre Sauvage, Fraser Stoddart, Bernard Feringa (molecular machines, a useful contrast to protein motors) |
| 2017 | Jeffrey Hall, Michael Rosbash, Michael Young (circadian rhythm) | Jacques Dubochet, Joachim Frank, Richard Henderson (cryo-electron microscopy) |
| 2018 | James Allison, Tasuku Honjo (cancer therapy by release of immune brakes) | Frances Arnold (directed evolution of enzymes); George Smith, Gregory Winter (phage display) |
| 2019 | William Kaelin, Peter Ratcliffe, Gregg Semenza (oxygen sensing) | Lithium-ion batteries, not biology |
| 2020 | Harvey Alter, Michael Houghton, Charles Rice (hepatitis C virus) | Emmanuelle Charpentier, Jennifer Doudna (genome editing) |
| 2021 | David Julius, Ardem Patapoutian (receptors for temperature and touch) | Benjamin List, David MacMillan (asymmetric organocatalysis) |
| 2022 | Svante Pääbo (extinct hominin genomes) | Carolyn Bertozzi, Morten Meldal, Barry Sharpless (click and bioorthogonal chemistry) |
| 2023 | Katalin Karikó, Drew Weissman (base modifications that made mRNA vaccines possible) | Quantum dots, used as labels in biology |
| 2024 | Victor Ambros, Gary Ruvkun (microRNA) | David Baker (protein design); Demis Hassabis, John Jumper (structure prediction) |
| 2025 | Mary Brunkow, Fred Ramsdell, Shimon Sakaguchi (peripheral immune tolerance, regulatory T cells) | Metal-organic frameworks, not biology |
| 2026 | Karl Deisseroth, Peter Hegemann, Georg Nagel (light-gated ion channels and optogenetics) | Henri Kagan, Kenso Soai (non-linear effects and autocatalysis in asymmetric synthesis, relevant to the origin of one-handed molecules) |

The 2026 prizes were announced on 5 October (Medicine) and 7 October (Chemistry). All rows were checked at the Nobel Prize API.

Other awards of 2025 and 2026:

- Lasker 2026. Basic: Emmanuel Mignot and Masashi Yanagisawa (orexin and narcolepsy). Clinical: Kunihiro Hattori, Takehisa Kitazawa and Tomoyuki Igawa (a two-target antibody for haemophilia A). Public service: Michael J. Fox.
- Lasker 2025. Basic: Dirk Görlich and Steven McKnight (low-complexity protein domains). Clinical: Michael Welsh, Jesús González and Paul Negulescu (cystic fibrosis triple therapy). Special achievement: Lucy Shapiro (bacterial cell biology).
- Breakthrough Prize in Life Sciences 2026. Jean Bennett, Katherine High and Albert Maguire (gene therapy for an inherited blindness); Stuart Orkin and Swee Lay Thein (BCL11A and fetal haemoglobin); Rosa Rademakers and Bryan Traynor (the most common genetic cause of ALS and frontotemporal dementia).
- Kavli Prize in Neuroscience 2026. Christine Holt, Kelsey Martin, Erin Schuman and Oswald Steward (protein synthesis at synapses and axons, far from the cell body).
- The Brain Prize 2026. David Ginty and Patrik Ernfors (the cell types behind touch and pain).
- Canada Gairdner 2026. Wolfgang Baumeister (cryo-electron tomography); Jeffery Kelly (tafamidis for transthyretin amyloidosis); Ruedi Aebersold, Matthias Mann and John Yates (proteomics). A Momentum Award went to Karen Maxwell (bacterial immunity).
- Shaw Prize 2026. Anne Dejean, Hugues de Thé and Zhu Chen (acute promyelocytic leukaemia, from mechanism to cure).

What this means for Biology 3.0. Give each prize from 2015 a one-page box, "what they measured and how", in the chapter where the idea is taught. The 2026 Medicine prize belongs in both the ion channel chapter and the neuroscience chapter. The 2026 Chemistry prize belongs in the origin of life chapter, with a small simulation of autocatalysis that amplifies one mirror form.

## 7.2 Structural biology, prediction and design

- Structure prediction. AlphaFold 2 (Jumper et al., Nature 596, 583 (2021)) and RoseTTAFold (Baek et al., Science 373, 871 (2021)) made single-chain prediction routine. AlphaFold 3 (Abramson et al., Nature 630, 493 (2024)) added nucleic acids, ligands and ions.
- Successors. We found no official AlphaFold 4. Isomorphic Labs published a technical report on its IsoDDE engine on 10 February 2026 [company]. Nobody outside can test it. Open models in the AlphaFold 3 class are Boltz-2, OpenFold3, Protenix and Chai-1 [secondary for the last three].
- The AlphaFold Database now holds complexes. EMBL-EBI added 1.7 million high-confidence homodimers in March 2026, and later heterodimers and viral protein complexes.
- Blind tests. In CASP16 no single-domain target had a wholly wrong fold. The hard cases are now complexes, antibodies, RNA and alternative states. The CASP17 meeting took place in Rome from 1 to 5 December 2026. We found no assessors' report.
- Cryo-electron microscopy reached atomic resolution in 2020 (Nakane et al., Nature 587, 152; Yip et al., Nature 587, 157). Experiment and prediction together gave a near-complete human nuclear pore scaffold (Mosalaganti et al., Science 376, eabm9506 (2022)).
- Cryo-electron tomography shows molecules inside cells. In situ maps now resolve respiratory supercomplexes in mitochondria (Zheng et al., Nature 631, 232 (2024)). A set of 1,829 tomograms of the alga Chlamydomonas is open in the CryoET Data Portal (Kelley et al., Molecular Cell 86, 213 (2026)).
- Design. ProteinMPNN (Dauparas et al., Science 378, 49 (2022)) and RFdiffusion (Watson et al., Nature 620, 1089 (2023)) design new sequences and folds. The state of the art is in a review from the Baker group (Yang et al., Nature 652, 1139 (2026)).

What this means for Biology 3.0. Teach three layers and keep them apart: a measured map, a model fitted to a map, and a prediction. Every structure figure needs a caption that says which one it is, with the confidence colours for predictions. The AlphaFold Database is an open source for figures. Check the licence on the page of each entry, because terms differ. The code of AlphaFold 3 has an Apache 2.0 licence, but its weights come with their own terms and are for certain non-commercial uses only.

## 7.3 Biochemistry and enzymology

- Designed enzymes. Lauko et al. designed serine hydrolases with kcat/KM up to 2.2 x 10^5 per molar per second, with crystal structures within 1 ångström of the design (Science 388, eadu2454 (2025)). RFdiffusion2 starts from the active site (Ahern et al., Nature Methods 23, 96 (2026)) and gave zinc metallohydrolases (Kim et al., Nature 649, 246 (2026)).
- The limit. The turnover number kcat of the designed hydrolases stays low, about 0.06 per second in a 2026 review [secondary]. Most natural enzymes are still far better, and design does not yet handle motion well.
- ATP synthase. Cryo-electron microscopy shows three main rotational states of the human enzyme, with a flexing central stalk (Lai et al., Molecular Cell 83 (2023)).
- Protein language models. ESM3 (Hayes et al., Science 387, 850 (2025)) produced a bright fluorescent protein with only 58% sequence identity to known ones.

What this means for Biology 3.0. The Michaelis-Menten chapter can use real design data: students compare kcat, KM and kcat/KM of a designed and a natural enzyme and see why one number is not enough. The derivation of the rate law is a good Lean target.

## 7.4 Chromatin, the 3D genome and transcription

- Loop extrusion. Loss of cohesin removes all loop domains (Rao et al., Cell 171, 305 (2017)). Single-molecule films show condensin (Ganji et al., Science 360, 102 (2018)) and human cohesin (Davidson et al., Science 366, 1338 (2019)) pulling DNA into loops. The structure of cohesin with CTCF explains the direction of loop anchors (Li et al., Nature 578, 472 (2020)).
- Loops are rare and short-lived. In living mouse stem cells one well-studied domain is fully looped only 3 to 6.5% of the time, and a loop lasts about 10 to 30 minutes (Gabriele et al., Science 376, 496 (2022)).
- Finer maps. Region Capture Micro-C finds small enhancer and promoter contacts that persist when loop extrusion is lost (Goel et al., Nature Genetics 55, 1048 (2023)).
- A new histone mark, lactylation, links metabolism to transcription (Zhang et al., Nature 574, 575 (2019)). How far it causes changes in gene activity, and how far it only follows them, is still a question (our reading, not a finding of the paper).

What this means for Biology 3.0. A one-dimensional loop extrusion model is a very good Go simulation: extruders bind, walk, stop at barriers and fall off, and the output is a contact map that students compare with real Hi-C data. Do not draw loops as fixed structures.

## 7.5 RNA biology and RNA medicine

- Nucleoside modification lets mRNA avoid innate sensors (Karikó et al., Immunity 23, 165 (2005)). This is the root of the mRNA vaccines and the 2023 prize.
- MicroRNA is the 2024 prize. The first microRNA came from the worm C. elegans, and the prize covers its role in gene regulation after transcription.
- RNA-guided systems go far beyond Cas9. CRISPR-associated transposons insert DNA (Klompe et al., Nature 571, 219 (2019)). Fanzor proteins are RNA-guided nucleases of eukaryotes (Saito et al., Nature 620, 660 (2023)). Bridge RNAs guide a recombinase that inserts, inverts or removes DNA (Durrant et al., Nature 630, 984 (2024)).
- RNA editing as medicine. WVE-006 aims to correct the alpha-1 antitrypsin message without a change to DNA. A review reports corrected protein at up to about 60% of the total [company data in a review].
- mRNA against cancer. A personal neoantigen vaccine primed long-lived CD8 T cells in pancreatic cancer (Sethna et al., Nature 639, 1042 (2025)). The phase 3 trial INTerpath-001 of intismeran with pembrolizumab in melanoma (1,137 patients) reported a hazard ratio of 0.58 for recurrence-free survival (95% interval 0.45 to 0.75) [company, no journal paper found].

What this means for Biology 3.0. Treat RNA as an actor and not only as a messenger. Put the whole central dogma chapter on one figure that has all the RNA classes and the RNA-guided systems.

## 7.6 Condensates

- HP1 forms liquid-like drops and helps to form heterochromatin (Larson et al., Nature 547, 236 (2017); Strom et al., Nature 547, 241 (2017)). Coactivators form condensates at super-enhancers (Sabari et al., Science 361, eaar3958 (2018)). The 2025 Lasker basic award honoured the low-complexity domains behind many of them.
- The caution. Many claims rest on overexpressed proteins or on a drug that also harms cells. McSwiggen et al. (Genes and Development 33, 1619 (2019)) and Alberti et al. (Cell 176, 419 (2019)) set out what a good test needs.

What this means for Biology 3.0. Teach phase separation with its real physics (Flory-Huggins free energy, a good Lean and Go topic). Then teach the list of tests that a claim in a living cell must pass.

## 7.7 Membranes, transport, cytoskeleton and motors

- Piezo1 structures show how a curved channel can sense force (Saotome et al., Nature 554, 481 (2018); Zhao et al., Nature 554, 487 (2018)).
- Lipids move in bulk through protein bridges of the VPS13 and ATG2 family at contacts between organelles (review: Melia and Reinisch, Journal of Cell Science 135, jcs259357 (2022)). Atg9 moves lipids between the two leaflets (Matoba et al., Nature Structural and Molecular Biology 27, 1185 (2020)).
- Dynein binds microtubules with dynactin and tandem adaptors (Chaaban and Carter, Nature 610, 212 (2022)). Whole axonemes can be modelled in atomic detail and link to human disease (Walton et al., Nature 618, 625 (2023)). MINFLUX microscopy follows single kinesins in living neurites (Wirth et al., Communications Biology 7, 661 (2024)).

What this means for Biology 3.0. Update the membrane chapter. Vesicles are not the only way to move lipids. A stepping-motor simulation (random walk with load) can be checked against published kinesin step data.

## 7.8 Cell cycle, senescence and ageing

- The restriction point is not a one-way gate, contrary to the textbook. All cycling cells leave the cycle if growth signals stop, unless they reach mitosis first (Cornwell et al., Nature 619, 363 (2023)).
- Removal of p16-positive cells lengthened median life in mice (Baker et al., Nature 530, 184 (2016)). A small randomised trial (31 people) of dasatinib with quercetin in fatty liver disease with fibrosis met its fibrosis endpoint, 47% against 7% (Koning et al., Nature Metabolism 8, 2523 (2026)). It is a proof of principle and not a treatment.
- The hallmarks of ageing were extended to twelve (López-Otín et al., Cell 186, 243 (2023)). DNA methylation clocks work across mammals (Lu et al., Nature Aging 3, 1144 (2023)). A clock predicts age. It does not show cause.
- Partial reprogramming improved signs of ageing in progeroid mice (Ocampo et al., Cell 167, 1719 (2016)). The first human data, from three patients with optic nerve disease treated with ER-100, came out on 8 October 2026 [company].

What this means for Biology 3.0. The cell cycle chapter needs a bistable switch model (two equations, a phase plane, a hysteresis curve) and the 2023 result that the decision can reverse. Keep all lifespan claims in a box "in mice" or "in people".

## 7.9 Signalling and metabolism

- A comparison of receptor structures gives activation maps for four classes of G-protein-coupled receptors. About 350 of these receptors serve two thirds of human hormones and one third of drugs (Hauser et al., NSMB 28, 879 (2021)).
- The mTORC1, TFEB, Rag and Ragulator complex on the lysosome explains how nutrient state selects targets (Cui et al., Nature 614, 572 (2023)).
- GDF15 acts through the receptor GFRAL in the hindbrain and lowers food intake (Yang et al., Nature Medicine 23, 1158 (2017); Emmerson et al., Nature Medicine 23, 1215 (2017)).
- Oxygen sensing through HIF and VHL (2019 prize) is the best worked example of a full signalling path, from gas to gene.

What this means for Biology 3.0. Use oxygen sensing and the insulin and incretin system as the two full case studies. Both have a clean mechanism, a drug and public data.

## 7.10 Genomics, atlases and virtual cells

- Complete genomes. T2T-CHM13 has 3.055 billion base pairs and adds nearly 200 million that were missing (Nurk et al., Science 376, 44 (2022)). The complete Y chromosome followed (Rhie et al., Nature 621, 344 (2023)).
- Pangenomes. The first human draft had 47 diploid assemblies (Liao et al., Nature 617, 312 (2023)). Release 2 has 460 haplotypes, over 99% of the common variation in a large US cohort, and thousands of complete chromosomes (HPRC2, July 2026) [preprint]. National pangenomes now appear, such as the Icelandic one (Holley et al., Nature 658, 421 (2026)).
- Population sequencing. UK Biobank has whole genomes of 490,640 people (Nature 645, 692 (2025)).
- Atlases. The whole mouse brain has 5,322 transcriptomic clusters (Yao et al., Nature 624, 317 (2023)). Mouse development has a single-cell time-lapse from gastrula to birth (Qiu et al., Nature 626, 1084 (2024)). Spatial maps add position (Chen et al., Cell 185, 1777 (2022)). The first full draft of the Human Cell Atlas is not out. The project now aims at spring 2027 [secondary].
- Perturb-seq at genome scale. Zhu et al. perturbed all expressed genes in 22 million primary human CD4 T cells from four donors (Cell 189, 6988 (2026)).
- Virtual cells. The programme was set out by Bunne et al. (Cell 187, 7045 (2024)). The model State beat its baselines on large sets (Adduri et al., Cell 189, 5914 (2026)). Against this, Ahlmann-Eltze, Huber and Anders found that none of seven deep learning models beat simple linear baselines (Nature Methods 22, 1657 (2025)).
- The Virtual Cell Challenge 2026 is a public test. On a scale where 0 is the mean of the context and 1 is a repeat of the experiment, the winner scored 0.44. Predictions were nearly the same for all cell lines, so the part that is special to each cell type was mostly missing. This is the organiser's own report (Arc Institute, 19 November 2026).

What this means for Biology 3.0. Use T2T-CHM13 as the human reference in all labs and explain GRCh38 as the older one that much clinical data still use. Teach the baseline first: in the perturb-seq lab, students must beat "predict the mean" before they use a neural network. State that a virtual cell does not yet exist.

## 7.11 Genome language models and AI in biology

- Evo 2 was trained on 9 trillion base pairs from all domains of life, with a context of 1 million tokens (Brixi et al., Nature 652, 1349 (2026)). It scores variants and writes genome-scale sequences. The weights are open.
- AlphaGenome reads 1 million base pairs and predicts thousands of tracks at up to one base pair. It equalled or beat other models in 25 of 26 variant tests (Avsec et al., Nature 649, 1206 (2026)). It covers human and mouse only.
- AlphaMissense scores all single amino acid changes in human proteins (Cheng et al., Science 381, eadg7492 (2023)).
- Genome language models designed bacteriophage genomes, and 16 were viable (King et al., 2025) [preprint].
- The limit. These models learn from sequence and assays. They do not show mechanism, and they do worse where data are sparse.

What this means for Biology 3.0. One chapter, "What a sequence model knows", with a small Markov model and a small convolution written from zero in Go. Teach how to test a model: held-out chromosomes, baselines and data leakage. Discuss biosecurity as a question of policy and give no protocol.

## 7.12 Genome editing and gene therapy

- Tools. Base editing (Komor et al., Nature 533, 420 (2016)), prime editing (Anzalone et al., Nature 576, 149 (2019)), epigenome editing (no change to the sequence) and RNA-guided recombinases.
- Approved. Casgevy edits a patient's own blood stem cells for sickle cell disease and beta thalassaemia (Frangoul et al., NEJM 390, 1649 (2024)). A 2026 review reports 45 of 45 evaluable sickle cell patients free of severe crises for at least 12 months and an extension to children from age 2 in the USA [secondary].
- In the body. Lonvo-z, one infusion for hereditary angioedema, cut attacks by 87% against placebo in 80 patients (Cohn et al., NEJM 395, 1471 (2026)). It is under FDA review with a decision date in March 2027. We found no approved in vivo CRISPR medicine as of December 2026.
- One patient, one medicine. A baby with CPS1 deficiency got a personal base editor in two infusions, at about 7 and 8 months of age (Musunuru et al., NEJM 392, 2235 (2025)). The paper asks for longer follow-up. The FDA then drafted a path for such cases [secondary].
- Epigenome editing. TUNE-401 silences hepatitis B virus DNA in a phase 1b/2a trial [company].
- Safety. 2026 brought reports of deaths in some editing and cell therapy trials, among them a child in China whose death became public only 16 months later [secondary]. Nature retracted the related mouse study of Chd3 base editing on 15 December 2026.

What this means for Biology 3.0. Teach editing with its risk: off-target change, bystander change, delivery, immune response and consent. Use the CPS1 case and the Chd3 case side by side in the ethics chapter. The handbook gives no medical advice, and each therapy box carries a date.

## 7.13 Synthetic biology

- Minimal cell. JCVI-syn3.0 has 531 kilobase pairs and 473 genes, and 149 of them had no known function in 2016 (Hutchison et al., Science 351, aad6253). A model now simulates the full cell cycle of its relative syn3A in space and time (Thornburg et al., Cell 189, 2582 (2026)). The code is public.
- Recoded genomes. Syn61 has 61 codons (Fredens et al., Nature 569, 514 (2019)). Syn57 replaces six sense codons and one stop codon across 4 megabases, and uses 55 codons for the 20 amino acids (Robertson et al., Science 390, eady4368 (2025)).
- Bottom-up cell. Gaut, Adamala, Engelhart and colleagues report a synthetic cell in a lipid vesicle with a 90 kilobase genome that grows, copies its genome and divides (July 2026) [preprint]. It needs purified ribosomes and feeding. The authors do not call it alive [secondary].
- Synthetic chromosomes. All yeast chromosomes of Sc2.0 have been made, but not yet joined in one strain. The Synthetic Human Genome project started in June 2025 with 10 million pounds from Wellcome for five years. Its first step was transfer of whole human chromosomes (Petris et al., Science 390, 1038 (2025)).
- Mirror life. Scientists still debate limits on work towards mirror-image cells. We found no binding rule.

What this means for Biology 3.0. The minimal cell is the best "whole system" of the handbook. Its gene list is short enough for a poster, and a reduced Go model of growth, replication and division can be compared with the published numbers (cycle of about 100 minutes). "What is alive?" gets its own page with syn3.0, the synthetic cell, viruses and the reduced archaeon Sukunaarchaeum [preprint].

## 7.14 Development, stem cells, organoids and regeneration

- Embryo models. Stem cells without egg or sperm formed models of a day-14 human embryo (Oldak et al., Nature 622, 562 (2023)). The ISSCR guidelines of 2025 ask for special review of all such models and forbid transfer to a uterus. A claim of a day-21 model is not peer reviewed [secondary].
- Neural organoids. A four-part assembloid joins sensory, spinal, thalamic and cortical tissue (Kim et al., Nature 642, 143 (2025)). Nature called in April 2026 for ethical limits before they are needed (652, 274).
- Cell therapy. Two early trials put stem cell derived dopamine neurons into people with Parkinson's disease (Sawamoto et al., Nature 641, 971; Tabar et al., Nature 641, 978 (2025)). Japan gave the first of these products, Amchepry, a conditional approval on 6 March 2026 on the basis of seven patients. Stem cell derived islets freed 10 of 12 people with type 1 diabetes from insulin at one year (Reichman et al., NEJM 393, 858 (2025)). They need immune suppression.
- Regeneration. In the axolotl, breakdown of retinoic acid (by the enzyme CYP26B1) sets where along the limb the new tissue takes itself to be, and so what it rebuilds (Duerr et al., Nature Communications 16, 4798 (2025)).
- Pig organs. Trials of gene-edited pig kidneys run in the USA (EXPAND, NCT06878560). We found no trial results. A pig liver replaced the liver of a brain-dead person for 11 days (Tao et al., Nature Biomedical Engineering (2026)).

What this means for Biology 3.0. Reaction-diffusion and positional information are the two simulations of this chapter, with the axolotl limb as the modern example. State the 14-day rule and how the rules changed, with dates. The planarian lab is safe and cheap at home. Vertebrate experiments are not for home.

## 7.15 Microbiology, archaea, phage defence, antibiotic resistance, microbiome

- Asgard archaea. The first culture (Imachi et al., Nature 577, 519 (2020)) has long protrusions. The branch point of eukaryotes is not settled. Zhang et al. place it outside Heimdallarchaeia, with an anaerobic ancestor (Nature 642, 990 (2025)). Appler et al. argue for oxygen use in that ancestor (Nature 652, 405 (2026)). JAMSTEC reported cultured Heimdallarchaeia that live without oxygen in October 2026 [press release].
- A new organelle. The nitroplast fixes nitrogen inside a marine alga (Coale et al., Science 384, 217 (2024)).
- Phage defence. Bacteria carry dozens of defence systems (Doron et al., Science 359, eaar4120 (2018)). Some share parts with human innate immunity, such as gasdermins (Johnson et al., Science 375, 221 (2022)) and pattern receptors of the STAND family (Gao et al., Science 377, eabm4096 (2022)). Phages answer with proteins that destroy the signals (Hobbs et al., Nature 605, 522 (2022)).
- Antibiotic resistance. In 2021, 1.14 million deaths were attributable to resistance and 4.71 million were associated with it. The forecast for 2050 is 1.91 million attributable deaths a year (Lancet 404, 1199 (2024)). WHO reported in October 2025 that one in six laboratory-confirmed infections in 2023 was resistant.
- New antibiotics. Zosurabalpin blocks lipopolysaccharide transport (Zampaloni et al., Nature 625, 566 (2024)). A phase 3 trial is planned or under way [secondary]. Machine learning found a new class (Wong et al., Nature 626, 177 (2024)) and designed new molecules (Krishnan et al., Cell 188, 5962 (2025)). We found no approved antibiotic that began as an AI find.
- Microbiome. A person has about 3.8 x 10^13 bacteria and 3.0 x 10^13 human cells, close to 1 to 1 (Sender, Fuchs and Milo, PLoS Biology 14, e1002533 (2016)). Several strong claims on tumour, blood and placenta microbes fell (see the last list of this section).

What this means for Biology 3.0. Draw the tree of life with a marked open branch at the origin of eukaryotes and update it each year. Teach the word pair "attributable" and "associated" with the resistance data. The microbiome chapter must start with contamination and negative controls. Home labs grow only yeast and food microbes and never test antibiotics on unknown bacteria.

## 7.16 Virology and pandemics, as concepts and public health

- Ebola. A large outbreak of Bundibugyo virus disease runs in the Democratic Republic of the Congo and is a public health emergency of international concern. WHO gave 13,346 confirmed cases and 6,678 deaths as of 14 December 2026 [WHO text seen in search excerpts].
- Measles. The USA had 9,210 confirmed cases in 2026 up to 17 December, against 2,289 in 2025 (CDC). The weekly count is rising fast, so any printed number is soon old. The country lost its elimination status on 17 November 2026.
- Influenza A(H5). The USA counts 76 confirmed human infections and three deaths since the start of 2024 (4 December 2026) [secondary for CDC data]. WHO rates the risk for the general public as low and knows of no sustained spread between people. Of 46 US patients of 2024, 45 had contact with poultry or dairy cows (Garg et al., NEJM 392, 843 (2025)).
- HIV prevention. Lenacapavir twice a year gave 0 infections among 2,134 women (Bekker et al., NEJM 391, 1179 (2024)). A second trial covered men and gender-diverse people (Kelley et al., NEJM 392, 1261 (2025)).
- Tuberculosis. The vaccine candidate M72/AS01E is in phase 3 with about 20,000 people. There is no result yet.

What this means for Biology 3.0. Teach R0, herd immunity and the final size equation with measles as the main example. All three are good Go and Lean topics. Use only public counts, print the date with each count, and keep the level at concept, history and public health. The handbook describes no work with dangerous agents.

## 7.17 Immunology and immunotherapy

- Regulatory T cells and FOXP3 (2025 prize) give the frame for tolerance, autoimmunity and transplants.
- CAR T cells against CD19 let all 15 people in a case series with severe autoimmune disease stop their immune-suppressing drugs (Müller et al., NEJM 390, 687 (2024)). None is approved for autoimmune disease yet. The first FDA decision is due in 2027 [secondary].
- CAR T cells made inside the body, with lipid nanoparticles, worked in mice and depleted B cells in monkeys (Hunter et al., Science 388, 1311 (2025)).
- Vaccines and the ageing brain. In Wales, eligibility for the shingles vaccine depended on the exact birth date. The vaccine lowered new dementia diagnoses by about 20% over seven years (Eyting et al., Nature 641, 438 (2025)).

What this means for Biology 3.0. The Wales study is the best real example of a natural experiment in all of medicine for a self-learner. Use it for the regression discontinuity lesson, with simulated data that have the published shape.

## 7.18 Cancer

- RAS can be hit. Daraxonrasib, a pill that binds active RAS, gave a median survival of 13.2 months against 6.7 with chemotherapy in 500 patients with treated metastatic pancreatic cancer (O'Reilly et al., NEJM 395, 325 (2026)). The FDA approved it on 26 August 2026.
- Checkpoint therapy (2018 prize) is standard care in many cancers, but many patients do not respond.
- Reproducibility. In a repeat of 50 experiments from 23 papers, the median effect was 85% smaller than in the first report (Errington et al., eLife 10, e71601 (2021)).

What this means for Biology 3.0. Teach cancer as evolution in a body, with a branching process simulation and real survival curves. Teach the hazard ratio with the daraxonrasib data (0.40). Put the Errington result next to every famous preclinical claim.

## 7.19 Human genetics

- Height. A study of 5.4 million people found 12,111 independent variants. They explain 40% of the variance in people of European ancestry and only 10 to 20% in others (Yengo et al., Nature 610, 704 (2022)).
- Missing heritability. With 347,630 whole genomes and 34 traits, common variants capture 68% and rare variants 20% of the pedigree heritability, so about 88% in sum (Wainschtein et al., Nature 649, 1219 (2026)). The study covers only people of European ancestry. A correction of 8 December 2026 replaces one extended data figure and leaves these numbers as they were.
- Limits of scores. Polygenic scores transfer poorly between groups. They can also mix genes with environment and family effects. A BMJ editorial of December 2026 calls embryo screening for complex traits scientifically and ethically dubious.

What this means for Biology 3.0. Heritability is the most misread word of biology. It needs a page of its own: it describes a population in an environment, it is not a share of one person, and it says nothing about differences between groups. A GWAS on simulated data with population structure shows false signals in ten lines of code.

## 7.20 GLP-1 medicines and metabolic disease

- Semaglutide lowered major heart events by 20% in 17,604 people with obesity and heart disease but no diabetes (Lincoff et al., NEJM 389, 2221 (2023)). Tirzepatide helps in sleep apnoea (Malhotra et al., NEJM 391, 1193 (2024)).
- Retatrutide, which acts on three receptors, gave a mean weight change of -25.0% at 80 weeks at the top dose, against -3.9% with placebo (Jastreboff et al., NEJM 395, 1781 (2026)). It is not approved. Press reports give a larger number, which comes from another way of analysis.
- Orforglipron, a pill that is not a peptide, got FDA approval for weight on 1 April 2026 and for type 2 diabetes in December 2026 [secondary].
- A clear negative. Oral semaglutide did not slow early Alzheimer's disease in two phase 3 trials (Cummings et al., Lancet 407, 2167 (2026)).

What this means for Biology 3.0. The glucose and insulin loop (minimal model, two or three equations) leads straight to this class of medicine. Show the failed Alzheimer trial with the same care as the successes. It teaches why observational data need a trial.

## 7.21 Neuroscience

- Fly connectomes. The female brain has 139,255 neurons and 5 x 10^7 synapses (Dorkenwald et al., Nature 634, 124 (2024)). The complete male central nervous system has 166,700 neurons and 11,710 types, with 289 male-specific and 71 female-specific types (Berg et al., Cell 189, 5504 (2026)). A second female dataset joins brain and nerve cord (Bates et al., Nature 656, 957 (2026)).
- Mouse volumes. MICrONS links activity of about 75,000 neurons with a reconstruction of more than 200,000 cells and 0.5 billion synapses (Nature 640, 435 (2025)). LICONN does connectomics with light microscopes (Tavakoli et al., Nature 642, 398 (2025)). No mammal has a full connectome.
- Brain-computer interfaces. Speech was decoded with a word error rate of 23.8% on a 125,000-word vocabulary (Willett et al., Nature 620, 1031 (2023)), and voice was made with almost no delay (Wairagkar et al., Nature 644, 145 (2025)). The FDA cleared a pivotal trial of the Neuralink implant in November 2026 [secondary]. We found no such implant approved for sale in the USA.
- Theories of consciousness. A preregistered test with 256 people challenged central claims of both integrated information theory and global neuronal workspace theory (Cogitate Consortium, Nature 642, 133 (2025)). Supporters of the workspace theory have replied in print.
- Neurodegeneration. The tau-lowering drug diranersen missed its primary endpoint in phase 2 (p = 0.21 for dose response, 416 people) but lowered tau. A phase 3 trial is planned [company]. The donanemab prevention trial should have its main data in 2027.
- Statistics. Links between brain scans and behaviour need thousands of people (Marek et al., Nature 603, 654 (2022)).

What this means for Biology 3.0. The fly connectome is open data. A lab can load a real subcircuit and run a rate model in Go. Teach Hodgkin-Huxley, then a cable, then a small real circuit. On consciousness, report the tests and declare no winner.

## 7.22 Sleep and circadian biology

- Orexin. Oveporexton replaces the missing signal in narcolepsy type 1. It raised the time that patients can stay awake in a quiet test by 14.3 to 19.8 minutes, with no gain on placebo (Dauvilliers et al., NEJM 395, 1166 (2026)). The FDA approved it on 5 August 2026.
- Sleep need. A mutation in the kinase gene Sik3 raises sleep need in mice (Funato et al., Nature 539, 378 (2016)). In flies, electron leak in the mitochondria of a few neurons acts as sleep pressure (Sarnataro et al., Nature 645, 722 (2025), with an author correction on 14 December 2026 for copy-paste errors in the source data of three extended data figures).
- Brain cleaning in sleep is disputed. One group reports slow vessel waves that drive it (Hauglund et al., Cell 188, 606 (2025)). Another finds less clearance in sleep (Miao et al., Nature Neuroscience 27, 1046 (2024)).

What this means for Biology 3.0. A clock model (delayed negative feedback, then a limit cycle, then a phase response curve) is one of the best simulations of the whole handbook. A home lab needs only a sleep diary and a light log. Present the brain-cleaning story as an open dispute, not as the known purpose of sleep.

## 7.23 Forty open problems

The last column says where the handbook can take a learner. "Sim" is a Go simulation, "Lean" is a proof, "Data" is a lab with public data, "Read" is a guided reading of a paper.

| No | Field | Open problem | State in December 2026 | Way in |
| --- | --- | --- | --- | --- |
| 1 | Structure | Predict all the states of a protein and how often each occurs, not one shape | Models give one or a few states | Sim: two-state folding |
| 2 | Structure | Predict binding strength from sequence | Models report progress, independent tests are few | Data: compare with measured values |
| 3 | Structure | Predict RNA structure as well as protein structure | CASP still lists RNA among the hard targets | Sim: base-pair folding by dynamic programming |
| 4 | Structure | See and name most proteins inside an intact cell | Tomography works for large complexes | Data: CryoET Data Portal |
| 5 | Enzymes | Design an enzyme as fast as a natural one for a multistep reaction | Good kcat/KM, low kcat | Data: Michaelis-Menten fits |
| 6 | Chromatin | How an enhancer picks its promoter and what contact does | Loops are rare, many small contacts do not need cohesin | Sim: loop extrusion |
| 7 | Chromatin | Which histone marks cause and which only follow | Epigenome editing allows causal tests | Read |
| 8 | RNA | Which long non-coding RNAs have a function | Few have firm genetic evidence | Data: conservation test |
| 9 | RNA | Deliver RNA medicines to tissue other than liver | Liver delivery works well, others are early | Read |
| 10 | Condensates | Which condensates matter because of phase separation itself | Strict tests in cells are rare | Sim, Lean: Flory-Huggins |
| 11 | Membranes | How cells build and keep the lipid make-up of each organelle | Bridge proteins are known, control is not | Sim: diffusion between compartments |
| 12 | Cytoskeleton | How many motors on one cargo share the work | Single motors are well measured | Sim: tug of war |
| 13 | Cell size | How a cell knows its size and when to divide | Adder, sizer and dilution models compete | Sim, Lean: adder converges |
| 14 | Ageing | Is there a common cause of ageing or many | Twelve hallmarks, no agreed root | Data: Gompertz fits |
| 15 | Ageing | Does a slower methylation clock mean a longer life | Clocks predict, cause is not shown | Data: build a small clock |
| 16 | Signalling | How a cell reads many signals through few shared paths | Dynamics carry information | Sim: pulses and channel capacity |
| 17 | Metabolism | What respiratory supercomplexes are for | Structures in cells are clear, gain is disputed | Read |
| 18 | Genomics | What most of the genome does, if anything | "Active" and "functional" are not the same | Data: conservation |
| 19 | Genomics | Tell the effect of a rare non-coding variant in one person | AlphaGenome helps, clinics need proof | Data: public variant sets |
| 20 | Virtual cell | Predict the response of an unseen cell type | Best score 0.44 where 1 is a repeat experiment | Data: beat the mean |
| 21 | Cell types | What a cell type is | Clusters depend on method and depth | Data: cluster one set twice |
| 22 | Genome models | Do sequence models learn rules or only statistics | Mixed evidence | Sim: Markov model against a grammar |
| 23 | Editing | Edit any tissue safely with one dose | Liver and blood lead, brain and muscle lag | Read |
| 24 | Editing | Insert a whole gene at a chosen place in human cells with high yield | Transposons and bridge RNAs are early | Read |
| 25 | Synthetic biology | Know the job of every gene in a minimal cell | The 2016 count was 149 unknown of 473 | Data: gene list of syn3.0 |
| 26 | Synthetic biology | Build a cell from parts that makes its own ribosomes | The 2026 synthetic cell needs supplied ribosomes | Sim: autocatalytic growth |
| 27 | Development | How an embryo keeps its proportions when its size changes | Gradient scaling has several models | Sim: scaled gradient |
| 28 | Development | How close embryo models are to embryos, and what limits are right | Day-14 models exist, rules changed in 2025 | Read, ethics |
| 29 | Regeneration | Why some animals regrow limbs and mammals do not | Retinoic acid breakdown sets position in axolotl | Sim: positional information |
| 30 | Origin of eukaryotes | Which Asgard lineage, and with or without oxygen | Papers of 2025 and 2026 disagree | Data: small tree inference |
| 31 | Phage defence | What most defence systems sense and how phages answer | Dozens of systems, few triggers known | Sim: arms race |
| 32 | Resistance | New antibiotic classes for Gram-negative bacteria | Zosurabalpin leads, few others | Sim: selection in a dose gradient |
| 33 | Microbiome | Which microbes cause a disease and which only mark it | Few causal results in people | Data: contamination controls |
| 34 | Immunology | Restore tolerance to one antigen without general suppression | CAR T cells reset B cells, regulatory cells are in trials | Read |
| 35 | Cancer | Why resistance to targeted medicine returns and how to delay it | RAS can be hit, relapse is still the rule | Sim: branching process |
| 36 | Human genetics | Scores that work in all populations | Height: 40% against 10 to 20% | Sim: GWAS with structure |
| 37 | Metabolic disease | Why weight returns after treatment stops, and who responds | Strong medicines, unclear set point | Sim: energy balance |
| 38 | Neuroscience | From a wiring diagram to activity and behaviour | Full fly connectomes, no complete dynamic model | Sim: fly subcircuit |
| 39 | Neuroscience | What brain processes give conscious experience | A fair test hurt both main theories | Read |
| 40 | Sleep | Why all animals with a brain need sleep | Mitochondria, synapse and cleaning ideas compete | Sim: two-process model |

Programmes and trials to watch in 2027 and later: first draft of the Human Cell Atlas (spring 2027), journal version of the second human pangenome, FDA decision on lonvo-z (March 2027), main data of the donanemab prevention trial (2027), M72/AS01E tuberculosis vaccine, EXPAND pig kidney trial, consolidation of the synthetic yeast genome, Synthetic Human Genome project (to 2030), and the next Virtual Cell Challenge.

## 7.24 Claims that were later retracted

Each row was checked against the retraction record in Europe PMC or Crossref, unless marked.

| Claim | First paper | What happened | How to handle it |
| --- | --- | --- | --- |
| Acid or pressure turns body cells into stem cells (STAP) | Obokata, Nature 2014 | Retracted July 2014 (Nature 511, 112) | Case study in image checks and replication |
| A protein, NgAgo, edits genomes with DNA guides | Gao, Nature Biotechnology 34, 768 (2016) | Retracted August 2017 after others could not repeat it | Case study in replication |
| Adult marrow cells with embryonic-like powers (MAPC) | Jiang, Nature 2002 | Retracted June 2024 (Nature 630, 1020) | Do not cite for plasticity |
| A specific amyloid assembly, Aβ*56, causes memory loss | Lesné, Nature 440, 352 (2006) | Retracted 24 June 2024 | Keep apart from the wider amyloid evidence, which does not rest on it |
| Bacteria that use arsenic in place of phosphorus | Wolfe-Simon, Science 332, 1163 (2011) | Two 2012 studies found the opposite. Science retracted it on 24 July 2025. The authors disagree, and no misconduct is alleged | Case study in extraordinary claims |
| CCR5-Δ32 shortens life | Wei and Nielsen, Nature Medicine 25, 909 (2019) | Retracted 2019, genotyping bias | Case study in biobank artefacts |
| Hydroxychloroquine clears SARS-CoV-2 | Gautret, International Journal of Antimicrobial Agents 2020 | Retracted December 2024 | Case study in trial design |
| Hydroxychloroquine harms patients, from a "Surgisphere" database | Mehra, Lancet 2020 | Retracted June 2020 | Case study in data audit. Both sides of a debate can be wrong |
| Each cancer has its own microbe signature in blood and tissue | Poore, Nature 2020 | Data errors shown by Gihawi (mBio 2023). Retracted 2024 (Nature 631, 694) | Data lab on contamination |
| Base editing of Chd3 rescues behaviour in mice | Yang, Nature 651, 785 (2026) | Expression of concern July 2026, retracted 15 December 2026. Two authors disagree | Case study in ethics and off-target reports |

## 7.25 Claims that were weakened or are in dispute

- "Bacteria outnumber human cells ten to one." The better estimate is about 1 to 1 (Sender 2016).
- "The healthy placenta has a microbiome." Controls show contamination (de Goffau et al., Nature 572, 329 (2019)).
- "Healthy blood has a core microbiome." A study of 9,770 healthy people found no species in 84% of them (Tan et al., Nature Microbiology 8, 973 (2023)).
- "80% of the genome is functional." The figure counted biochemical activity. Critics reject this use of the word function (Graur et al., Genome Biology and Evolution 5, 578 (2013)).
- "DNA 6mA is an epigenetic mark in animals and plants." Bacteria in the sample explain most of the signal in insects and plants (Kong et al., Science 375, 515 (2022)).
- "One gene, such as the serotonin transporter gene, causes depression with stress." Large samples give no support (Border et al., American Journal of Psychiatry 176, 376 (2019)).
- "Depression is a lack of serotonin." An umbrella review found no consistent evidence (Moncrieff et al., Molecular Psychiatry 28, 3243 (2023)). The review itself drew strong replies. This does not say that antidepressants do not work.
- "Selection made northern Europeans taller", from polygenic scores. The signal was mostly uncorrected population structure (Berg et al. and Sohail et al., eLife 8 (2019)).
- "New neurons form all through adult human life in the hippocampus." Sorrells et al. found none in adults (Nature 555, 377 (2018)). Dumitru et al. found dividing progenitors (Science 389, 58 (2025)). Not settled.
- "Sleep washes the brain." See 7.22. Not settled.
- "The restriction point is a point of no return." Challenged in 2023, see 7.8.
- "CTCF loops are stable." They are rare and brief, see 7.4.
- "It is a condensate, so phase separation is its function." See 7.6.
- "Brain scans of a few dozen people link regions to personality or skill." Such studies mostly do not replicate (Marek 2022).
- "Brains hold a spoonful of plastic." The 2025 study (Nihart et al., Nature Medicine 31, 1114) was corrected, and other chemists question the method, since fat can mimic polyethylene [secondary for the critique].
- "RNA on the cell surface carries sugars" (glycoRNA, Flynn et al., Cell 184, 3109 (2021)). The paper got a correction in 2025. The link between RNA and glycan needs care.
- "Foundation models predict what a gene knockdown does." In 2025 none of those tested beat simple baselines. In 2026 the best were far from a repeat experiment.
- "Preclinical cancer findings are solid if the journal is famous." Median effects shrank by 85% on repeat (Errington 2021).
- "GLP-1 medicines protect against Alzheimer's disease." Two phase 3 trials were negative (Cummings 2026).
- "AI designed an enzyme as good as nature." True for some numbers and not for turnover.

What this means for Biology 3.0. First, add a machine check. Crossref records retractions, corrections and expressions of concern in the field "updated-by" of each DOI, with Retraction Watch data. The build can query every DOI in the handbook once a month and fail when a cited paper changes state. Second, give the retracted claims their own chapter, "How biology corrects itself", since they teach controls, contamination, sample size and data audit better than any rule. Third, put a status line on each research box: settled, supported, disputed or retracted, with the date of the last check.

## Sources

The number in front is the subsection that the source supports. The title and journal of each DOI, and any later notice on it, come from the Crossref record as read on 22 December 2026. Papers without a label are the primary source of the number in the text.

- 7.1: https://api.nobelprize.org/2.1/laureates , all Nobel laureates and motivations, 2015 to 2026
- 7.1: https://laskerfoundation.org/winners/2026-winners/ , Lasker Awards 2026
- 7.1: https://www.eurekalert.org/news-releases/1098016 , Lasker Awards 2025
- 7.1: https://breakthroughprize.org/News/98 , Breakthrough Prizes 2026
- 7.1: https://www.eurekalert.org/news-releases/1131723 , Kavli Prizes 2026
- 7.1: https://lundbeckfonden.com/news/the-worlds-largest-brain-research-prize-awarded-groundbreaking-discoveries-on-how-we-sense , The Brain Prize 2026 (search excerpt)
- 7.1: https://www.gairdner.org/resource-hub/2026-canada-gairdner-award-winners , Canada Gairdner Awards 2026
- 7.1: https://www.shawprize.org/en/media/news/announcement-press-conference-2026-press-release , Shaw Prize 2026
- 7.2: https://www.isomorphiclabs.com/articles/the-isomorphic-labs-drug-design-engine-unlocks-a-new-frontier , IsoDDE technical report [company]
- 7.2: https://raw.githubusercontent.com/google-deepmind/alphafold3/main/WEIGHTS_TERMS_OF_USE.md , AlphaFold 3 weights, non-commercial terms
- 7.2: https://pmc.ncbi.nlm.nih.gov/articles/PMC12262699/ , Boltz-2
- 7.2: https://pmc.ncbi.nlm.nih.gov/articles/PMC12750037/ , CASP16 results
- 7.2: https://predictioncenter.org/casp17/doc/CASP17_Poster_book.pdf , CASP17 meeting
- 7.2: https://www.embl.org/news/science-technology/first-complexes-alphafold-database/ , homodimers in the AlphaFold Database
- 7.2: https://phys.org/news/2026-09-alphafold-database-viral-protein-complexes.html , viral complexes in the AlphaFold Database
- 7.2: https://doi.org/10.1038/s41586-021-03819-2 , Jumper et al., Highly accurate protein structure prediction with AlphaFold, Nature
- 7.2: https://doi.org/10.1126/science.abj8754 , Baek et al., Accurate prediction of protein structures and interactions using a three-track neural network, Science
- 7.2: https://doi.org/10.1038/s41586-024-07487-w , Abramson et al., Accurate structure prediction of biomolecular interactions with AlphaFold 3, Nature. Has an addendum on record
- 7.2: https://doi.org/10.1038/s41586-020-2829-0 , Nakane et al., Single-particle cryo-EM at atomic resolution, Nature
- 7.2: https://doi.org/10.1038/s41586-020-2833-4 , Yip et al., Atomic-resolution protein structure determination by cryo-EM, Nature
- 7.2: https://doi.org/10.1126/science.abm9506 , Mosalaganti et al., AI-based structure prediction empowers integrative structural analysis of human nuclear pores, Science
- 7.2: https://doi.org/10.1038/s41586-024-07488-9 , Zheng et al., High-resolution in situ structures of mammalian respiratory supercomplexes, Nature
- 7.2: https://doi.org/10.1016/j.molcel.2025.11.029 , Kelley et al., Toward community-driven visual proteomics with large-scale cryo-electron tomography of Chlamydomonas reinhardtii, Molecular Cell
- 7.2: https://doi.org/10.1126/science.add2187 , Dauparas et al., Robust deep learning-based protein sequence design using ProteinMPNN, Science
- 7.2: https://doi.org/10.1038/s41586-023-06415-8 , Watson et al., De novo design of protein structure and function with RFdiffusion, Nature
- 7.2: https://doi.org/10.1038/s41586-026-10328-7 , Yang et al., The past, present and future of de novo protein design, Nature
- 7.3: https://www.sciencedirect.com/science/article/pii/S0959440X26000345 , 2026 review with the kcat of designed enzymes [secondary]
- 7.3: https://doi.org/10.1126/science.adu2454 , Lauko et al., Computational design of serine hydrolases, Science
- 7.3: https://doi.org/10.1038/s41592-025-02975-x , Ahern et al., Atom-level enzyme active site scaffolding using RFdiffusion2, Nature Methods
- 7.3: https://doi.org/10.1038/s41586-025-09746-w , Kim et al., Computational design of metallohydrolases, Nature
- 7.3: https://doi.org/10.1016/j.molcel.2023.04.029 , Lai et al., Structure of the human ATP synthase, Molecular Cell
- 7.3: https://doi.org/10.1126/science.ads0018 , Hayes et al., Simulating 500 million years of evolution with a language model, Science
- 7.4: https://doi.org/10.1016/j.cell.2017.09.026 , Rao et al., Cohesin Loss Eliminates All Loop Domains, Cell
- 7.4: https://doi.org/10.1126/science.aar7831 , Ganji et al., Real-time imaging of DNA loop extrusion by condensin, Science
- 7.4: https://doi.org/10.1126/science.aaz3418 , Davidson et al., DNA loop extrusion by human cohesin, Science
- 7.4: https://doi.org/10.1038/s41586-019-1910-z , Li et al., The structural basis for cohesin-CTCF-anchored loops, Nature
- 7.4: https://doi.org/10.1126/science.abn6583 , Gabriele et al., Dynamics of CTCF- and cohesin-mediated chromatin looping revealed by live-cell imaging, Science
- 7.4: https://doi.org/10.1038/s41588-023-01391-1 , Goel et al., Region Capture Micro-C reveals coalescence of enhancers and promoters into nested microcompartments, Nature Genetics
- 7.4: https://doi.org/10.1038/s41586-019-1678-1 , Zhang et al., Metabolic regulation of gene expression by histone lactylation, Nature
- 7.5: https://pmc.ncbi.nlm.nih.gov/articles/PMC13635509/ , review with the WVE-006 data
- 7.5: https://www.merck.com/news/merck-and-moderna-will-present-results-from-landmark-phase-3-interpath-001-trial-for-intismeran-autogene-plus-keytruda-pembrolizumab-at-esmo-2026-presidential-symposium/ , INTerpath-001 [company]
- 7.5: https://doi.org/10.1016/j.immuni.2005.06.008 , Karikó et al., Suppression of RNA Recognition by Toll-like Receptors: The Impact of Nucleoside Modification and the Evolutionary Origin of RNA, Immunity
- 7.5: https://doi.org/10.1038/s41586-019-1323-z , Klompe et al., Transposon-encoded CRISPR-Cas systems direct RNA-guided DNA integration, Nature
- 7.5: https://doi.org/10.1038/s41586-023-06356-2 , Saito et al., Fanzor is a eukaryotic programmable RNA-guided endonuclease, Nature
- 7.5: https://doi.org/10.1038/s41586-024-07552-4 , Durrant et al., Bridge RNAs direct programmable recombination of target and donor DNA, Nature
- 7.5: https://doi.org/10.1038/s41586-024-08508-4 , Sethna et al., RNA neoantigen vaccines prime long-lived CD8+ T cells in pancreatic cancer, Nature
- 7.6: https://doi.org/10.1038/nature22822 , Larson et al., Liquid droplet formation by HP1α suggests a role for phase separation in heterochromatin, Nature
- 7.6: https://doi.org/10.1038/nature22989 , Strom et al., Phase separation drives heterochromatin domain formation, Nature
- 7.6: https://doi.org/10.1126/science.aar3958 , Sabari et al., Coactivator condensation at super-enhancers links phase separation and gene control, Science
- 7.6: https://doi.org/10.1101/gad.331520.119 , McSwiggen et al., Evaluating phase separation in live cells: diagnosis, caveats, and functional consequences, Genes and Development
- 7.6: https://doi.org/10.1016/j.cell.2018.12.035 , Alberti et al., Considerations and Challenges in Studying Liquid-Liquid Phase Separation and Biomolecular Condensates, Cell
- 7.7: https://doi.org/10.1038/nature25453 , Saotome et al., Structure of the mechanically activated ion channel Piezo1, Nature. Has a correction on record
- 7.7: https://doi.org/10.1038/nature25743 , Zhao et al., Structure and mechanogating mechanism of the Piezo1 channel, Nature. Has a correction on record
- 7.7: https://doi.org/10.1242/jcs.259357 , Melia et al., A possible role for VPS13-family proteins in bulk lipid transfer, membrane expansion and organelle biogenesis, Journal of Cell Science
- 7.7: https://doi.org/10.1038/s41594-020-00518-w , Matoba et al., Atg9 is a lipid scramblase that mediates autophagosomal membrane expansion, Nature Structural and Molecular Biology. Has a correction on record
- 7.7: https://doi.org/10.1038/s41586-022-05186-y , Chaaban et al., Structure of dynein-dynactin on microtubules shows tandem adaptor binding, Nature. Has a correction on record
- 7.7: https://doi.org/10.1038/s41586-023-06140-2 , Walton et al., Axonemal structures reveal mechanoregulatory and disease mechanisms, Nature
- 7.7: https://doi.org/10.1038/s42003-024-06358-4 , Wirth et al., Uncovering kinesin dynamics in neurites with MINFLUX, Communications Biology
- 7.8: https://www.lifebiosciences.com/life-biosciences-announces-first-in-human-data-from-ongoing-phase-1-trial-evaluating-er-100-in-optic-neuropathies/ , ER-100 first human data [company]
- 7.8: https://doi.org/10.1038/s41586-023-06274-3 , Cornwell et al., Loss of CDK4/6 activity in S/G2 phase leads to cell cycle reversal, Nature. Has a correction on record
- 7.8: https://doi.org/10.1038/nature16932 , Baker et al., Naturally occurring p16Ink4a-positive cells shorten healthy lifespan, Nature
- 7.8: https://doi.org/10.1038/s42255-026-01643-4 , Koning et al., Senolytics dasatinib and quercetin in metabolic dysfunction-associated steatohepatitis: a proof-of-principle randomized, controlled trial, Nature Metabolism
- 7.8: https://doi.org/10.1016/j.cell.2022.11.001 , López-Otín et al., Hallmarks of aging: An expanding universe, Cell
- 7.8: https://doi.org/10.1038/s43587-023-00462-6 , Lu et al., Universal DNA methylation age across mammalian tissues, Nature Aging. Has a correction on record
- 7.8: https://doi.org/10.1016/j.cell.2016.11.052 , Ocampo et al., In Vivo Amelioration of Age-Associated Hallmarks by Partial Reprogramming, Cell
- 7.9: https://doi.org/10.1038/s41594-021-00674-7 , Hauser et al., GPCR activation mechanisms across classes and macro/microscales, Nature Structural and Molecular Biology
- 7.9: https://doi.org/10.1038/s41586-022-05652-7 , Cui et al., Structure of the lysosomal mTORC1-TFEB-Rag-Ragulator megacomplex, Nature
- 7.9: https://doi.org/10.1038/nm.4394 , Yang et al., GFRAL is the receptor for GDF15 and is required for the anti-obesity effects of the ligand, Nature Medicine
- 7.9: https://doi.org/10.1038/nm.4393 , Emmerson et al., The metabolic effects of GDF15 are mediated by the orphan receptor GFRAL, Nature Medicine
- 7.10: https://arcinstitute.org/news/virtual-cell-challenge-2026-wrap-up , Virtual Cell Challenge 2026 scores and limits
- 7.10: https://www.asbmb.org/asbmb-today/science/100126/human-cell-atlas-global-effort-map-human-body , date of the Human Cell Atlas draft [secondary]
- 7.10: https://doi.org/10.1126/science.abj6987 , Nurk et al., The complete sequence of a human genome, Science
- 7.10: https://doi.org/10.1038/s41586-023-06457-y , Rhie et al., The complete sequence of a human Y chromosome, Nature
- 7.10: https://doi.org/10.1038/s41586-023-05896-x , Liao et al., A draft human pangenome reference, Nature
- 7.10: https://doi.org/10.64898/2026.07.21.739710 , Lucas et al., HPRC2: A human pangenome reference with near-complete coverage of common genetic variation [preprint]
- 7.10: https://doi.org/10.1038/s41586-026-10924-7 , Holley et al., An Icelandic pangenome reference, Nature
- 7.10: https://doi.org/10.1038/s41586-025-09272-9 , The UK Biobank Whole-Genome Sequencing Consortium, Whole-genome sequencing of 490,640 UK Biobank participants, Nature
- 7.10: https://doi.org/10.1038/s41586-023-06812-z , Yao et al., A high-resolution transcriptomic and spatial atlas of cell types in the whole mouse brain, Nature
- 7.10: https://doi.org/10.1038/s41586-024-07069-w , Qiu et al., A single-cell time-lapse of mouse prenatal development from gastrula to birth, Nature
- 7.10: https://doi.org/10.1016/j.cell.2022.04.003 , Chen et al., Spatiotemporal transcriptomic atlas of mouse organogenesis using DNA nanoball-patterned arrays, Cell
- 7.10: https://doi.org/10.1016/j.cell.2026.08.002 , Zhu et al., Genome-scale perturb-seq in primary human CD4+ T cells maps context-specific regulators of T cell programs and human immune traits, Cell
- 7.10: https://doi.org/10.1016/j.cell.2024.11.015 , Bunne et al., How to build the virtual cell with artificial intelligence: Priorities and opportunities, Cell
- 7.10: https://doi.org/10.1016/j.cell.2026.07.052 , Adduri et al., Predicting cellular responses to perturbation across diverse contexts with State, Cell
- 7.10: https://doi.org/10.1038/s41592-025-02772-6 , Ahlmann-Eltze et al., Deep-learning-based gene perturbation effect prediction does not yet outperform simple linear baselines, Nature Methods
- 7.11: https://github.com/arcinstitute/evo2 , Evo 2 code and weights
- 7.11: https://doi.org/10.1038/s41586-026-10176-5 , Brixi et al., Genome modelling and design across all domains of life with Evo 2, Nature
- 7.11: https://doi.org/10.1038/s41586-025-10014-0 , Avsec et al., Advancing regulatory variant effect prediction with AlphaGenome, Nature
- 7.11: https://doi.org/10.1126/science.adg7492 , Cheng et al., Accurate proteome-wide missense variant effect prediction with AlphaMissense, Science
- 7.11: https://doi.org/10.1101/2025.09.12.675911 , King et al., Generative design of novel bacteriophages with genome language models [preprint]
- 7.12: https://crisprmedicinenews.com/news/cmn-special-2026-in-review-part-1-of-2/ , trial and approval news of 2026, deaths in trials [secondary]
- 7.12: https://tunetx.com/tune-therapeutics-presents-positive-phase-1b-2a-proof-of-concept-data-on-tune-401-a-first-in-class-epigenetic-silencer-for-patients-with-hepatitis-b-at-easl-2026/ , TUNE-401 [company]
- 7.12: https://doi.org/10.1038/nature17946 , Komor et al., Programmable editing of a target base in genomic DNA without double-stranded DNA cleavage, Nature
- 7.12: https://doi.org/10.1038/s41586-019-1711-4 , Anzalone et al., Search-and-replace genome editing without double-strand breaks or donor DNA, Nature
- 7.12: https://doi.org/10.1056/nejmoa2309676 , Frangoul et al., Exagamglogene Autotemcel for Severe Sickle Cell Disease, New England Journal of Medicine
- 7.12: https://doi.org/10.1056/nejmoa2600931 , Cohn et al., Lonvoguran Ziclumeran - In Vivo CRISPR Gene Editing in Hereditary Angioedema, New England Journal of Medicine
- 7.12: https://doi.org/10.1056/nejmoa2504747 , Musunuru et al., Patient-Specific In Vivo Gene Editing to Treat a Rare Genetic Disease, New England Journal of Medicine
- 7.13: https://github.com/Luthey-Schulten-Lab/Minimal_Cell_4DWCM , code of the 4D minimal cell model
- 7.13: https://twin-cities.umn.edu/news-events/worlds-first-synthetic-cell-complete-life-cycle-could-revolutionize-biological , synthetic cell, press release of the university
- 7.13: https://wellcome.org/insights/articles/new-project-pioneer-principles-human-genome-synthesis , Synthetic Human Genome project, money and term
- 7.13: https://www2.mrc-lmb.cam.ac.uk/transplant-of-human-chromosomes-marks-first-step-in-genome-synthesis-project/ , first step of that project
- 7.13: https://www.technologyreview.com/2026/04/15/1135197/synthetic-mirror-life-microbes-kill-us-all/ , mirror life debate [secondary]
- 7.13: https://doi.org/10.1126/science.aad6253 , Hutchison et al., Design and synthesis of a minimal bacterial genome, Science
- 7.13: https://doi.org/10.1016/j.cell.2026.02.009 , Thornburg et al., Bringing the genetically minimal cell to life on a computer in 4D, Cell. Has a correction on record
- 7.13: https://doi.org/10.1038/s41586-019-1192-5 , Fredens et al., Total synthesis of Escherichia coli with a recoded genome, Nature
- 7.13: https://doi.org/10.1126/science.ady4368 , Robertson et al., Escherichia coli with a 57-codon genetic code, Science
- 7.13: https://doi.org/10.64898/2026.07.01.735724 , Gaut et al., A Chemically Defined Synthetic Cell Capable Of Growth And Replication [preprint]
- 7.13: https://doi.org/10.1002/yea.70026 , Archer et al., One Yeast, Sixteen Synthetic Chromosomes, Infinite Possibilities, Yeast
- 7.13: https://doi.org/10.1126/science.adv9797 , Petris et al., High-fidelity human chromosome transfer and elimination, Science
- 7.13: https://doi.org/10.1101/2025.05.02.651781 , Harada et al., A cellular entity retaining only its replicative core: Hidden archaeal lineage with an ultra-reduced genome [preprint]
- 7.14: https://pmc.ncbi.nlm.nih.gov/articles/PMC12181966/ , ISSCR 2025 guidance on embryo models
- 7.14: https://undark.org/2026/09/25/brain-trust-model-embryos/ , claim of a day-21 model [secondary]
- 7.14: https://www.nature.com/articles/d41586-026-01021-w , Nature editorial on neural organoids
- 7.14: https://www.sumitomo-pharma.com/news/20260306.html , Amchepry approval in Japan
- 7.14: https://pmc.ncbi.nlm.nih.gov/articles/PMC13525214/ , pig kidney trials
- 7.14: https://doi.org/10.1038/s41586-023-06604-5 , Oldak et al., Complete human day 14 post-implantation embryo models from naive ES cells, Nature
- 7.14: https://doi.org/10.1038/s41586-025-08808-3 , Kim et al., Human assembloid model of the ascending neural sensory pathway, Nature
- 7.14: https://doi.org/10.1038/s41586-025-08700-0 , Sawamoto et al., Phase I/II trial of iPS-cell-derived dopaminergic cells for Parkinson’s disease, Nature
- 7.14: https://doi.org/10.1038/s41586-025-08845-y , Tabar et al., Phase I trial of hES cell-derived dopaminergic neurons for Parkinson’s disease, Nature
- 7.14: https://doi.org/10.1056/nejmoa2506549 , Reichman et al., Stem Cell-Derived, Fully Differentiated Islets for Type 1 Diabetes, New England Journal of Medicine
- 7.14: https://doi.org/10.1038/s41467-025-59497-5 , Duerr et al., Retinoic acid breakdown is required for proximodistal positional identity during axolotl limb regeneration, Nature Communications
- 7.14: https://doi.org/10.1038/s41551-026-01797-2 , Tao et al., Orthotopic liver xenotransplantation from gene-modified pig to decedent human, Nature Biomedical Engineering
- 7.15: https://www.jamstec.go.jp/e/about/press_release/20261029/ , cultured Heimdallarchaeia [press release]
- 7.15: https://www.paho.org/en/news/13-10-2025-who-warns-widespread-resistance-common-antibiotics-worldwide , one in six infections resistant
- 7.15: https://www.cidrap.umn.edu/antimicrobial-stewardship/roche-launch-phase-3-trial-new-antibiotic-targeting-acinetobacter , zosurabalpin phase 3 plan [secondary]
- 7.15: https://doi.org/10.1038/s41586-019-1916-6 , Imachi et al., Isolation of an archaeon at the prokaryote-eukaryote interface, Nature
- 7.15: https://doi.org/10.1038/s41586-025-08955-7 , Zhang et al., Deep origin of eukaryotes outside Heimdallarchaeia within Asgardarchaeota, Nature
- 7.15: https://doi.org/10.1038/s41586-026-10128-z , Appler et al., Oxygen metabolism in descendants of the archaeal-eukaryotic ancestor, Nature
- 7.15: https://doi.org/10.1126/science.adk1075 , Coale et al., Nitrogen-fixing organelle in a marine alga, Science
- 7.15: https://doi.org/10.1126/science.aar4120 , Doron et al., Systematic discovery of antiphage defense systems in the microbial pangenome, Science
- 7.15: https://doi.org/10.1126/science.abj8432 , Johnson et al., Bacterial gasdermins reveal an ancient mechanism of cell death, Science
- 7.15: https://doi.org/10.1126/science.abm4096 , Gao et al., Prokaryotic innate immunity through pattern recognition of conserved viral proteins, Science
- 7.15: https://doi.org/10.1038/s41586-022-04716-y , Hobbs et al., Phage anti-CBASS and anti-Pycsar nucleases subvert bacterial immunity, Nature
- 7.15: https://doi.org/10.1016/s0140-6736(24)01867-1 , Naghavi et al., Global burden of bacterial antimicrobial resistance 1990-2021: a systematic analysis with forecasts to 2050, The Lancet
- 7.15: https://doi.org/10.1038/s41586-023-06873-0 , Zampaloni et al., A novel antibiotic class targeting the lipopolysaccharide transporter, Nature. Has a correction on record
- 7.15: https://doi.org/10.1038/s41586-023-06887-8 , Wong et al., Discovery of a structural class of antibiotics with explainable deep learning, Nature
- 7.15: https://doi.org/10.1016/j.cell.2025.07.033 , Krishnan et al., A generative deep learning approach to de novo antibiotic design, Cell
- 7.15: https://doi.org/10.1371/journal.pbio.1002533 , Sender et al., Revised Estimates for the Number of Human and Bacteria Cells in the Body, PLOS Biology
- 7.16: https://www.who.int/news/item/17-12-2026-who-director-general-returns-to-the-democratic-republic-of-the-congo-to-stress-need-for-peace-to-support-the-fight-against-ebola , Ebola counts of 14 December 2026 (search excerpt)
- 7.16: https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON636 , Ebola outbreak notice
- 7.16: https://www.cdc.gov/measles/data-research/index.html , US measles counts of 17 December 2026
- 7.16: https://www.paho.org/en/news/17-11-2026-paho-urges-countries-step-efforts-stop-measles-outbreaks-and-move-towards , measles elimination status, 17 November 2026 (search excerpt)
- 7.16: https://www.who.int/emergencies/disease-outbreak-news/item/2026-DON629 , influenza A(H5) risk level
- 7.16: https://globalhealthreports.health.ny.gov/sites/default/files/2026-12/Global%20Health%20Update%2012.10.26%20-%20Final.pdf , 76 US cases and three deaths [secondary]
- 7.16: https://www.treatmentactiongroup.org/wp-content/uploads/2026/10/TB-Vaccine-Pipeline-Report-2026.pdf , M72/AS01E phase 3
- 7.16: https://doi.org/10.1056/nejmoa2414610 , Garg et al., Highly Pathogenic Avian Influenza A(H5N1) Virus Infections in Humans, New England Journal of Medicine
- 7.16: https://doi.org/10.1056/nejmoa2407001 , Bekker et al., Twice-Yearly Lenacapavir or Daily F/TAF for HIV Prevention in Cisgender Women, New England Journal of Medicine
- 7.16: https://doi.org/10.1056/nejmoa2411858 , Kelley et al., Twice-Yearly Lenacapavir for HIV Prevention in Men and Gender-Diverse Persons, New England Journal of Medicine
- 7.17: https://www.fiercebiotech.com/biotech/kyverna-gains-clear-view-first-car-t-approval-autoimmune-disease-after-truly-remarkable-sps , date of the first FDA decision on CAR T in autoimmunity [secondary]
- 7.17: https://doi.org/10.1056/nejmoa2308917 , Müller et al., CD19 CAR T-Cell Therapy in Autoimmune Disease - A Case Series with Follow-up, New England Journal of Medicine
- 7.17: https://doi.org/10.1126/science.ads8473 , Hunter et al., In vivo CAR T cell generation to treat cancer and autoimmune disease, Science
- 7.17: https://doi.org/10.1038/s41586-025-08800-x , Eyting et al., A natural experiment on the effect of herpes zoster vaccination on dementia, Nature
- 7.18: https://www.fda.gov/drugs/cancer-approvals/fda-approves-daraxonrasib-metastatic-pancreatic-adenocarcinoma , daraxonrasib approval, 26 August 2026 (search excerpt)
- 7.18: https://doi.org/10.1056/nejmoa2605555 , O’Reilly et al., Daraxonrasib or Chemotherapy in Previously Treated Metastatic Pancreatic Cancer, New England Journal of Medicine
- 7.18: https://doi.org/10.7554/elife.71601 , Errington et al., Investigating the replicability of preclinical cancer biology, eLife
- 7.19: https://doi.org/10.1038/s41586-022-05275-y , Yengo et al., A saturated map of common genetic variants associated with human height, Nature
- 7.19: https://doi.org/10.1038/s41586-025-09720-6 , Wainschtein et al., Estimation and mapping of the missing heritability of human phenotypes, Nature. Has a correction on record
- 7.19: https://doi.org/10.1136/bmj-2026-101630 , Badini et al., Polygenic embryo screening for complex traits is scientifically and ethically dubious, BMJ
- 7.20: https://www.patientcareonline.com/view/fda-approves-orforglipron-first-oral-glp-1-receptor-agonist-for-weight-loss-with-no-food-or-water-restrictions , orforglipron for weight [secondary]
- 7.20: https://www.hcplive.com/view/fda-approves-oral-orforglipron-for-glycemic-control-in-t2d , orforglipron for type 2 diabetes [secondary]
- 7.20: https://doi.org/10.1056/nejmoa2307563 , Lincoff et al., Semaglutide and Cardiovascular Outcomes in Obesity without Diabetes, New England Journal of Medicine
- 7.20: https://doi.org/10.1056/nejmoa2404881 , Malhotra et al., Tirzepatide for the Treatment of Obstructive Sleep Apnea and Obesity, New England Journal of Medicine
- 7.20: https://doi.org/10.1056/nejmoa2604169 , Jastreboff et al., Retatrutide, a Triple Hormone Receptor Agonist, for Treatment of Obesity, New England Journal of Medicine
- 7.20: https://doi.org/10.1016/s0140-6736(26)00459-9 , Cummings et al., Efficacy and safety of oral semaglutide 14 mg (flexible dose) in early-stage symptomatic Alzheimer's disease (evoke and evoke+): two phase 3, randomised, placebo-controlled trials, The Lancet
- 7.21: https://male-cns.janelia.org/ , male fly connectome, open data
- 7.21: https://www.mddionline.com/medical-device-markets/elon-musk-s-neuralink-gets-fda-green-light-for-first-ever-pivotal-brain-implant-trial , Neuralink pivotal trial [secondary]
- 7.21: https://investors.biogen.com/news-releases/news-release-details/topline-results-phase-2-celia-study-diranersen-biib080-first , diranersen phase 2 [company]
- 7.21: https://clinicaltrials.gov/study/NCT05026866 , donanemab prevention trial
- 7.21: https://doi.org/10.1038/s41586-024-07558-y , Dorkenwald et al., Neuronal wiring diagram of an adult brain, Nature
- 7.21: https://doi.org/10.1016/j.cell.2026.08.015 , Berg et al., Sexual dimorphism in the complete Drosophila male central nervous system connectome, Cell
- 7.21: https://doi.org/10.1038/s41586-026-10735-w , Bates et al., Distributed control circuits across a brain-and-cord connectome, Nature
- 7.21: https://doi.org/10.1038/s41586-025-08790-w , The MICrONS Consortium, Functional connectomics spanning multiple areas of mouse visual cortex, Nature
- 7.21: https://doi.org/10.1038/s41586-025-08985-1 , Tavakoli et al., Light-microscopy-based connectomic reconstruction of mammalian brain tissue, Nature
- 7.21: https://doi.org/10.1038/s41586-023-06377-x , Willett et al., A high-performance speech neuroprosthesis, Nature
- 7.21: https://doi.org/10.1038/s41586-025-09127-3 , Wairagkar et al., An instantaneous voice-synthesis neuroprosthesis, Nature
- 7.21: https://doi.org/10.1038/s41586-025-08888-1 , Cogitate Consortium, Adversarial testing of global neuronal workspace and integrated information theories of consciousness, Nature
- 7.21: https://doi.org/10.1093/nc/niaf037 , Naccache et al., GNW theoretical framework and the “adversarial testing of global neuronal workspace and integrated information theories of consciousness”, Neuroscience of Consciousness
- 7.21: https://doi.org/10.1038/s41586-022-04492-9 , Marek et al., Reproducible brain-wide association studies require thousands of individuals, Nature. Has a correction on record
- 7.22: https://www.takeda.com/en-us/newsroom/news-releases/2026/orzeyful-approved-narcolepsy/ , oveporexton approval, 5 August 2026 [company, links the FDA release]
- 7.22: https://doi.org/10.1056/nejmoa2601598 , Dauvilliers et al., Oveporexton for Narcolepsy Type 1 - Results from Two Phase 3 Trials, New England Journal of Medicine
- 7.22: https://doi.org/10.1038/nature20142 , Funato et al., Forward-genetics analysis of sleep in randomly mutagenized mice, Nature
- 7.22: https://doi.org/10.1038/s41586-025-09261-y , Sarnataro et al., Mitochondrial origins of the pressure to sleep, Nature. Has a correction on record
- 7.22: https://doi.org/10.1038/s41586-026-11527-y , Sarnataro et al., Author Correction: Mitochondrial origins of the pressure to sleep, Nature
- 7.22: https://doi.org/10.1016/j.cell.2024.11.027 , Hauglund et al., Norepinephrine-mediated slow vasomotion drives glymphatic clearance during sleep, Cell
- 7.22: https://doi.org/10.1038/s41593-024-01638-y , Miao et al., Brain clearance is reduced during sleep and anesthesia, Nature Neuroscience. Has a correction on record
- 7.24: https://doi.org/10.1038/nature13598 , Obokata et al., Retraction Note: Stimulus-triggered fate conversion of somatic cells into pluripotency, Nature. Has a correction on record
- 7.24: https://doi.org/10.1038/nbt0817-797a , Gao et al., Retraction Note: DNA-guided genome editing using the Natronobacterium gregoryi Argonaute, Nature Biotechnology
- 7.24: https://doi.org/10.1038/s41586-024-07653-0 , Jiang et al., Retraction Note: Pluripotency of mesenchymal stem cells derived from adult marrow, Nature
- 7.24: https://doi.org/10.1038/nature04533 , Lesné et al., RETRACTED ARTICLE: A specific amyloid-β protein assembly in the brain impairs memory, Nature. Has a retraction and an expression of concern on record
- 7.24: https://doi.org/10.1126/science.1197258 , Wolfe-Simon et al., RETRACTED: A Bacterium That Can Grow by Using Arsenic Instead of Phosphorus, Science. Has a retraction and an expression of concern on record
- 7.24: https://doi.org/10.1038/s41591-019-0637-6 , Wei et al., Retraction Note: CCR5-∆32 is deleterious in the homozygous state in humans, Nature Medicine
- 7.24: https://doi.org/10.1016/j.ijantimicag.2024.107416 , Gautret et al., Retraction notice to “Hydroxychloroquine and azithromycin as a treatment of COVID-19: results of an open-label non-randomized clinical trial” [International Journal of Antimicrobial Agents 56 (2020), 105949], International Journal of Antimicrobial Agents
- 7.24: https://doi.org/10.1016/s0140-6736(20)31324-6 , Mehra et al., Retraction-Hydroxychloroquine or chloroquine with or without a macrolide for treatment of COVID-19: a multinational registry analysis, The Lancet. Has a retraction on record
- 7.24: https://doi.org/10.1128/mbio.01607-23 , Gihawi et al., Major data analysis errors invalidate cancer microbiome findings, mBio
- 7.24: https://doi.org/10.1038/s41586-024-07656-x , Poore et al., Retraction Note: Microbiome analyses of blood and tissues suggest cancer diagnostic approach, Nature
- 7.24: https://doi.org/10.1038/s41586-026-10113-6 , Yang et al., RETRACTED ARTICLE: In vivo base editing of Chd3 rescues behavioural abnormalities in mice, Nature. Has a retraction and an expression of concern on record
- 7.24: https://doi.org/10.1038/s41586-026-11525-0 , Yang et al., Retraction Note: In vivo base editing of Chd3 rescues behavioural abnormalities in mice, Nature
- 7.25: https://doi.org/10.1038/s41586-019-1451-5 , de Goffau et al., Human placenta has no microbiome but can contain potential pathogens, Nature. Has a correction on record
- 7.25: https://doi.org/10.1038/s41564-023-01350-w , Tan et al., No evidence for a common blood microbiome based on a population study of 9,770 healthy humans, Nature Microbiology
- 7.25: https://doi.org/10.1093/gbe/evt028 , Graur et al., On the Immortality of Television Sets: "Function" in the Human Genome According to the Evolution-Free Gospel of ENCODE, Genome Biology and Evolution
- 7.25: https://doi.org/10.1126/science.abe7489 , Kong et al., Critical assessment of DNA adenine methylation in eukaryotes using quantitative deconvolution, Science
- 7.25: https://doi.org/10.1176/appi.ajp.2018.18070881 , Border et al., No Support for Historical Candidate Gene or Candidate Gene-by-Interaction Hypotheses for Major Depression Across Multiple Large Samples, American Journal of Psychiatry
- 7.25: https://doi.org/10.1038/s41380-022-01661-0 , Moncrieff et al., The serotonin theory of depression: a systematic umbrella review of the evidence, Molecular Psychiatry
- 7.25: https://doi.org/10.7554/elife.39725 , Berg et al., Reduced signal for polygenic adaptation of height in UK Biobank, eLife
- 7.25: https://doi.org/10.7554/elife.39702 , Sohail et al., Polygenic adaptation on height is overestimated due to uncorrected stratification in genome-wide association studies, eLife
- 7.25: https://doi.org/10.1038/nature25975 , Sorrells et al., Human hippocampal neurogenesis drops sharply in children to undetectable levels in adults, Nature
- 7.25: https://doi.org/10.1126/science.adu9575 , Dumitru et al., Identification of proliferating neural progenitors in the adult human hippocampus, Science
- 7.25: https://doi.org/10.1038/s41591-024-03453-1 , Nihart et al., Bioaccumulation of microplastics in decedent human brains, Nature Medicine. Has a correction on record
- 7.25: https://doi.org/10.1016/j.cell.2021.04.023 , Flynn et al., Small RNAs are modified with N-glycans and displayed on the surface of living cells, Cell. Has a correction on record
- 7.25: https://doi.org/10.1016/j.cell.2025.07.019 , Flynn et al., Small RNAs are modified with N-glycans and displayed on the surface of living cells, Cell

## Not confirmed in this section

- Structure. No official AlphaFold 4 and no successor to AlphaGenome was found, which does not prove that none exists. The claims for IsoDDE have no outside test. No CASP17 assessors' report was found. Sources differ on how many viral complexes the AlphaFold Database holds, so the text gives no number. The licences of OpenFold3, Protenix and Chai-1 were seen only in a vendor blog.
- Preprints. No journal version was found for the second human pangenome, the synthetic cell, the designed phage genomes or Sukunaarchaeum.
- Evo 2. The paper says 9 trillion base pairs and the GitHub page says 8.8 trillion. The text uses the paper.
- Trials known only from sponsors or news. INTerpath-001, TUNE-401, ER-100, WVE-006 and diranersen need a journal paper before the handbook states them as fact.
- Dates from news reports. This covers the Human Cell Atlas draft, the approvals of orforglipron, the Neuralink trial clearance, the FDA path for one-patient medicines and the FDA date for CAR T cells in autoimmunity.
- Deaths in gene editing trials. One trade review reports them. We did not find a primary report for each case.
- Search excerpts only. The WHO Ebola counts, the PAHO notice on measles, the FDA notice on daraxonrasib and the award pages for Lasker, Kavli, Gairdner, Shaw, Breakthrough and The Brain Prize were not all open to a direct read.
- Zosurabalpin. We could not confirm that the phase 3 trial has started.
- Embryo model of day 21. No paper or preprint was seen.
- JAMSTEC Heimdallarchaeia. The title and DOI of the paper behind the press release were not found.
- EXPAND pig kidney trial. No result was found.
- Brain microplastics. The critique of the method was read in secondary reports.
- FDA status of the Huntington gene therapy AMT-130, gepotidacin and zoliflodacin. We did not check these at a primary source, so the text leaves them out.
- The Science Breakthrough of the Year 2026. We saw excerpts only, so the text leaves it out.
