---
title: A centre made of RNA
---

The Dead Sea is so salty that you can lie on it and read a newspaper. In its water lives *Haloarcula marismortui*, a round flat archaeon that dies in fresh water. Its ribosomes are used to salt, and they form good crystals. In August 2000 Nenad Ban, Poul Nissen, Jeffrey Hansen, Peter Moore and Thomas Steitz published the large part of such a ribosome, atom by atom [@ban2000]. One question had waited for this picture for eight years: which atoms stand round the place where the peptide bond is made?

## Two materials

A ribosome is built of RNA and protein. The RNA is no message. It never leaves the ribosome.

::: definition def:g2-08-ribosomal-rna (Ribosomal RNA) {lean="none: a molecule named by its place"}
**Ribosomal RNA**, rRNA for short, is the RNA that is a lasting part of a ribosome. It folds into a fixed shape and is not translated.
:::

In the large part from the Dead Sea there are two such RNAs. The crystal shows 2,833 of their 3,045 nucleotides, and 27 of 31 proteins [@ban2000]. By weight about two thirds of a ribosome are RNA. For a long time most biologists saw the RNA as a frame, on which the proteins do the work. Every [[enzyme]] whose structure was known then was a protein.

::: definition def:g2-08-centre (Peptidyl transferase centre) {lean="none: a place named by its reaction"}
The **peptidyl transferase centre** is the place in the large part of the ribosome where a peptide bond is made. There the chain moves from the tRNA in the P site to the amino acid in the A site.
:::

## Take the protein away

If the RNA is only a frame, a ribosome without its proteins should be dead. Harry Noller had long doubted that.

::: evidence ev:g2-08-protein-taken-away (Can the large part work without its proteins?)
*Question.* Does the peptide bond need the proteins of the large part?

*Method.* Harry Noller, Vernita Hoffarth and Ludwika Zimniak took large parts of ribosomes and treated them with an enzyme that cuts protein, with a strong detergent and with phenol. Then they tested whether what was left could still make a peptide bond [@noller1992].

*Control.* The other half of the test was an enzyme that cuts RNA. If the RNA is only a frame, a few cuts should matter little.

*Result.* Ribosomes of *Thermus aquaticus*, a bacterium of hot springs, kept more than 80 parts in a hundred of their power after all three treatments. Those of *E. coli* kept 20 to 40 after the first two. The enzyme that cuts RNA ended the reaction at once.

*Rules out.* That a whole, folded set of proteins is needed.

*Open.* Some pieces of protein were still there. A few small ones might sit at the centre and do the work. The group wrote with care that the result supports a part for the RNA.
:::

## Look at the place

The structure of 2000 could decide it. With the same crystals Poul Nissen and co-workers soaked in a small molecule that looks like the two amino acids in the middle of the reaction. A phosphorus atom stands where the new bond would be [@nissen2000]. That marks the place to the atom. Now take a ruler. The coordinates are free, and @fig:g2-08-large-subunit uses them. RNA is teal and protein is plum. On the left you look at the side that meets the small part. The middle is teal, and the proteins lie round it.

::: figure fig:g2-08-large-subunit {fig=g2-08-large-subunit width=1 alt="Left: the large part of a ribosome drawn from its coordinates, 2,828 nucleotides as teal points and the paths of 27 proteins in plum. The middle of the side toward the viewer is teal, and the plum paths lie round it. A circle of 2 nanometres round the marked place of the peptide bond holds no protein. Right: two rows of bars, counts in shells of 1 nanometre. Nucleotides: 7, 46, 140, 219, 357, 418, 443, 468, 395, 214, 95 and 26. Amino acids: 0, 0, 36, 113, 248, 357, 565, 777, 682, 465, 286, 98 and 29."}
Left: the large part of the ribosome of *Haloarcula marismortui*, RNA in teal and protein in plum, from entry 1FFK [@ban2000]. The circle has a radius of \qty{2}{nm}. Right: how many nucleotides and amino acids lie at each distance from the new peptide bond, counted for this book.
:::

::: evidence ev:g2-08-who-is-near (Who stands at the peptide bond?)
*Question.* Is there protein where the peptide bond is made?

*Method.* Take the place of the phosphorus atom in the crystal with the copy of the reaction. Measure its distance to every nucleotide and every amino acid of the large part in the entry 1FFK [@ban2000; @nissen2000].

*Control.* The count for the RNA uses the same ruler and the same centre. If the place were at the outer edge or badly marked, there would be few nucleotides near it as well.

*Result.* Within \qty{2}{nm} there are 53 nucleotides and not one amino acid. The nearest point of the path of a protein is \qty{2.1}{nm} away. The paper, which had all atoms of the side chains, gives about \qty{1.8}{nm} [@nissen2000]. An atom that takes part in a reaction must be within a few tenths of a nanometre.

*Rules out.* That a side chain of one of the 27 proteins makes the bond in this ribosome.

*Open.* Four proteins of the 31 cannot be seen in the crystal, because they are loose. And another ribosome might differ.
:::

The last line matters. In *E. coli* the end of a protein called L27 does reach into the centre. When its last three amino acids are missing, the bond is made more slowly and the cells grow more slowly. But they live [@maguire2005]. So in some ribosomes a protein helps. The part that all ribosomes share is RNA.

::: principle prin:g2-08-rna-makes-the-bond (RNA makes the peptide bond) {scope="Ribosomes of all cells, as far as they are known. In bacteria the end of a protein helps. Some short peptides are made by large enzymes with no ribosome." evidence=ev:g2-08-who-is-near lean="none: a statement about molecules, found by experiment"}
The peptidyl transferase centre of a ribosome is made of RNA. An RNA that speeds up a reaction is called a *ribozyme*, and the ribosome is one.
:::

## How does RNA do it?

Protein enzymes often use side chains that take or give a proton. The first idea was that one base of the centre, an A, does the same [@nissen2000]. This could be tested. Rachel Green and co-workers changed that base and others round it. With whole tRNAs the bond was still made at almost the full speed. The step that suffered was the last one, when water frees the finished chain [@youngman2004].

What else can a [[catalyst]] do? Annette Sievers, Malte Beringer, Marina Rodnina and Richard Wolfenden measured the reaction at many temperatures, on the ribosome and in plain water. The ribosome makes it 20 million times faster. And the whole gain is in the [[entropy]] of the way to the top, not in the heat [@sievers2004]. In words: in water, the two partners must meet and turn until nitrogen faces carbon, and this happens rarely. In the ribosome they are held face to face. The centre works like a clamp on a workbench.

::: example ex:g2-08-twenty-million (How large a barrier is that?)
A reaction that is $k$ times faster has a barrier that is lower by $RT \ln k$. Volume F2, Rates, gave the reason. At \qty{298}{K} the product $RT$ is \qty{2.48}{kJ/mol}.

For $k = 2 \times 10^7$ the logarithm is 16.8. The barrier is lower by $2.48 \times 16.8 = 41.7$ kilojoules per mole. It is paid by holding two ends in place.
:::

Proteins are made by a machine whose centre is RNA. So perhaps RNA came first and made the first proteins. The structure fits this idea, and it does not prove it. Chapter 15, Molecules and evolution, comes back to it, and uses rRNA to draw the tree of all cells.

::: check chk:g2-08-two-cutters
A friend says: "Noller's group destroyed the proteins, and the ribosome worked. So it is a ribozyme, and that was proved in 1992." Which part of the evidence was missing until 2000?
:::
