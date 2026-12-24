---
title: The two polymerases
---

The ribosome is one of three assembly lines. The other two copy nucleic acids, and they run faster. An RNA polymerase reads DNA and builds a strand of RNA; a DNA polymerase reads DNA and builds a new strand of DNA. Both add nucleotides one at a time, so both have a synthesis rate in nucleotides a second, and both have been measured in *E. coli*.

The RNA polymerase, which copies DNA into RNA, adds about 40 to 80 nucleotides a second, near 60 in a fast-growing cell at body temperature [@vogel1994]. Like the ribosome, it runs faster in a fast cell than a slow one. The DNA polymerase, which copies DNA into DNA, is faster still. At the fork where the loop of *E. coli* DNA is being copied, the new strand grows at about 500 to 1000 nucleotides a second [@cooper1968]. Take 1000 nucleotides a second as the benchmark for the fast case. So the three machines line up in a clear order: the ribosome at about 20 a second, the RNA polymerase at about 60, and the DNA polymerase at about 1000. @fig:f1-09-three-rates sets them on one scale.

::: figure fig:f1-09-three-rates {fig=f1-09-three-rates width=0.85 alt="A chart with a logarithmic axis of synthesis rate in monomers added each second, marked at ten, one hundred and one thousand. Three horizontal bars. The top bar, the ribosome building protein, sits at about twenty amino acids a second. The middle bar, the RNA polymerase copying DNA into RNA, runs from about forty to eighty nucleotides a second. The bottom bar, the DNA polymerase copying DNA, runs from about five hundred to one thousand nucleotides a second and is drawn thick and dark. The three bars climb from left to right, which shows the DNA polymerase is about fifty times faster than the ribosome."}
The synthesis rates of the three making-machines of *E. coli*, on an axis that climbs by factors of ten. The DNA polymerase is about fifty times faster than the ribosome. Rates from [@bremer1996], [@vogel1994] and [@cooper1968]; gathered in [@milo2015].
:::

Why do the two copying lines run faster than the protein line? Part of the answer is the step. The ribosome does more work for each monomer: it reads three letters, selects one amino acid from twenty, checks it, and forms a bond, and the checking takes time. A polymerase matches one incoming nucleotide against one template letter, a simpler and quicker step. A cell can afford a slow, careful ribosome because it runs so many at once, as the next section shows, but it cannot afford a slow copy of its one genome, so the DNA line is built for speed.

The rates let you time any copying job. A gene of average length is copied into a messenger RNA of about 1000 nucleotides, so the RNA polymerase takes about 17 seconds over it, close to the 15 seconds the ribosome then needs to translate the 300-amino-acid protein the message encodes. Transcription and translation of one gene take a few tens of seconds together. The genome is a far larger job, and the next section times it.

::: principle prin:f1-09-rates (The making-machines of a cell run at measured, fixed rates) {scope="the ribosome and polymerases of bacteria such as *E. coli* at body temperature; the rates rise with growth rate and fall in the cold" evidence=ev:f1-09-ribosome-rate}
Each assembly line of a cell adds monomers to a growing chain at a roughly fixed rate: a ribosome at about 20 amino acids a second, an RNA polymerase at about 40 to 80 nucleotides a second, and a DNA polymerase at about 500 to 1000 nucleotides a second in a fast-growing bacterium. The time to build a chain is its length divided by this rate. A cell cannot run one machine faster than its rate, so to build faster it runs more machines at once.
:::

::: check chk:f1-09-order
Put the three machines in order of speed, slowest first, with the rate of each. Why can a cell afford a slow ribosome but not a slow DNA polymerase?
:::

::: check chk:f1-09-transcribe
An RNA polymerase copies a gene into a messenger RNA of about 1200 nucleotides at 60 nucleotides a second. How long does this take, and how does it compare with the time to translate the 400-amino-acid protein the message encodes, at 20 amino acids a second?
:::
