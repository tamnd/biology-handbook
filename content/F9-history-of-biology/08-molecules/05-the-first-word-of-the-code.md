---
title: The first word of the code
---

A table on page 1595 of the *Proceedings of the National Academy of Sciences* for 1961 has a column of counts from a radiation counter. Six of its numbers lie between 17 and 57. One is 39,800. Marshall Nirenberg and Heinrich Matthaei at the National Institutes of Health in Bethesda had put a synthetic RNA with one single letter, U, into a tube with sap from broken bacteria. The tube had made a protein with one single amino acid [@nirenberg1961]. It was the first word of the genetic code that anyone read.

**The question of the time.** By 1961 most people in the field held that the order of the bases in DNA stands for the order of the amino acids in protein. How does one learn which bases stand for which amino acid? Clever people had tried to find the [[genetic-code>]] on paper, by arithmetic. This was reasonable, because nobody could yet read a sequence of DNA. How would you ever hand a cell a message that you know?

## A tube that reads

::: definition def:f9-08-cell-free-system (Cell-free system) {lean="none: a definition in biology"}
A **cell-free system** is the liquid from broken cells, with no whole cell in it, that still does a task of the living cell. An example of such a task is the making of protein.
:::

Nirenberg and Matthaei took a system from the harmless laboratory bacterium *Escherichia coli*. They let it run until its own messages were used up. After that it made almost no protein, unless somebody gave it RNA. The polymers came from two colleagues in the same institutes, Leon Heppel and Maxine Singer, and the paper thanks them in a footnote [@nirenberg1961; @nazarali2011]. @fig:f9-08-first-word shows the counts.

::: figure fig:f9-08-first-word {fig=f9-08-first-word width=1 alt="A bar chart with seven level bars: no RNA 44, U only 39,800, A only 50, C only 38, I only 57, A and U mixed 53, stopped at once 17. Only the red bar for U only can be seen as a bar."}
Radioactive phenylalanine in protein, in counts per minute for each milligram of protein, after table 6 of @nirenberg1961. Each row is a tube with another RNA. I stands for inosinic acid, a letter that bacteria do not use in this place.
:::

::: evidence ev:f9-08-poly-u (Which amino acid does a message of only U call for?)
*Question.* Does a synthetic RNA with one letter give a protein, and with which amino acid?

*Method.* Give the cell-free system an RNA of only U. Add all twenty amino acids, one of them radioactive in each test. Stop, collect the protein and count its radiation [@nirenberg1961].

*Control.* A tube without RNA, tubes with RNA of only A, only C, only I and a mixture of A and U, and a tube that was stopped at time zero.

*Result.* Phenylalanine rose from 44 to 39,800 counts. Seventeen other amino acids, tested in groups, stayed low. The product behaved like a chain of phenylalanine in every chemical test that they made.

*Rules out.* Not any RNA will do, and the radiation does not stick to the protein by accident.

*Open.* How many U make one word? The paper leaves this open.
:::

::: example ex:f9-08-ratio (How loud is the answer?)
The tube with U gave $u = 39800$ counts, the tube without RNA $b = 44$. The answer is louder than the background by a factor $k = u/b = 905$. For only A, with $q = 50$ counts, the factor is $y = q/b = 1.1$.

A second table takes the system apart. The complete tube gave $U = 29500$ counts. With an enzyme that destroys RNA it gave 120, a share $x = 120/U = 0.0041$. With an enzyme that destroys DNA it gave 27,600, a share $z = 27600/U = 0.94$. The message that the system reads is RNA. DNA is not needed at this step.
:::

The conclusion in the paper is one careful sentence: "One or more uridylic acid residues therefore appear to be the code for phenylalanine." [@nirenberg1961, page 1601]

A note added at the last moment reports that an RNA of only C calls for another amino acid, proline.

## What came of it

In August 1961 Nirenberg gave a short talk at a congress in Moscow, before about thirty people. One of them saw what it meant, and he had to give the talk again before the whole congress [@nazarali2011]. Then a race began, with the laboratory of Severo Ochoa in New York and others. Har Gobind Khorana made RNA with known patterns of letters, and Robert Holley read the first transfer RNA. A few years later the table of 64 words was complete [@caskey2014].

Nobody read the code off the double helix. The helix gave people the hope that there was a code. A tube with sap gave the word.

**What is still argued.** Which day was the first? Accounts name a night in May 1961, and they do not agree on the date. We found no notebook page that settles it.

::: check chk:f9-08-sixth-tube
Suppose that the tube with A and U mixed had given 5,000 counts. Would the claim "U is the word for phenylalanine" fall? What would you conclude?
:::

::: check chk:f9-08-why-all-twenty
Why did each tube hold all twenty amino acids, when only one of them was radioactive?
:::
