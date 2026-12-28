---
title: How selection moves a trait
---

::: figure fig:e1-06-opening-plate {fig=e1-06-opening-plate width=1 alt="A drawing in two halves. The left half shows the maize of Illinois. An ear marked 1896 stands over a square of one hundred small cells with five cells filled. An ear marked after 100 generations stands over a square with twenty cells filled. An arrow joins the two. The right half shows three newborn babies wrapped in cloth, a small one of 1.4 kilograms, a middle one of 3.6 kilograms and a large one of 4.8 kilograms, with the deaths in each hundred below them: 68, 2 and 7."}
Selection can move a trait, and it can hold a trait in place. Left: the oil in the grain of one line of maize, where each filled cell is about one gram in each hundred grams [@li2019]. Right: babies born in a London hospital from 1935 to 1946, with the deaths among each hundred, rounded [@karn1951; @coop2020]. The drawings are not to scale.
:::

In 1896 Cyril Hopkins, a chemist at the University of Illinois, measured the oil in 163 ears of one kind of maize. The mean was 4.69 grams of oil in each hundred grams of grain. He sowed the grain of the 24 ears with the most oil, kept that field apart, and did the same with its harvest. Others took over the field, and the work still went on when more than a hundred crops had grown. After 100 generations the mean was 20.37, more than four times the first one, and the line had not yet reached an upper limit [@li2019; @moose2004].

Now look at a trait on which selection also acts, and where it does something else. From 1935 to 1946 a London hospital wrote down the weight of each baby and whether it lived. Of the babies near 1.4 kilograms, about two in three died. Of the large babies near 4.8 kilograms, about one in fourteen died. Of those near 3.6 kilograms, fewer than one in fifty died [@karn1951; @coop2020]. Deaths removed babies at both ends, and that pushes the mean almost nowhere. So the chapter asks one question. When some individuals leave more young than others, how far does a trait move in one generation, and when does it stay where it is?

## Goals

After this chapter you can:

- find the mean fitness of a population, and turn numbers of survivors into relative fitness;
- follow the share of an allele through one generation of selection with a table, and then with a formula;
- say why selection removes a harmful recessive allele fast at first and slowly later;
- find the share at which selection holds two alleles when the heterozygote does best;
- tell directional, stabilising and disruptive selection apart from a graph of fitness;
- measure how strongly a breeder selects, and read heritability as the slope of a line;
- predict the next generation with the breeder's equation, and name cases where the prediction fails;
- split a change of a mean into the two parts of Price's equation.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:e1-06-ready
1. A mouse has the genotype $Aa$. Which alleles can its eggs carry, and in what shares? (Volume G1, Chapter 2.)
2. Ten mice have the genotypes $AA$, $AA$, $AA$, $Aa$, $Aa$, $Aa$, $Aa$, $aa$, $aa$, $aa$. What is the share of the allele $A$ among their 20 copies? (Chapter 1.)
3. Name the three things that must be true before natural selection changes a population. (Chapter 2.)
4. Two clones of bacteria grow side by side, and the first has the relative fitness 1.1. What happens to the ratio of the first to the second in each generation? (Chapter 5.)
5. What is a quantitative trait, and what is environmental variation? (Volume G1, Chapter 15.)
:::

## The map of the chapter

The way through the chapter is in @fig:e1-06-chapter-map. The first three stops follow one gene with two alleles, where you can count each copy. The fourth looks at a whole range of values. The last three follow a trait of many genes, where nobody can count the alleles and a mean must do the work.

::: figure fig:e1-06-chapter-map {fig=e1-06-chapter-map width=1 alt="A path with seven stops, four in the upper row from left to right and three in the lower row from right to left, each with a small picture in a circle. 1, one generation: dots in two shades, fewer after an arrow. 2, many generations: a falling curve that flattens. 3, heterozygote advantage: two curves that meet on one level. 4, three shapes: a slope, a hill and a valley. 5, parents and young: a cloud of points with a line. 6, the breeder's equation: two hills, one a little to the right of the other. 7, Price's equation: a bar split in two parts."}
Seven stops, from the copies of one gene to an equation that holds for every trait.
:::

You need no more algebra than multiplication, fractions and brackets. Each formula comes after a table with numbers, and each letter is explained in words where it first appears. When a line of letters stops you, put the numbers of the table into it and read on.

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper.

1. In a large population, half of the copies of a gene are an allele that kills each young that gets two copies. One copy does no harm. How many generations must pass before the allele is down to one copy in a hundred: about 5, about 20, or about 100?
2. A gardener grows beans whose pods have the mean length 10 cm. She keeps seed only from plants whose pods have the mean length 12.5 cm. How long will the pods of the next crop be on average: 10 cm, 12.5 cm, or something between? What would you need to know to say more?

@sec:many-generations answers the first question, and @sec:the-breeders-equation answers the second.
