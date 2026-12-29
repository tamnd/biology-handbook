---
title: A start made of RNA
---

M13 is a virus of *E. coli*, a thread that looks like a hair under the electron microscope. It carries a ring of DNA with one strand. Put this ring into a tube with a pure DNA polymerase, magnesium and all four building blocks. The template is there, and it is thousands of letters long. You wait an hour, and nothing has been made. The enzyme is not broken. It *adds to the 3' end of a strand*, and here there is no strand to add to.

## A strand to add to

::: definition def:g2-03-primer (Primer) {lean="none: a part named by its use"}
A **primer** is a short strand that is paired to a template and offers its 3' end. A DNA polymerase starts there.
:::

Think of a zip on a jacket. The slider closes the teeth one after the other, as fast as you like, but it cannot start in the open air. Somebody has to put the two ends together first.

RNA polymerases are different. They can put the first two letters together on a bare template, without a strand to add to. So cells begin with RNA. A special RNA polymerase, called *primase*, writes a few letters of RNA on the template. The DNA polymerase then goes on from there. In *E. coli* these primers are about ten letters long [@okazaki2017].

::: example ex:g2-03-primer-letters (Where RNA ends and DNA begins)
A template reads 3'-GTCATTGACCGTAAC-5'. Primase writes a primer of five letters from the left end, and the DNA polymerase goes on. Write the new strand.

The partners of G, T, C, A, T are C, A, G, T, A. In RNA the partner of A is U, so the primer is 5'-CAGUA.

The polymerase goes on with DNA. The partners of T, G, A, C, C, G, T, A, A, C are A, C, T, G, G, C, A, T, T, G.

The strand is 5'-CAGUA ACTGGCATTG-3'. The first five letters are RNA, with U and with an extra OH on each sugar. The other ten are DNA.
:::

## How do we know?

Rifampicin blocks the RNA polymerase of *E. coli* and does nothing to its DNA polymerases.

::: evidence ev:g2-03-rifampicin (Does copying need RNA to begin?)
*Question.* Must a cell make RNA before it can start a strand of DNA?

*Method.* Douglas Brutlag, Randy Schekman and Arthur Kornberg let the virus M13 enter *E. coli*. There its ring with one strand gets a partner strand and becomes a double ring. They added rifampicin and looked whether the double ring was still made [@brutlag1971].

*Control.* Two doubts had to be met. Perhaps the poison stops the making of a protein that is needed. So another sample got chloramphenicol, which blocks the making of proteins and lets the cell make RNA. And perhaps rifampicin hurts something else in the cell. So the test was repeated in a mutant whose RNA polymerase does not mind the drug.

*Result.* Rifampicin stopped the partner strand. Chloramphenicol did not. In the mutant rifampicin did nothing.

*Rules out.* That the drug works through missing proteins, and that it hits a target other than the RNA polymerase.

*Open.* M13 borrows the usual RNA polymerase of the cell for its first strand. The chromosome of the cell uses primase for most of its starts, and rifampicin does not block that enzyme.
:::

A year later Akio Sugino, Susumu Hirose and Reiji Okazaki found RNA joined to young pieces of DNA. RNA is denser than DNA. Freshly made pieces stood a little too far out in a density gradient. When the RNA was destroyed with alkali, which leaves DNA whole, the pieces moved to the place of DNA [@sugino1972].

## Clean up and close

The finished chromosome has no RNA in it. The start is taken out again. The ring of M13 shows all the steps (@fig:g2-03-round-a-ring).

::: mechanism mech:g2-03-round-a-ring (From one strand to a closed double ring)
1. **Prime.** An RNA polymerase writes a short primer on the ring.
2. **Grow.** A DNA polymerase adds letters to the 3' end of the primer. It runs round the ring until it meets the primer from behind.
3. **Replace.** Another polymerase, DNA polymerase I, takes the RNA away letter by letter from its 5' end and puts DNA in its place. In the end every letter is DNA. One bond in the backbone is still missing, and this gap without a missing letter is called a *nick*.
4. **Close.** [[dna-ligase>|DNA ligase]] joins the 3' OH group and the 5' phosphate at the nick. The ring has two whole strands.

::: figure fig:g2-03-round-a-ring {fig=g2-03-round-a-ring width=1 alt="Four rings side by side. 1: a single strand of DNA with a short piece of RNA paired to it. 2: a new strand of DNA has grown from the RNA most of the way round, with a polymerase at its end. 3: the RNA has been replaced by DNA and one gap in the backbone is left. 4: ligase has closed the gap, and the ring has two whole strands."}
:::
:::

Notice who can do what. A polymerase can fill a gap, but it cannot make the last bond. At the nick no letter is missing, so there is no triphosphate to bring energy. Ligase pays with energy from another small molecule. Bernard Weiss and Charles Richardson found such an enzyme in cells infected with the virus T4 in 1967 [@weiss1967], and other groups found it in *E. coli* in the same year. You will use it as a tool in Chapter 13, Cutting and joining DNA.

## Why go to the trouble?

It looks wasteful to write RNA, take it out again and fill the gap. Here is an argument for it that many biologists find good. The first letters of a strand are the hardest to get right, for a pair with no neighbours sits loosely. A careful enzyme refuses to go on from an end that does not sit well. So it cannot begin on a bare template either. So the cell lets a less careful enzyme make the start, in RNA. Since RNA is easy to tell from DNA, the start is marked as a draft, and it is replaced by a careful copy later [@alberts2023].

A strand in a ring has no far end to worry about. The chromosomes in your cells have two ends each. When the last primer at an end is taken away, there is no strand behind it from which the gap could be filled. So a line of DNA would lose a little at each copying. Cells have an answer to this, and Volume G9 tells it.

::: check chk:g2-03-ligase-missing
In the four steps on the ring, one enzyme is missing in each case. What does the ring look like at the end without the RNA polymerase, without DNA polymerase I, and without ligase?
:::

::: check chk:g2-03-two-drugs
A new drug stops the copying of M13 DNA in cells. A friend says: "So it blocks an RNA polymerase." Which two controls of the experiment above should the friend repeat first?
:::
