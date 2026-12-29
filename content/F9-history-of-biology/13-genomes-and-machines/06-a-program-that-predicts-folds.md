---
title: A program that predicts folds
---

In the summer of 2020 a list of letters went out by internet to about a hundred groups around the world. It was the sequence of a protein, and it came with a date by which an answer was due. A laboratory had measured the structure, or was about to, and had told nobody the result. The groups had, as a rule, three weeks to say where each atom lies [@kryshtafovych2021]. Such a test has been held every second year since 1994. John Moult, Krzysztof Fidelis and others run it, under the name CASP [@casp2026].

Why take so much trouble? Volume M1 told how a chain of amino acids folds by itself into one shape, and why that made people hope to compute the shape. A program for this can be tried on a protein whose shape is known already, and there it may look good. But a person who knows the answer can choose, without any bad will, the method and the picture that fit it. Trials of medicines have the same weakness and the same cure: [[blinding>]].

::: definition def:blind-prediction-test (Blind prediction test) {lean="none: a definition in biology"}
A **blind prediction test** asks for answers before the truth is public. The measured result exists or will soon exist, but those who predict cannot see it. Other people compare the two.
:::

@fig:f9-13-blind-strip shows the steps. The test needs many people who never appear in the news. For the round of 2020, 39 groups in 15 countries gave up the first use of their own new structures [@kryshtafovych2021].

::: mechanism mech:f9-13-blind-strip {fig=f9-13-blind-strip}
1. A laboratory measures the structure of a protein and keeps it back. It hands only the sequence to the organisers.
2. The organisers send the sequence to all groups, with a last day.
3. Each group sends in its predicted structure before that day.
4. The laboratory gives the measured structure to the organisers.
5. Judges who made no prediction lay the two structures over each other and give a score.

::: figure fig:f9-13-blind-strip {fig=f9-13-blind-strip width=1 alt="Five numbered panels from left to right. One, a laboratory box with a folded line and a closed lock, from which a strip of letters comes out. Two, the strip goes by three arrows to three groups. Three, three folded dashed lines enter a box with a calendar. Four, the lock is open and the folded solid line comes out. Five, the solid and the dashed line lie over each other, with a score below."}
The way of one protein through a blind test. Solid line: the measured structure. Dashed line: a prediction. Not to scale.
:::
:::

Progress was slow for a long time. One part of the work is to say which amino acids touch each other in the fold. From 2000 to 2014 only about 20 percent of such answers were right, and by 2018 it was about 70 percent [@kryshtafovych2021]. In the round of 2020 one group stood far apart from the rest. It was a team of the firm DeepMind in London, with the program AlphaFold 2 [@jumper2021]. How the program works is told in Volume M1. Here we ask how anybody could know that it worked.

::: evidence ev:f9-13-blind-test
*Question.* Can a program give the structure of a protein from its sequence, for proteins whose structure nobody outside one laboratory has seen?

*Method.* The fourteenth CASP round, May to July 2020. There were 97 groups from 19 countries and 215 methods, and they sent more than 67,000 predictions for 52 proteins and complexes [@kryshtafovych2021].

*Control.* The sequences went out before the structures were public. All groups had the same proteins and the same days. Judges from outside made the comparison.

*Result.* On half of the 87 parts that were compared, AlphaFold missed the chain by 0.96 ångström or less. The next best method missed by 2.8. A carbon atom is about 1.4 ångström wide [@jumper2021].

*Rules out.* That the good results came from knowledge of the answer, or from a choice of easy cases by the authors.

*Open.* The set was small. Each answer was one shape, so the test says little about proteins that change between shapes.
:::

::: check chk:f9-13-same-list
Why must all groups get the same list of proteins? Suppose each group could choose its own ten. What could you still learn, and what not?
:::

The judges themselves wrote of the results: "In this sense, the results represent a solution to the classical protein-folding problem, at least for single proteins" [@kryshtafovych2021]. Look at the two limits in this sentence, "in this sense" and "at least". The same paper reports that some people objected to the word "solution".

What was the program made of? Its teachers were the structures of the Protein Data Bank, about 100,000 different proteins, and huge collections of sequences [@jumper2021]. So the two conditions of Dayhoff's preface were not both met. The computer routines came. The forces between the atoms were not worked out in detail. The program learned from examples how sequences and shapes go together. For this work Demis Hassabis and John Jumper got half of the Nobel Prize in Chemistry of 2024. The other half went to David Baker, for the design of new proteins by computer [@kva2024chemistry]. A Nobel Prize goes to three persons at most. The paper of 2021 has 34 authors, and the bank rests on the work of many thousands.

In 2021 the team gave out predictions for nearly all human proteins. Measured structures covered 17 percent of the amino acids in them. The program predicted 58 percent with confidence, and 36 percent, a part of these, with its highest mark [@tunyasuvunakool2021]. By 2024 the public collection held more than 214 million predicted structures [@varadi2024].

A prediction is not a measurement, and here the two must stay apart. In 2023 Thomas Terwilliger and others laid predictions over the raw data of crystals. They asked not whether the prediction was near another model, but whether it fitted the measurement. The typical miss was 1.0 ångström. Two crystals of the same protein differ by 0.6. About 7 percent of the side chains, even in the parts that the program was sure of, did not fit the data. The authors advise their readers to treat a prediction as a hypothesis, and as a most useful one [@terwilliger2024]. Another group tried proteins that change between two folds, and reported in 2024 that the program got such folds right in about a third of the cases [@chakravarty2024].

Is the folding problem solved? That depends on the question. A program can now give one shape for most single proteins, and the test of 2020 showed it. How the chain finds its shape, and what it does in a living cell, is still argued.
