---
title: Sharks in a wartime fish market
---

Picture the fish market of a harbour on the Adriatic Sea, about 1920. On the wet stone lie sardines, mullets and hake, and between them sharks and rays. The First World War is over. During the war few boats went out, because the sea was a battlefield.

Umberto D'Ancona, a zoologist who was born in the harbour town of Fiume, today Rijeka, collected the books of such markets. He worked out which share of the catch was selachians, the group of sharks and rays [@lopezgomez2026]. Most of them eat other fish. Here is a part of the table, in percent of the whole catch [@volterra1931].

| Year | Trieste | Fiume |
| --- | --- | --- |
| 1912 | 9.5 | no number |
| 1914 | 14.6 | 11.9 |
| 1915 | 7.6 | 21.4 |
| 1916 | 16.2 | 22.1 |
| 1917 | 15.4 | 21.2 |
| 1919 | 19.9 | 27.3 |
| 1921 | 13.3 | 15.9 |
| 1923 | 10.2 | 10.7 |

In both harbours the share of the hunters is high in and soon after the war, and it falls when the boats are back. One number spoils the picture: Trieste in 1915.

Why should peace for the fish help the sharks more than their prey? If boats take both, a rest should help both. D'Ancona put the question to a mathematician, Vito Volterra. In 1926 Volterra answered with a pair of equations [@volterra1926]. Alfred Lotka had written down the same pair in 1920, for a plant and an animal that eats it [@lotka1920].

## The story in boxes and arrows

Volterra did not begin with the sea and all its fish. He kept two kinds: those who are eaten and those who eat. In the words of Chapter 1, What a model is for, that is a [[model-assumption]], something that a model takes as given. All sharks are one number and all their prey another.

Then he told a story with four short sentences:

1. The prey find enough food, so without hunters they multiply at a steady rate per head.
2. Hunters eat prey when they meet them.
3. The hunters live on this prey only. Without it they die out, at a steady rate per head.
4. What the hunters eat becomes, in part, new hunters.

@fig:f5-09-boxes draws these four sentences.

::: figure fig:f5-09-boxes {fig=f5-09-boxes width=0.95 alt="Two boxes, prey x and hunters y. Solid arrows: births, a x, into the prey box and eaten, b x y, out of it; births, d x y, into the hunter box and deaths, c y, out of it. A dashed arrow with a minus runs from hunters to prey, one with a plus from prey to hunters."}
The story as boxes and arrows. A solid arrow is a flow of animals into or out of a box. A dashed arrow is an influence with its sign.
:::

Follow the dashed arrows round. More prey means more hunters (plus). More hunters means less prey (minus). A circle with one plus and one minus pushes back: whatever goes up is later pulled down. But the pull comes late, because hunters need time to be born and time to die. Chapter 8, Rhythms, shows for other systems that a late pull can make a swing.

## How often do they meet?

The second sentence needs a number. How many prey are eaten in a year? Think of a field with 10 hares and 1 lynx that wander about without a plan. Now put 20 hares on the same field. The lynx meets a hare twice as often. Put 2 lynx there instead, and there are again twice as many meetings.

| Hares on the field | Lynx on the field | Meetings, with 1 lynx and 10 hares as the unit |
| --- | --- | --- |
| 10 | 1 | 1 |
| 20 | 1 | 2 |
| 20 | 2 | 4 |
| 30 | 3 | 9 |

So the meetings grow as the product of the two numbers. Volterra called this the method of encounters [@ginoux2018]. It is borrowed from chemistry, where the speed of a reaction goes with the product of two amounts. It is true for bodies that move blindly and are well mixed. Hares that hide and a lynx that waits at a path are neither, so this is the assumption to doubt first. @sec:a-hunter-that-gets-full comes back to it.

::: check chk:f5-09-count-meetings
There are three times as many hares as last year and half as many lynx. By what factor does the number of meetings change, if the method of encounters holds?
:::

::: check chk:f5-09-share-or-number
The share of sharks on the market rises from 10 to 20 percent. Give two different changes in the sea that would both do this.
:::
