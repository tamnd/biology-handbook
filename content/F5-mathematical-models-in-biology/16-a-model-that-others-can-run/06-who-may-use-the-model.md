---
title: Who may use the model?
---

You find a model of a honey bee colony on the page of a laboratory. It runs. You would like to add a cold spring, print the new curve in your thesis and put the file on your own page. There is no word on the page about whether you may. What do you think: is silence a yes?

It is a no. In most countries a text, a drawing or a program belongs to its authors from the moment when they write it. They need not say so. Without a licence nobody else has the permission to change a program or to pass it on [@choosealicense; @morin2012]. The authors of the bee model probably put it on the page *so that* you would use it. But they have not said it, and you must write to them.

## Say yes in advance

::: definition def:f5-16-open-licence (Open licence) {lean="none: this is a definition in words of a permission; there is no statement to prove"}
An **open licence** is a text with which the owner of a work gives everybody, in advance, the permission to use it, to change it and to pass it on. The text names the conditions.
:::

You need not write this text. A known licence is better than one that you make up [@morin2012]. The question is only which conditions you want.

| Licence | Others may | Condition | Used for |
| --- | --- | --- | --- |
| CC0 | do everything | none | data, small models |
| CC BY | copy, change, sell | name the authors | text, figures, data |
| CC BY-SA | copy, change, sell | name the authors, and pass changes on under the same terms | text, figures |
| permissive, such as MIT | copy, change, sell | keep the notice of the authors | programs |
| copyleft, such as GPL | copy, change, sell | pass changes on under the same terms, with the source | programs |
| CC BY-ND | copy, but not change | name the authors | not open in the sense above |
| none | read, and ask | | |

: Common licences and what they ask for, much shortened [@creativecommons; @morin2012]. Read the licence itself before you use it; the law differs between countries. {#tbl:f5-16-licences}

The models in BioModels stand under CC0 [@malik2020]. So does the sunflower file of this chapter. This has a practical reason. A person who joins 40 small models into one large one would otherwise need a list of 40 names and conditions, and a single model that forbids changes would block the whole.

Does CC0 mean that you need not name anybody? The law then asks for nothing, and good science still does. You cite Reed and Holland although nobody can sue you, because the reader must know where the numbers come from. A licence settles what you may do, and a citation settles whom you thank and whom you trust.

## Which one did you use?

You run the bee model in March. In June the authors mend a mistake and put the new file in the place of the old one, under the same name. In September somebody repeats your work with the new file and gets another curve. Nobody can find out what happened.

So each public state of a model gets a number, a *version*. A common custom has two parts. A change of the first part says that results change: `1.0` becomes `2.0`. A change of the second part says that they do not, because only a comment or a name was mended: `1.0` becomes `1.1`. Old versions stay where they are. And in your paper you write "version `1.0`", not "the model of the bee group". Programs that keep each state of a file for you do [[version-control>]], and Volume F6 teaches one.

## What you may not give away

Some data must not travel. Heights of sunflowers harm nobody. The records of patients can, even without names, when a rare disease or a small village gives a person away. Volume F1 has the rules for [[informed-consent>]]. In such a case you can still hand over a model: publish the equations, the parameters and an example with made-up data that is called made-up. Then say who keeps the true data and how to ask for them. A stranger can test your program with the example, and the check values belong to the example.

::: check chk:f5-16-silence
A friend publishes a model with the sentence "free to use for everybody". What is good about it, and what is still unclear?
:::

::: check chk:f5-16-new-number
Your sunflower is out as version `1.0`. You (a) correct a spelling mistake in a comment, (b) change $H$ from 254.5 to 261, (c) add a second check value. Which new version number does each change get?
:::

Now you know the parts of a good parcel. It is time to pack one.
