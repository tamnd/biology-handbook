---
title: The argument, step by step
---

Go back to Darwin's little plot of ground. Of 357 seedlings, 62 lived. The slugs did not count and did not plan. But were the 62 a random sample? Suppose that some seedlings had hairs on their leaves and some had none, and that a slug finds a hairy leaf harder to eat. Then the plot at the end has a larger share of hairy plants than the plot at the start. If hairy plants have hairy seedlings, the next year starts where this year stopped. That is the whole idea.

The argument has three premises. Each is a statement about a population that can be true or false, and that somebody can test.

1. **Variation.** The members of the population differ in a trait.
2. **Inheritance.** The difference passes on: parents with one form of the trait tend to have young with that form.
3. **Unequal success.** The members with one form leave, on average, more young than the members with the other form, and they do so *because* of the trait.

If all three are true, the conclusion follows with no further help: in the next generation the form that leaves more young has a larger share. If they stay true, it happens again in the generation after that. @fig:e1-02-argument draws the chain.

::: figure fig:e1-02-argument {fig=e1-02-argument width=1 alt="A diagram of the argument. On the left, two boxes, more young than can live and limits of food and room, lead by arrows to a box named struggle for existence. This box and a box that says the trait changes the chance lead to the third premise, unequal success. Three boxes in a column carry the premises: 1 variation, 2 inheritance, 3 unequal success. Three arrows run from them to one red box on the right: the share of the form that leaves more young rises."}
The argument as a chain. The three premises together give the conclusion on the right. The struggle for existence is the reason why the third premise is true so often.
:::

Where does the struggle for existence stand in this? It is not a fourth premise. It explains why the third one is so common. When five of six seedlings die, there is much room for a small difference to count. In a population where every member lived and had the same number of young, no trait could matter.

::: definition def:e1-02-natural-selection (Natural selection) {lean="none: a definition by three facts about living things; the ratio rule below holds its mathematics"}
**Natural selection** is the process in which the forms of an inherited trait change their shares in a population because members with different forms leave, on average, different numbers of young.
:::

Darwin's own words were: "This preservation of favourable variations and the rejection of injurious variations, I call Natural Selection" [@darwin1859]. Compare the two. His sentence speaks of what is kept and thrown away. Ours says what is counted: young, not strength or health or long life. A plant that lives for fifty years and leaves no seed adds nothing to the next generation.

## One population, counted

Here is an example with made-up numbers. A plot holds 100 seedlings, 50 with hairy leaves and 50 with smooth leaves. Slugs eat 30 of the hairy ones and 40 of the smooth ones. So 20 hairy and 10 smooth plants live to flower. Each leaves the same number of seeds, and each seedling has the leaves of its parent. The plot has room for 100 seedlings again. @fig:e1-02-selection-strip draws the round.

::: mechanism mech:e1-02-one-round (One round of natural selection)
1. *They differ.* The population holds two forms of an inherited trait. Here one half is hairy and one half is smooth.
2. *Most are lost.* Slugs eat most of the seedlings. A hairy seedling lives with a chance of 0.4 and a smooth one with a chance of 0.2.
3. *The rest leave young.* The survivors flower and set seed. Each seedling has the form of its parent.
4. *The shares have moved.* The next generation has two hairy seedlings for each smooth one. The round begins again from there.

::: figure fig:e1-02-selection-strip {fig=e1-02-selection-strip width=1 alt="Four panels in a row, each a square plot with seedlings as dots. Red dots are hairy seedlings and white dots are smooth ones. Panel a, they differ: twelve red and twelve white dots. Panel b, most are lost: eighteen dots are now small grey crosses, and four red and two white dots are left. Panel c, the rest leave young: each of the six plants has four arrows to small dots of its own colour. Panel d, the shares moved: the plot is full again, with sixteen red and eight white dots."}
One round of natural selection, with the made-up numbers of the text at a smaller scale. Red is hairy and white is smooth. **(a)** Twelve of each form at the start. **(b)** Four red and two white seedlings live. **(c)** Each leaves four young like itself. **(d)** Sixteen red and eight white. No seedling changes its colour in any panel.
:::
:::

How large is the step? Look at the ratio of the two forms. At the start there is one hairy seedling for each smooth one. The hairy form lives twice as often. So after the round there are two hairy for each smooth. After the next round there are four, then eight, then sixteen. In words: the new ratio is the old ratio times the ratio of the two chances of success.

::: proposition prop:e1-02-ratio-rule (One round multiplies the ratio) {lean="none: one line of arithmetic, written out in the proof"}
Let a population hold $a$ members of form 1 and $b$ members of form 2. Let each member of form 1 leave $u$ young on average and each member of form 2 leave $v$ young, with the form of the parent. Then the ratio of the two forms in the next generation is
$$ \frac{a}{b} \times \frac{u}{v}. $$
:::

::: proof
Form 1 leaves $a u$ young and form 2 leaves $b v$ young. Their ratio is $\frac{a u}{b v} = \frac{a}{b} \times \frac{u}{v}$.
:::

::: example ex:e1-02-five-rounds (Five rounds on the plot)
The ratio of hairy to smooth starts at 1 and is multiplied by $0.4/0.2 = 2$ in each round. After $n$ rounds it is $2^n$, and the share of the hairy form is $2^n/(2^n+1)$.

| Round | Hairy for each smooth | Share of the hairy form |
| --- | --- | --- |
| 0 | 1 | 0.50 |
| 1 | 2 | 0.67 |
| 2 | 4 | 0.80 |
| 3 | 8 | 0.89 |
| 4 | 16 | 0.94 |
| 5 | 32 | 0.97 |

The share rises fast at first and slowly at the end. It must slow down, because the smooth form becomes rare and there is little left to lose.
:::

Even a small advantage adds up. If the ratio of success is 1.01 and not 2, one round changes almost nothing that you could see. But $1.01^{1000}$ is about 21,000. Darwin wrote of the "smallest grain in the balance" that must tell in the long run [@darwinwallace1858]. Chapter 5 measures such ratios in living populations and gives them a name.

## Take away one premise

You know an argument when you know what breaks it. Take the premises away one by one.

- **No variation.** All seedlings are smooth. The slugs still eat five of six, but the ones that live are the same as the ones that die. Nothing can shift.
- **No inheritance.** Hairs come only from dry soil under the seedling and not from the parent. The survivors are mostly hairy, but their young have hairs or not as the soil decides. The shift is made in each generation and lost in each generation.
- **No link.** A child steps on the plot and crushes most seedlings, hairy and smooth without a difference. Many die and the shares may move a little by luck, now up and now down. That is not natural selection. It has its own name, [[genetic-drift>]], and Chapter 7 is about it.

::: principle prin:e1-02-natural-selection (The principle of natural selection) {scope="any population of things that make copies of themselves; one trait and its forms in one place and time" evidence=ev:e1-02-storm-lizards}
When the members of a population differ in a trait, when the difference is inherited, and when it changes the number of young, the shares of the forms change from generation to generation. The principle says that the shares move. It does not say that the population grows, or that it is saved from its enemies, or that the new form is better in any other place.
:::

Is the argument then true by logic, so that nobody has to test it? The step from the premises to the conclusion is logic. The premises are not. Do the seedlings of one plot differ in hairs? Are hairs inherited? Do slugs care about hairs? These are three questions for the field, and in many real cases one of the answers is no. The work of a biologist is in the premises.

::: check chk:e1-02-name-the-premise
For each fact, say which premise it supports or breaks. (a) In a pond, dark frogs have dark young. (b) A flood kills nine of ten frogs, dark and pale in the same share. (c) All frogs of the next pond are dark.
:::

::: check chk:e1-02-next-round
In the made-up plot there are 80 hairy and 20 smooth seedlings. The chances to live are 0.4 and 0.2 again. How many of each live? What share of the next generation is hairy?
:::

::: check chk:e1-02-logic-or-fact
Which part of the argument can no experiment break, and which part must be tested again in each population?
:::
