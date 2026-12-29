---
title: Reading a variant with care
---

Here is a page from a report on a person's DNA. It is made up for this chapter, and the person does not exist. The gene, the first two variants and their names are real.

```text
Gene   Reference      Variant         Protein               Copies   Class
HBB    NM_000518.5    c.9T>C          p.(His3=)             two      benign
HBB    NM_000518.5    c.126_129del    p.(Phe42LeufsTer19)   one      pathogenic
X      (made up)      c.1021G>A       p.(Val341Ile)         one      uncertain significance
```

You can now read each name on this page. Pathogenic means "causes a disease", and benign means "harmless". Go through the lines one at a time, with a question for each column. This is practice in reading, and it is not medical advice. A person who holds a report about themselves should take it to a doctor or a genetic counsellor.

## Different from what?

The first line says that a T has become a C in codon 3, in both copies of the gene. It sounds bad. But CAT and CAC both mean histidine. And look at how common the C is. The 1000 Genomes Project read the DNA of 2,504 people from 26 populations [@auton2015]. In 71 of 100 of their beta-globin genes, the C stands at this place. The T of the reference is the rarer letter.

The reference sequence is a ruler that everyone agreed to use. It comes from the DNA of a few people. It is not the healthy gene, or the gene that most people have. "Different from the reference" means no more than that. For this reason reports use the word *variant*, which says nothing about harm, and avoid the word *mutation* [@richards2015].

The names in the third column count from the reference that stands in the second one. The brackets in the fourth column say that the change in the protein was worked out from the code, without a look at the protein [@dendunnen2016].

## How common, and where?

The second line is the loss of CTTT from @sec:lost-and-added-letters. It is found in people with beta-thalassaemia, and it leaves no working chain. So its class is no surprise. Yet the report says "one copy". Most people with one changed and one working copy are well, and the word for them is carrier, as Volume G1 told. The class "pathogenic" belongs to the variant. It is not a statement about the person.

How often a variant occurs is one of the best clues to its class. A variant that sits in 20 of 100 chromosomes cannot be the cause of a severe disease that strikes one child in 100,000. In the guidelines of 2015, a frequency above 5 percent is strong evidence that a variant is harmless [@richards2015]. But the frequency must be looked up in the right group of people.

::: evidence ev:g2-09-wrong-class (Harmless variants that were called harmful)
*Question.* Are there variants in the lists for hypertrophic cardiomyopathy, a disease of the heart muscle, that do not belong there [@manrai2016]?

*Method.* Arjun Manrai and co-workers looked up variants that had been published as causes of this disease in public data on many thousand people. Then they went through the records of a laboratory for genetic tests.

*Control.* The disease is uncommon in all groups. So a variant that causes it must be uncommon in all groups as well.

*Result.* Five variants were far too common. Among Black Americans 1.5 to 14.9 percent of the chromosomes carried them, and among white Americans 0.01 to 1.5 percent. Thirteen people had received reports with such variants, and seven had been told that the variant was, or was thought to be, the cause of the disease. All were of African ancestry, or their ancestry was not given.

*Rules out.* These variants cannot cause the disease with any force. They had passed as causes because the first studies compared too few people of African ancestry. By the calculation of the authors, 200 healthy persons with 20 Black Americans among them would have given a 50 percent chance to see the error.

*Open.* How many entries in the lists are wrong for people from groups that have been studied even less is not known.
:::

The error had a cost. A person lives with a warning about the heart, and so do the brothers, sisters and children.

Be careful with the rule of 5 percent as well. In the African group of the 1000 Genomes Project, 10 of 100 beta-globin genes carry the sickle change, and two copies of it cause a severe disease. Here one copy protects against malaria, and Volume G1 told what follows from this. So one line of evidence is not enough. The guidelines weigh several: the kind of the change, its frequency, how it goes with the disease in families, and tests in cells.

## Five words for how sure we are

There are five classes: *pathogenic*, *likely pathogenic*, *uncertain significance*, *likely benign* and *benign*. In the guidelines "likely" stands for a certainty of more than 90 percent [@richards2015]. So the classes are not five grades of illness. They are steps in how sure we are.

The third line of the report has a valine that became an isoleucine. On the scale of Kyte and Doolittle this is a step of 0.3. You may think "mild", and you may be right. But @ev:g2-09-wrong-class and haemoglobin S teach caution in both directions. If no evidence exists about this variant, the honest class is *uncertain*. It means "we do not know". It does not mean "a little dangerous".

An uncertain variant can move to another class when more people have been read or when a test has been done. ClinVar, a public list, collects what laboratories say about variants. It holds more than three million of them, from more than 2,800 organisations [@landrum2025]. So the date of a report counts, and so does the evidence behind its class.

One way out of uncertainty is to test all variants before anyone asks. Gregory Findlay and co-workers did so in 2018 for a large part of a gene in which some variants raise the risk of breast cancer [@findlay2018]. They made nearly 4,000 changes of one base, each in cells in culture that cannot live without this gene. Then they counted which cells were lost. Most variants fell into two groups, those that work and those that do not. More than 400 missense changes did not work. About 300 changes lowered the amount of the message. You have met both ways in this chapter.

::: lab lab:g2-09-what-a-zero-says (What does a zero say?) {kind=data data=beta-globin-variants hazard=0 minutes=40 people=none}
*Question.* If a table gives the frequency 0 for a variant in a group, is the variant absent there?

*Your prediction.* The table rests on about 1,000 chromosomes in each group. How rare must a variant be before such a sample misses it more often than not: 1 in 100, 1 in 1,000, or 1 in 10,000?

*Work.*

1. Open `variants.csv` in the data folder. The columns AFR, AMR, EAS, EUR and SAS are the groups of the 1000 Genomes Project, from Africa, America, East Asia, Europe and South Asia. They have 661, 347, 504, 503 and 489 people. Write down the number of chromosomes for each group.
2. Turn frequencies into counts. How many chromosomes carry rs334 in the group AFR? How many carry the stop c.52A>T in EAS?
3. Find the smallest frequency in the table that is not 0, and turn it into a count.
4. Suppose that a variant has the true frequency 1 in 1,000. The chance that one chromosome does not have it is 0.999. Calculate the chance that none of the 1,008 chromosomes of EAS has it.
5. Find the frequency at which this chance falls to 5 percent.
6. Six rows have no frequencies at all. Is an empty cell the same as a 0?

*What could be wrong.* The people in a group are a sample from a few places. A variant can be common in one valley and absent from the sample. And the names of the groups are names of samples. They are no natural kinds of people.

*Next.* Look up the same variants in a larger public collection such as gnomAD, and see which zeros turn into small numbers.
:::

The counts are 132 for rs334 and 6 for the stop. The smallest frequency is that of one or two chromosomes. The chance in step 4 is $0.999^{1008} = 0.36$. So more than a third of such samples would miss a variant that sits in 1 of 1,000 chromosomes. To be 95 percent sure of at least one copy, the frequency must be about 3 in 1,000. A zero says "rarer than about that". An empty cell says less: no number was given.

::: check chk:g2-09-two-people
Two people have reports with the same line: c.126_129del, pathogenic. One is well, and the other has beta-thalassaemia. Name two things that can explain this.
:::

::: check chk:g2-09-uncertain
A friend says: "The laboratory found a variant of uncertain significance, so something must be a bit wrong." What do you answer?
:::
