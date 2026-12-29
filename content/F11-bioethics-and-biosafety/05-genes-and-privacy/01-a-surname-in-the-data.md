---
title: A surname in the data
---

Latanya Sweeney, a computer scientist, asked in 2000 how many people in the United States share their date of birth, their sex and their five-digit post code with nobody else.

From the census of 1990 the report estimated that 216 million of 248 million people, 87 percent, were likely to be the only one with their three facts [@sweeney2000]. None of the three is a secret, and no single one is a name. Together they work like one.

Philippe Golle repeated the work six years later and got a smaller number: 61 percent for the same census [@golle2006]. The two reports agree on the point: it is more than half.

## Two words to begin with

::: definition def:re-identification (Re-identification) {lean="none: a term in words and not a mathematical statement"}
**Re-identification** is finding out which person a record belongs to, after the name was taken off the record.
:::

::: definition def:genetic-privacy (Genetic privacy) {lean="none: a term in words and not a mathematical statement"}
**Genetic privacy** is the interest of a person in deciding who learns what their genes say, about them and about their relatives, and what it is used for.
:::

This differs from the privacy of a bank account in three ways. A password can be changed after a theft, and a genome cannot. A genome is shared in part with people who were never asked. And it may say more in twenty years than it says today, because the reading gets better while the text stays the same.

## A village and a wristband

You can see the trouble without a single gene. Take *Lamps by the marsh*, the invented study plan that runs through this volume. Sixty adults of one village wear a wristband that notes when they move and when they lie still. The team plans to put the data on the web "without names", with the sex and the year of birth of each person.

::: example ex:f11-05-village-count (How many of the sixty stand out?)
We let a random number program draw sixty adults between 20 and 79 years old. Of these, 45 were the only one with their sex and year of birth. The share is
$$ 45/60 = 0.75. $$
A neighbour who knows their age could recognise three of four adults. With ten years in one box nobody stands singly, and the smallest box holds two people.
:::

Is that enough? In a box of two, each of the two knows at once who the other is. And the wristband itself speaks. If one person gets up at two each night, the village knows who bakes the bread. A record becomes safer when facts are made coarse, and also less useful.

## Is "anonymous" the right word?

In the European Union, data that nobody can lead back to a person are anonymous, and the law on personal data does not apply to them. To decide on which side a list falls, "account should be taken of all the means reasonably likely to be used" to find the person [@gdpr2016, Recital 26].

This depends on which other lists exist. So a list can be anonymous when it is made and stop being so ten years later, while nobody touches it.

Safer words say what was done. *Without names*: the names were deleted. *Coded*: a number stands in place of the name, and somebody keeps the paper that joins the two. Then the next question is who keeps that paper.

## Close the door, or say that it is open?

After 2013 two answers were possible.

*Put more behind a door.* Laura Rodriguez and three colleagues at the National Institutes of Health described this way. The list stays useful, and a fact that points at people is no longer open to all [@rodriguez2013]. The strongest reason is that a small barrier stops much harm, because somebody sees who asks. Its hardest problem is that the genome stays in the open part. The door also slows honest work.

*Do not promise what cannot be kept.* Jeantine Lunshof and three co-authors had written in 2008 that nobody can honestly promise privacy for a full genome. They proposed open consent: only those take part who accept that they may be found [@lunshof2008]. The strongest reason is that it deceives nobody. Its hardest problem is who will say yes. People with a safe job and good insurance accept the risk more easily, and the cousins of the volunteer are not in the room.

A fact that would change the balance is how often people are found and harmed by it. We found no good count of such harm. How much slower a cure may come so that fewer people run a risk is a matter of values.

::: check chk:f11-05-three-facts
None of the three facts in Sweeney's report is a secret. Why can they point at a person all the same?
:::

::: check chk:f11-05-box-of-two
With ten years in one box no villager stands singly. Why is a box with two people still a problem?
:::
