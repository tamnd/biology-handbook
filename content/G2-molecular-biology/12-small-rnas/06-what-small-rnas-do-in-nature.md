---
title: What small RNAs do in nature
---

No worm in a garden meets a needle with double-stranded RNA. So what does the machine do there? Two answers have come out. One is defence, against viruses and against pieces of DNA that move. The other is time: messages of the cell's own that must end at the right moment.

## A plant that gets well

Some viruses make round spots on the leaves of a plant. The next leaves have spots too. And then, in some plants, something odd happens. The new leaves at the top are green and whole (@fig:g2-12-plant-recovers). The plant still holds a little of the virus, and it does not fall ill from the same virus again.

::: figure fig:g2-12-plant-recovers {fig=g2-12-plant-recovers width=1 alt="Three panels with one plant that grows. Panel a: a small plant with two pairs of leaves; one lower leaf has dark spots. Panel b: the plant is taller, and four more leaves have spots. Panel c: the plant is tallest; its two newest pairs of leaves at the top have no spots, and beside them short double pieces of RNA are drawn."}
A plant that recovers from a virus. The lower leaves keep their spots. In the new leaves the plant has short RNAs with the letters of the virus. This is a drawing of the principle, not of one species.
:::

In 1997 Frank Ratcliff, Bryan Harrison and Baulcombe showed that such a recovered plant resists by sequence. It was as if the virus had been a gene added to the plant, and the plant had silenced it [@ratcliff1997]. The white petunias and the green leaves are the same thing.

Why a virus? Many viruses of plants have genes of RNA, and to copy them they make the opposite strand. For a while the two strands lie together. Long double-stranded RNA is rare in a healthy cell. It is the footprint of a virus. Dicer cuts it, and now the plant holds guides with the letters of the virus. They find the RNA of this virus and no other. The guides also travel from cell to cell and up into young leaves, ahead of the virus.

Such a defence needs no list of known viruses, for the virus brings the letters itself. In Hawaii papaya trees were given a piece of a gene of a virus that had ruined the plantations, and they resisted this virus [@gonsalves1998].

And the petunias? The extra gene was no virus. But plants have enzymes that make a second strand on an RNA [@tang2003]. An RNA that is made in great amounts, or that comes out faulty, can be taken for that of an intruder. Then the guides that follow hit each message with the same letters, the plant's own included.

## A guard over the genome

The second enemy lives inside. All genomes that you have met so far hold pieces of DNA that can copy themselves or move (Chapter 14, Genes that move, is about them). Each move can break a gene.

::: evidence ev:g2-12-jumping (What happens to a worm that cannot do RNA interference?)
*Question.* What does a worm lose when it loses this machine?

*Method.* Hiroaki Tabara, Mello and co-workers looked for worms that do not react to double-stranded RNA. They let mutants eat bacteria that make double-stranded RNA for a gene that the young need to live. Only worms that cannot do RNA interference have living young [@tabara1999].

*Control.* Normal worms on the same bacteria, whose young all die.

*Result.* Several genes turned up. One of them, *rde-1*, codes for a member of the Argonaute family. Many of the mutants looked healthy. In some of them, but not in all, mobile pieces of DNA had begun to move in the cells that make eggs and sperm, where they are silent in normal worms.

*Rules out.* That worms need this machine for each day of their life.

*Open.* Since *rde-1* mutants kept their mobile pieces quiet, the two jobs share some parts and not all.
:::

Animals have a third family of small RNAs for this work. They are a little longer, 24 to 30 letters, and they are made without Dicer. In flies they come from places in the genome where broken mobile pieces have piled up, so the letters of old intruders guide the search for new ones [@brennecke2007].

Can a cell do without the machine? Baker's yeast can. *Saccharomyces cerevisiae* has neither Dicer nor Argonaute. Ines Drinnenberg and co-workers looked at a relative, *Naumovozyma castellii*, and found both. They moved the two genes into baker's yeast. RNA interference was back, and the mobile pieces of the yeast fell silent [@drinnenberg2009]. So the machine is old, and one branch lost it.

## Time and shape

The other job is in the cell's own plan. You know *lin-4* and *let-7* as the calendar of a worm. In plants microRNAs mostly pair with their targets nearly from end to end, and cut them. In 2002 Matthew Rhoades and co-workers searched the messages of thale cress (*Arabidopsis thaliana*) with 14 microRNAs, and allowed few letters that do not fit. They found 49 targets, and 34 of them code for proteins that control other genes [@rhoades2002].

::: example ex:g2-12-leaf-site (How well does miR-165 fit?)
A leaf has an upper and a lower side, and they differ. The gene *PHV* says "upper side". Its message has the letters 5'-UUGGGAUGAAGCCUGGUCCGG-3'. The microRNA miR-165 is 5'-UCGGACCAGGCUUCAUCCCCC-3'. *How many of the 21 letters pair?*

Write the partner strand of miR-165 from 5' to 3', and set it under the message:

- message: UUGGGAUGAAGCCUGGUCCGG
- a whole match: GGGGGAUGAAGCCUGGUCCGA

They differ at three places, all at the ends: 1, 2 and 21. So 18 of 21 pair, and all in the middle do. *Think about it.* Argonaute will cut here. One of the three odd pairs, the last, is a G with a U, which holds a little. In an extract of wheat germ the plant's own microRNA did cut this message [@tang2003].
:::

There are plants whose leaves have two upper sides. Their *PHV* gene has one changed letter, and it lies in this place. The letter also changes an amino acid. So which of the two does the harm? Allison Mallory, Bartel and co-workers took the change apart. They changed letters so that the protein stayed as it was and the pairing was lost. The leaves were wrong all the same [@mallory2004]. And the extract of wheat germ, which cut the normal message well, did not cut that of the mutant [@tang2003]. The gene had lost its off-signal, and "upper side" was said on both sides.

## How well do we know this?

By 2018 the record of microRNAs had 38,589 hairpins in 271 species [@kozomara2019]. A record is not a proof. Some of these hairpins rest on a few pieces of RNA in one sample.

In 2012 a group reported that a microRNA of rice gets from the meal into human blood, and that it turns down a gene in the liver of mice [@zhang2012mir168]. In 2013 others fed mice in the same way and could not detect that plant microRNAs pass into the body [@dickinson2013]. A trace in the blood can also come from a trace in the tube. When a method can see single molecules, it sees dirt as well.

People use the machine too. In 2018 the first medicine made of siRNA was approved for a rare illness of the nerves, after a trial with patients [@adams2018].

::: check chk:g2-12-virus-with-a-gene
You put a piece of a petunia's chalcone synthase gene into a harmless plant virus, and the virus infects a violet petunia. What do you expect to see in the new flowers, and why?
:::

::: check chk:g2-12-two-readings
In the yeast experiment both Dicer and Argonaute were moved. What would you expect with Argonaute only? Which experiment of @sec:cut-into-pieces-of-twenty-two gives you the reason?
:::
