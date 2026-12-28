---
title: A key for ten animals
---

On 27 March 1689 Richard Waller laid two large sheets before the Royal Society in London. They held painted pictures of herbs that grew near the city, set in a table. A person with an unknown herb looked at its root, its leaves and its flower, followed the table, and arrived at a name [@griffing2011]. Nobody had to read the whole of a thick book for it.

In 1778 Jean-Baptiste de Lamarck used the same idea with words in a book on the plants of France. Each step gave two statements, and the reader took the one that fitted [@griffing2011]. Such a list of questions is an [[identification-key>|identification key]]. People still use it in the field, on paper and on the telephone.

## A key made by hand

Let us make one for ten animals: the breadcrumb sponge, the moon jellyfish, the flatworm *Dugesia*, a roundworm, the earthworm, the garden snail, the mealworm beetle, the garden spider, the common starfish and the zebrafish. The roundworm is *Caenorhabditis elegans*. It is so thin that you can hardly see it without a lens. It lives in rotting plants, and laboratories all over the world keep it [@brenner1974; @celegans1998]. The questions come from this chapter. @fig:a1-02-key-ten shows the key.

::: figure fig:a1-02-key-ten {fig=a1-02-key-ten width=1 alt="A key that runs from left to right. The first question is: front end? Yes leads to: hard parts? Yes leads to: jointed legs? Yes leads to: six legs?, which separates the beetle from the spider. No leads to: shell outside?, which separates the snail from the fish. No hard parts leads to: rings?, with yes for the earthworm and no for: flat?, which separates the flatworm from the roundworm. No front end leads to: even all round? Yes leads to: five arms?, which separates the starfish from the jellyfish. No leads to the sponge. Solid lines mean yes, dashed lines mean no."}
A key for ten animals. Follow the solid line for yes and the dashed line for no. "Hard parts" means a shell, a hard skin or bones, and "even all round" means more than one mirror.
:::

::: example ex:a1-02-walk-the-key (One animal through the key)
You hold a garden spider in a glass. *Front end?* Yes, there is a head end with eyes. *Hard parts?* Yes, a hard skin. *Jointed legs?* Yes. *Six legs?* No, eight. The key ends at the spider, after four questions.

Now the sponge. *Front end?* No. *Even all round?* No. It ends after two.

Count the questions for all ten. The beetle, the spider, the snail, the fish, the flatworm and the roundworm need four each. The earthworm, the starfish and the jellyfish need three each, and the sponge needs two. Together this is $6 \times 4 + 3 \times 3 + 2 = 35$, so the mean is $35/10 = 3.5$ questions.
:::

Why nine questions in the picture, when you never need more than four? Each question cuts one group into two. You begin with one group of ten and you want ten groups of one, so nine cuts are needed. But you answer only those on your own path.

Another key could ask for one animal after the other: "is it a sponge?", then "is it a jellyfish?", and so on. That key has nine questions too, and a person with the last animal has to answer all nine. The form of the key matters. How short can the longest path be?

## The longest path cannot be shorter than this

One question with two answers can at best cut a pile in half. If four animals are left, one more question cannot finish the work, whatever you ask.

::: proposition prop:a1-02-longest-path-of-a-key (The longest path of a key)
Let a key of yes or no questions give each of $N$ species its own end, with $N \ge 1$. Then at least one path from the start to an end has $\log_2 N$ questions, rounded up, or more.
:::

The number $\log_2 N$ tells how often you must double 1 to get $N$. For $N = 8$ it is 3, because $2 \times 2 \times 2 = 8$. Eight species need a path of three questions, and nine species need one of four.

::: proof
We count ends. Let $d$ be the number of questions on the longest path. We show that the key has at most $2^d$ ends.

If $d = 0$, there is no question. The key is one end, and $2^0 = 1$. So the claim holds.

Suppose that it holds for keys whose longest path has fewer than $d$ questions. Take a key whose longest path has $d$. Its first question leads to two smaller keys, one for yes and one for no. In each of them the longest path has at most $d - 1$ questions. So each has at most $2^{d-1}$ ends. Together the two have at most $2^{d-1} + 2^{d-1} = 2^d$ ends. So the claim holds for $d$ too, and step by step it holds for all.

Each species has its own end, so there are at least $N$ ends. Hence $2^d \ge N$. This says that $d$ is at least $\log_2 N$. The number $d$ counts questions, so it is whole, and it is at least $\log_2 N$ rounded up.
:::

For ten animals: $2^3 = 8$ is too small and $2^4 = 16$ is enough. So no key for ten has a longest path below four, and our key reaches four. This answers the second prediction. For a thousand species ten questions could be enough, because $2^{10} = 1024$. For a million twenty could do, because $2^{20} = 1048576$.

Real keys are longer than this, for three reasons. No feature parts the species into equal halves each time. Good questions must be easy to answer in the field, on a young animal as well as on an old one. And people make mistakes.

::: example ex:a1-02-mistakes-on-the-path (What does a long path cost?)
Suppose that you answer each question rightly in 95 of 100 cases, and that one slip leads to a wrong end. These are made-up numbers. On a path of four questions you arrive at the right end with the chance
$$ 0.95^4 = 0.81. $$
On the path of nine questions of the other key it is $0.95^9 = 0.63$. A short path is not only faster. It also gives fewer chances to go wrong.
:::

::: simulation sim:a1-02-keytree (Many keys for the same species) {sim=keytree}
The program `keytree` has ten animals of its own, among them a sea squirt, a carp and a honey bee, and a table with eight yes or no traits. The table was made by hand from common knowledge of adult animals, and it has no source. The program builds keys in three ways: it asks the question that cuts the group most evenly, or it asks the traits in a fixed order, or it picks each question by chance. It writes the paths to `sims/A1/keytree/out/`. Even cuts give a longest path of 4, the least that the proposition permits, and a mean path of 3.4. The program also tries all 40,320 orders of the eight traits. Only 4,060 of them reach 4, and 5,304 have a longest path of 7.

*What it leaves out.* Every answer in the table is certain, but a person makes mistakes. All animals are met equally often. The program does not know which traits are easy to see.

*What to change.* Write a table with our ten animals and our nine questions, and give it to the program with `-table`. Before you run it, say which longest path the even cuts will give.
:::

## The stranger gets its place

Now take the animal from the pool through the key. *Front end?* Yes. *Hard parts?* It has plates, but no shell, no hard skin and no bones. So the answer is no. *Rings?* Yes, 26. The key says *earthworm*.

That is wrong, and it is useful. A key knows only the species that are in it. Everything that you put in comes out as one of the ten. A key for ten animals would call a tiger a spider or a fish. So the end of a key is a claim to be checked: compare the animal with the description, and see what does not fit. An earthworm has no feelers, no plates and no lobes with bristles on its sides.

But what led to the end does fit: one mirror, a front, no hard skin, true rings, and paired bristles. These are the signs of the annelids. The stranger is a ringed worm of the sea, a relative of the earthworm, in a coat of plates. For the name of the species you now open a key for the scale worms of your coast.

::: lab lab:a1-02-ten-cards (Ten cards, two reasons each) {kind=home kit=kitchen hazard=0 minutes=60 days=1 replicates=3 people=none control="the same ten cards sorted by colour and size, without the questions of the chapter"}
*Question.* Do the questions of this chapter lead different people to the same groups for the same animals?

*Your prediction.* Out of ten cards, how many will you and a friend put into the same group? Write down one number for sorting by the look, and one for sorting by the questions.

::: safety
This lab uses pictures and no living animals. If you take the photographs yourself, touch no jellyfish, cone snail, spider, caterpillar or wild mammal. Leave each animal where it is, and put each stone back as it lay. Keep away from waves and from deep water.
:::

*You need.* Kit 0, the kitchen: ten cards of paper, a pencil, a small mirror, and ten photographs or drawings of animals that you cannot name. A friend can choose them from a field guide and cover the names.

*Steps.*

1. Number the cards from 1 to 10, and put one picture on each. The friend keeps a list with the true groups.
2. *The control.* Sort the cards by colour and size into as many heaps as you like. Write down the heaps. Let the friend do the same on another table, and compare.
3. Shuffle the cards. Take the first, and answer in writing: mirrors, front end, rings, openings, hard parts. Write "not seen" where the picture does not show it.
4. Place the animal in a group: sponge, cnidarian, flatworm, roundworm, annelid, mollusc, arthropod, echinoderm or vertebrate. Give two reasons from your answers.
5. Do this with all ten. Let the friend do it too, without looking at your sheet.
6. Count the cards on which you two agree, and then the cards on which each of you agrees with the list.
7. Do the whole lab with three sets of ten cards.

*From counts to an answer.* Make a table with one row for each set and two columns, sorting by looks and sorting by questions. Look first at the cards that got two good reasons and a wrong group. They are worth more than the right ones. Find the question that led you astray.

*What could be wrong.* You may know the animal, and then the questions did no work. Take that card out. Photographs hide the belly, so a missing answer is the fault of the picture. Three sets are few, so a difference of one card says nothing.
:::

::: check chk:a1-02-key-for-five
What is the least possible longest path in a key for five species? Draw such a key as a tree, with the letters A to E at the ends.
:::

::: check chk:a1-02-tiger
Take a tiger through the key of @fig:a1-02-key-ten. Which answers do you give, and why does the key not notice its mistake?
:::

::: check chk:a1-02-key-is-not-tree
In the key the snail stands next to the fish. Does this mean that they are near relatives? Give the reason.
:::
