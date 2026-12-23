---
title: Three genes at once
---

::: figure fig:g1-09-opening-plate {fig=g1-09-opening-plate width=1 alt="At the top, one pair of homologous chromosomes drawn as two long bars, close together. The upper bar carries three filled dots, the three mutant alleles; the lower bar carries three open dots, the three wild-type alleles. Two small crosses mark where a crossover can fall: one in the interval between the first and second genes, one between the second and third. An arrow points down to a row of eight short chromosomes, the eight kinds of gamete. The first two, with all dots filled or all open, are labelled most common. The next four each have one or two dots swapped. The last two, where only the middle dot differs from a parental chromosome, are labelled rarest. A line reads eight kinds of gamete from one pair of chromosomes."}
Three genes on one pair of chromosomes. A crossover can fall in the first interval, the second, or both. The eight kinds of gamete are the eight classes of a three-point test cross. The two parental kinds are the most common, and the two kinds that come from a crossover in both intervals are the rarest. The whole method turns on that rarest pair.
:::

In the last chapter you measured the distance between two genes. You crossed a double heterozygote to a tester, counted the [[recombinant>]] offspring, and read the [[recombination-frequency>]] as a distance in [[map-unit>]]s. Two genes give one distance, and one distance is a line with no sense of direction. It tells you how far apart the two genes are, but not what lies between them, and not the order of three or more genes along the chromosome.

This chapter adds a third gene and measures all three at once. With three genes you have three pairwise distances, and three distances fix an order: the two short ones must add up to the long one. Better still, one class of offspring, the rarest, names the middle gene on its own, with no arithmetic. The method is the three-point test cross, and Alfred Sturtevant used it to draw the first genetic map in 1913 [@sturtevant1913].

The three-point cross gives three things from one set of counts: the order of the genes, the distance of each short interval, and a number that says how much one crossover gets in the way of another. That last number, the interference, was a surprise. Crossovers are not fully independent: one crossover makes a second one nearby less likely. And over long distances the recombination-frequency itself stops being a fair measure of distance, because a second crossover can hide the first. The map functions of Haldane and Kosambi correct for that, and close the chapter.

## Goals

After this chapter you can:

- say why two genes give a distance but not an order, and why a third gene fixes the order;
- read the eight classes of a three-point test cross, and name the two parental classes and the two double-crossover classes;
- find the order of three genes from the counts, using the rule that the rarest pair of classes differs from the parental pair at the middle gene only;
- work out the map distance of each interval from the recombinant counts, and show that the two short distances add up;
- define the coefficient of coincidence and interference, and compute them from the counts of a three-point cross;
- say why the recombination-frequency saturates at one half, and use the Haldane and Kosambi map functions to turn a large recombination-frequency into a map distance.

## Are you ready?

Answer these five questions first. If an answer does not come, read the place named after the question again. The answers are at the start of the solutions.

::: check chk:g1-09-ready
1. What is a [[test-cross]], and why does crossing to a triple-recessive tester let you read the gametes of the other parent straight from the offspring? (Chapter 2.)
2. What is [[crossing-over]], and in which part of meiosis does it happen? (Chapter 8, and Volume C1 on meiosis.)
3. What does it mean for two genes to show [[linkage>]]? How does linkage change the offspring of a cross from the ratio you expect under [[independent-assortment]]? (Chapter 8.)
4. A cross of two genes gives 80 recombinant offspring out of 1000. What is the recombination-frequency, and what map distance does it stand for? (Chapter 8.)
5. Why does the recombination-frequency of two genes never rise above one half, however far apart they lie? (Chapter 8.)
:::

## The map of the chapter

The way through the chapter is in @fig:g1-09-chapter-map. It follows one set of counts, the eight classes of a single three-point cross, and draws from them everything a map needs: the order, the two distances, and the interference. The last stop steps back and asks when a recombination-frequency may be trusted as a distance, and what to do when it may not.

::: figure fig:g1-09-chapter-map {fig=g1-09-chapter-map width=0.9 alt="A path with five stops, left to right, each with a small icon. The trouble with two points: a short line with two dots and a question mark over the order. Eight classes and the order: a row of bars of falling height. The two map distances: a line split into a short part and a long part. Interference: a ratio with the label c equals 0.6. Map functions: a small curve that bends below a straight line."}
Five stops. The first shows why two genes are not enough. The second reads the eight classes and finds the order from the rarest pair. The third turns the counts into two map distances. The fourth measures how much one crossover blocks another. The last corrects a distance for the crossovers that counting misses.
:::

## Predict

Write your answers to these two questions on paper before you read on, and keep the paper. A wrong guess is useful: you will know the moment when you change your mind.

1. Three genes lie somewhere on one chromosome. You know the three pairwise recombination-frequencies: $a$ to $b$ is about 0.28, $a$ to $c$ is 0.10, and $c$ to $b$ is 0.20. In what order do the three genes lie, and how can you tell?
2. If $a$ to $c$ is 0.10 and $c$ to $b$ is 0.20, you might expect $a$ to $b$ to be 0.30. It comes out a little less, 0.28. Where have the missing recombinants gone?

@sec:the-trouble-with-two-points and @sec:eight-classes-and-the-order answer the first question, and @sec:interference-and-coincidence answers the second.
