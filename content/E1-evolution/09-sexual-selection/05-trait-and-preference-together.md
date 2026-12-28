---
title: Trait and preference, together
---

The stalk-eyed fly *Teleopsis dalmanni* of Malaysia looks at the world from two poles. Its eyes sit at the ends of stiff stalks, and in large males the eyes are further apart than the fly is long. At night the flies rest on hanging roots, a male with a group of females, and more females gather with males whose eyes are far apart for their body [@wilkinson1994].

Suppose now that eye span says *nothing* about the strength of the male, and that he gives the female nothing but sperm. Could the preference still spread? R. A. Fisher answered yes [@fisher1930]. His argument is short, and most people need to hear it twice. @fig:e1-09-fisher-process shows its four steps.

## Third answer: her sons are chosen too

::: definition def:e1-09-fisher-process (Fisher process) {lean="none: a chain of causes; its arithmetic is in ex:e1-09-a-link-appears"}
In the **Fisher process** a trait of one sex and the preference for it in the other sex become more common together. Choosy parents have young that carry alleles for both, so the choice of the trait also spreads the preference.
:::

::: mechanism mech:e1-09-fisher-process (How a trait and a preference spread together)
1. *Both vary.* Some males have a long tail and some a short one. Some females prefer long tails and others take any male. The differences are inherited, and at first the two have nothing to do with each other.
2. *Choosy females mate with long tails.* So males with long tails have more mates than the others.
3. *The young get both.* A young bird from such a pair often carries alleles for a long tail from its father and alleles for the preference from its mother. A son shows only the tail and a daughter only the preference, but each carries both.
4. *Each pulls the other along.* When long-tailed sons are chosen, their alleles for the *preference* are copied too. There are now more choosy females, so a long tail pays even more.

::: figure fig:e1-09-fisher-process {fig=e1-09-fisher-process width=1 alt="Four panels with birds drawn as small bodies, males dark with a long or a short tail, females pale, some with a ring that marks the preference. Panel a: two long-tailed and two short-tailed males, two females with a ring and two without. Panel b: lines join both ringed females and one plain female to the long-tailed males, and one plain female to a short-tailed male. Panel c: the young of a ringed female and a long-tailed male carry a small bar for the tail and a ring for the preference. Panel d: three long-tailed males and one short-tailed one, three ringed females and one plain one; two of the long-tailed males carry a ring too."}
The four steps, drawn for an example. A ring marks an animal that carries the preference, and a short bar in its body marks alleles for a long tail. The numbers are made up, and real changes take many generations.
:::
:::

The third step is the centre of the argument, and it needs no trick. The alleles can lie on different chromosomes. They come together because of *who mates with whom*. A small count shows it.

::: example ex:e1-09-a-link-appears (A link appears in one generation)
Take animals with one set of chromosomes, to keep the count short. Half of all animals carry an allele for a long tail, half carry an allele for the preference, and the two are independent. So one quarter carry both. A choosy female mates only with a long-tailed male. The others mate at random. Each allele of a young comes from its mother or from its father with equal chance.

*Young of choosy mothers.* The father always has the tail allele and the mother has it in half of the cases, so a young gets it with the chance $0.5 \times 1 + 0.5 \times 0.5 = 0.75$. In the same way it gets the preference with the chance $0.5 \times 1 + 0.5 \times 0.5 = 0.75$. Both together: $0.75 \times 0.75 = 0.5625$.

*Young of the other mothers.* The chance of the tail allele is 0.5, and of the preference $0.5 \times 0 + 0.5 \times 0.5 = 0.25$. Both together: $0.5 \times 0.25 = 0.125$.

*All young.* Half come from each kind of mother. The tail allele is now in $(0.75 + 0.5)/2 = 0.625$ of them, up from 0.5. Both alleles are in $(0.5625 + 0.125)/2 = 0.344$. If the two were still independent, it would be $0.625 \times 0.5 = 0.3125$.

*What it means.* Among the young with the tail allele, $0.344/0.625 = 0.55$ carry the preference. Among the others it is less, 0.42. The preference itself is still at 0.5. But from now on, whenever long-tailed males are chosen, the preference is carried along.
:::

The process has no brake of its own. Fisher saw that the two could run away together, faster and faster, until the cost of the trait stops them. In 1981 Russell Lande put the idea into a model with many genes [@lande1981]. It showed that where such a process ends can depend on chance. Two populations with the same start can end with different ornaments.

## A test with flies

If the idea is right, then somebody who selects *only the males* should change the *females* as well. Gerald Wilkinson and Paul Reillo did this with the stalk-eyed flies.

::: evidence ev:e1-09-stalk-eyed-flies (Does selection on males change females?)
*Question.* When only the eye span of males is selected, does the preference of the females change too?

*Method.* In some lines the males with the widest eyes for their body became fathers for 13 generations. In others it was the males with the narrowest. Then females of each line chose between a male with a wide span and one with a narrow span [@wilkinson1994].

*Control.* One population was not selected and lived in the same laboratory. It shows what the females did without selection.

*Result.* Females of the wide lines and of the unselected population preferred the wide males. Females of the narrow lines preferred the narrow ones.

*Rules out.* Nobody had selected the females. So a preference that has no tie to the genes of the male trait is ruled out for these flies.

*Open.* A tie between trait and preference is needed for the Fisher process, but it does not show that the process made the stalks. Females might also gain something else from wide males.
:::

How common are such ties? Michael Greenfield and others collected the studies that had measured them. A tie that chance does not easily explain was found in fewer than 20 percent of the species [@greenfield2014]. So the process is possible, one of its steps has been seen, and it is not known how often it is at work.

Another survey looked at 90 studies on 55 species. Attractive fathers had attractive sons, as Fisher's idea needs. But their young did not live longer or have more young of their own in a way that the data could show [@prokop2012]. That is a poor result for the thought that females choose "good genes" for survival.

## Fourth answer: the preference was there first

Guppies, *Poecilia reticulata*, are small fish of the streams of Trinidad. When an orange fruit falls into the water, they rush to it and eat. Male guppies have orange spots, and in many streams the females prefer males with much orange. Is a male a kind of fruit?

::: definition def:e1-09-sensory-bias (Sensory bias) {lean="none: a term of biology, not a statement of mathematics"}
A **sensory bias** is a tendency of the senses or the nervous system to respond more to some signals than to others. It exists before the trait of the other sex that makes use of it.
:::

::: evidence ev:e1-09-orange (Do guppies like orange, or orange males?)
*Question.* Did the response to orange begin with food and not with mates?

*Method.* Helen Rodd and others offered small coloured objects to guppies and measured how strongly the fish came to each colour. They did this for several populations and compared the counts with how strongly the females of each population preferred orange males [@rodd2002].

*Control.* Objects of other colours were offered too, and males were tested as well as females. If orange matters only for choosing a mate, males should not care about orange objects.

*Result.* Guppies of both sexes came more to orange than to any other colour. The strength of this response explained 94 percent of the differences between populations in the preference for orange males.

*Rules out.* It rules out that orange matters to guppies only in mating.

*Open.* The study compares populations of today. That the response to food is *older* than the spots is an inference.
:::

To show that a preference is older, you need a family tree. Alexandra Basolo gave small plastic swords to male platyfish, *Xiphophorus maculatus*, a species whose males have no sword on the tail. The females preferred the males with the sword [@basolo1990]. Females of a more distant genus without swords did so as well [@basolo1995].

It looked as if the preference came before the sword. Later a tree of all 26 species in the genus put a sword in their common ancestor, so that the platyfish must have *lost* it [@kang2013]. Then the females of the platyfish may have kept an old preference for a real sword, and the test in the distant genus carries the argument.

## Which answer is right?

::: compare cmp:e1-09-four-answers (Four answers to one question)
| | What the choosy female gets | What must be true | A test in this chapter |
| --- | --- | --- | --- |
| Direct gain | more eggs, food, safety or help now | the mate gives something, and it raises the count of young | meals of bush-crickets, with two results |
| Costly signal | a male in good condition | weak males pay more for the same signal | carotenoids and the beaks of finches |
| Fisher process | sons that are chosen | alleles for trait and preference sit together | selected stalk-eyed flies |
| Sensory bias | at first nothing | the response is older than the trait | orange objects, plastic swords |
:::

They are not four rivals of which one must win. A bias can start a preference, the Fisher process can carry it further, and in the end only males in good condition can pay for the trait. For most species the honest answer today is that some parts have been tested and the rest is open.

::: check chk:e1-09-daughters
In step 3 of @mech:e1-09-fisher-process a son shows a long tail and a daughter shows a preference. What does the son carry that nobody can see in him? Why does this matter for step 4?
:::

::: check chk:e1-09-name-the-answer
Which of the four answers does each finding support? (a) Females of a spider prefer males that shake the web like a caught fly, and hungry females do so most. (b) Males with parasites sing less, and females go to those that sing much. (c) A breeder selects male finches with longer tails, and after some generations the females prefer longer tails.
:::
