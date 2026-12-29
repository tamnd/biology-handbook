---
title: A band in the empty lane
---

Go back to the gel of the bakery in @fig:f7-02-opening-plate and ask what you see. Each bright band is a heap of DNA pieces of one length. The method behind it is the [[polymerase-chain-reaction>]], and Chapter 9, Copying, tells how it works. Here you need one fact. In each round, every piece of the chosen kind in the tube can be copied once. So the number of pieces can double, round after round. At the end the pieces are sorted by length in a gel, which is the subject of Chapter 7, Gels.

*What is measured?* The light of a band, and so the mass of DNA of one length. *What is assumed?* That the first piece, from which all the copies come, was in the flour. Nothing in the band tells you whether this is so. A copy looks the same whether its ancestor came from the flour, from the air or from the glove of the person at the bench.

## One stray piece is enough

::: example ex:f7-02-stray-piece (How far one piece gets)
Suppose each round doubles the number. One stray piece of wheat DNA falls into the tube with water. After 30 rounds there are
$$ 2^{30} = 1073741824 $$
copies, more than a thousand million.

A tube with flour starts with 1,000 pieces. How far ahead is it? Ten rounds of doubling make $2^{10} = 1024$ out of one. So the tube with the stray piece reaches the same number about ten rounds later, and that is all.

If a band can be seen from a hundred million copies up (a made-up limit), then the stray piece is seen after 27 rounds, for $2^{27} = 134217728$.
:::

The doubling cannot go on for ever, because the building blocks in the tube are used up. So the tube that was ahead slows down, and the tube that was behind catches up. After many rounds both bands can be nearly equal. That answers the first question of Predict. The band of the water is weaker, but its brightness is no measure of the dirt. You cannot subtract it. A second tube of water, filled in the same hour, could have caught no piece at all, or three.

In 1989 Shirley Kwok and Russell Higuchi warned that a little stray DNA can ruin a whole experiment, and told how to keep it out [@kwok1989].

## The control that caught it

You know the idea from Volume F4. A [[blank]] gets the whole treatment except for the thing under test. For copying, the thing under test is the DNA that is to be copied. Its name is the *template*, like the pattern from which a tailor cuts.

::: definition def:f7-02-no-template (The control with no template) {lean="none: a term of laboratory practice"}
A **control with no template** is a tube that gets everything that the other tubes get, from the same bottles and by the same hands, except for the sample with the DNA. In its place it gets clean water. It must give no band.
:::

It has to travel with the samples. A tube of water that is filled in another room, or on another day, meets other bottles and other air. It would come out clean and tell you nothing about your gel.

The lie that it catches has a short form: *something was copied, and it was not from the sample*. When it has a band, nobody may use the other lanes, and the run is done again with fresh bottles. Worse is the gel with no lane of water, where the same band would have been called wheat.

## What a clean lane does not say

Now the good case. The lane of water is dark. Is the band of oat flour B now wheat for certain? Not yet. Stray pieces are rare, and they fall where they fall.

::: example ex:f7-02-clean-by-luck (Clean by luck)
Suppose, as a made-up case, that one tube in ten catches a stray piece, each by its own chance. One tube of water comes out clean with the chance 0.9. So nine times in ten you would see a clean control, although your room is dirty.

Three tubes of water show the dirt more often. All three are clean with the chance
$$ 0.9^3 = 0.729 $$
and at least one has a band with the chance $1 - 0.729 = 0.271$.
:::

So a dark lane of water makes a flood of stray DNA unlikely, the kind that sits in a bottle and reaches all tubes. It cannot rule out one unlucky tube. Against that helps a second portion of the same flour, treated on its own from the start.

A dark lane of water also says nothing about the packet itself. If the mill grinds wheat in the morning and oats in the afternoon, the wheat is in the flour, and the method is right.

## A blank for the air

The same trick works far from DNA. People who count tiny plastic fibres in fish have a trouble of the same kind: fibres from clothes float in each room. Charlotte Wesch and co-workers laid clean, moist filter papers in open dishes, for as long as it takes to open a fish. There was no fish. The papers caught from 0 to 11 fibres each, and in a laboratory on wheels 24 of 27 papers had at least one. On a bench with filtered air only a single fibre was found [@wesch2017].

The authors say that their numbers hold for their laboratory. So each laboratory needs its own open dish. Like the tube with water, it asks nothing about the reason. Wool, dust, a cough, a door: whatever comes in will show.

::: check chk:f7-02-only-c-dark
In another run the lanes A, B and water have a band, and C has none. The wheat flour has one. May you say that packet C holds no wheat?
:::
