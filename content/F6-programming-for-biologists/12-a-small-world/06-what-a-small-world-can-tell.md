---
title: What a small world can tell
---

The back of the lizard is a maze of green and black, and a program can draw a maze of green and black. Have you explained the lizard?

Not yet. A maze can come from many rules, and your eye is easy to please.

## The list of things that you left out

Whether a small world is right about life depends on what you put in and what you left out. So write a list before you write a result. Here is one for the 12 copies of a gene.

| We assumed | On a living island |
| --- | --- |
| the number of copies stays 12 | good and bad years, births and deaths |
| each copy has the same chance | some parents have many young, some have none |
| no copy comes from outside | now and then an animal arrives |
| no letter changes when it is copied | copying makes a mistake now and then |

Each line is a question for the program: change this one rule, leave the others, and see if the result still holds. Change two at a time, and you will not know which one did it.

Do not trust one run. Run the world with many seeds, report the spread as you would for a sample, and say how many seeds you ran. There is a common form for describing agent-based models. Among other things it asks which agents do what, and in what order [@grimm2020].

## A small world meets 107 bottles

The best test is a comparison with numbers from life. Peter Buri did with fruit flies what your program does. There were 107 bottles, each with 16 flies in each generation, so 32 copies of a gene. At the start, 16 of the 32 copies were of one variant and 16 of the other. After 19 generations, 58 bottles had only one variant left, and 49 still had both [@buri1956].

Let the program play the same, 1,000 times, so that we see the spread.

```text file=examples/F6/c12bottles/session.txt region=run
$ go run .
seed 1, 1000 sets of 107 worlds, 19 generations
copies  worlds with both variants: mean, least, most
    32                             82.1     70    94
    18                             50.3     33    68
```

The line for 32 copies says that on average 82.1 of 107 worlds still have both variants, and in 1,000 sets it was never less than 70. The flies had 49. So the small world with 32 copies does not fit. Something that we assumed must be wrong for the flies, and the second line of the table is the likely one. If a few flies are the parents of most of the young, then fewer than 32 copies count. Buri worked out that his bottles behaved like ideal populations of about 9 flies [@buri1956]. That is 18 copies, and with 18 copies the program gives 50.3 on average, from 33 to 68. The 49 of the flies lies well inside.

Does this prove that the flies follow our rules with 18 copies? No. The number 18 was worked out from these bottles, so it had to fit more or less. To test the rules, take the number from one experiment and predict another.

## A good look is not a proof

::: evidence ev:f6-12-lizard-scales (Does the rule for one scale give the real skin?)
*Question.* A scale changes its colour with a chance that depends on the colours of its neighbours. Does this rule give the pattern of a living ocellated lizard?

*Method.* The chances were counted from repeated scans of the animals. A program then started from the pattern of a young lizard and made 5,000 grown-up patterns with these chances [@jahanbakhsh2022].

*Control.* Each made-up pattern was compared with the scanned skin of the same animal as an adult, over the whole skin and scale by scale.

*Result.* Over the whole skin the patterns had the right look: the counts of neighbours of each colour agreed well. But a better look did not mean a better match scale by scale. A model with colours that change little by little predicted the single scales better.

*Rules out.* It rules out the idea that a pattern with the right look has the right colour at each place. The look can be right in thousands of different skins.

*Open.* No model gave every scale. The authors suggest that small errors in the measured colours of the young skin, and its uneven thickness, explain most of what is left.
:::

So the rule tells you why the back is a maze. It does not tell you why this scale is green.

Ask three questions of each small world.

1. Which result was put in, and which came out? If the rule says "stay in groups", then groups are no discovery.
2. Would another rule give the same picture? Look for a number that tells the two rules apart.
3. What would have to be seen in life to show that this world is wrong?

::: check chk:f6-12-put-in-or-came-out
Which of these was put into the world of the snails, and which came out?

1. A bare square grows back with the chance 0.05.
2. Bare squares lie in crooked bands.
3. A snail stays inside the glass.
4. Walking snails leave more green than jumping ones.
:::
