---
title: A colony of beans
---

Put four dry beans on a sheet of paper. This is a colony of four animals. Now toss a coin for each of them. Heads, and the animal has a young one: lay one more bean beside it. Tails, and it dies: take the bean away. Births and deaths are equally likely, so the mean stays at four. Will your colony be there after six rounds?

::: lab lab:f5-12-coins-of-birth-and-death (Coins of birth and death) {kind=home kit=kitchen hazard=1 minutes=50 replicates=10 people=none control="the mean of all ten colonies, which the model says stays at four, against each single colony"}
*Question.* Ten colonies start with four beans each. In every round each bean has the same chance to become two or to be taken away. How many colonies are gone after six rounds, and what happens to the mean?

*Your prediction.* Write down two numbers: how many of the ten colonies will be empty, and how many beans the largest one will hold.

::: safety
Dry beans and coins can choke a small child or a pet. Count the pieces before and after, and keep them away from children under four. Do not eat the beans that you have used, because raw kidney beans make people ill.
:::

*You need.* About 40 dry beans or paper clips, a few coins of the same kind, paper and a pen.

*Steps.*

1. Draw a circle on the paper and put 4 beans into it. This is colony 1 at round 0.
2. Toss one coin for each bean that is in the circle now. You can throw several coins together and count the heads.
3. For each head add one bean. For each tail take one bean away. With 4 beans and 1 head, 2 beans are left.
4. Write the number into the table. This was round 1.
5. Do six rounds. If the circle is empty, write 0 for all rounds that are left. Zero is a trap.
6. Do the same for ten colonies. Two people can share the work, one to toss and one to write.

| Colony | Round 0 | 1 | 2 | 3 | 4 | 5 | 6 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 4 | | | | | | |
| 2 | 4 | | | | | | |
| Mean of ten | 4 | | | | | | |

*Analysis.* Draw the ten colonies as ten lines on one graph, with the rounds to the right and the beans upwards. Draw the means of the rounds as a thick line. Count the colonies at 0 after round 6. Then find the mean without the empty colonies, and compare it with 4.

*What could be wrong.* A bean that is added in a round must wait for its first coin until the next round. A coin that you spin on the table can favour one side, so toss it.

*Cleaning.* Count the beans back into their jar, look under the table, and wash your hands.

*Next.* Start with 1 bean, and then with 12. Which colonies are lost more often? Then change the game: take a dice in place of the coin, and let 1 to 4 mean a birth.
:::

## What to expect

Use the one-step idea of the last section. Let $q$ be the chance that the line of one bean is gone after a certain number of rounds. After one round it is $1/2$. For one round more, think of the first coin. Tails: the line is gone. Heads: there are two beans, and both lines must be gone one round sooner. So

$$ q_\text{next} = \frac{1}{2} + \frac{1}{2}\,q^2 . $$ {#eq:f5-12-bean-line}

| Rounds | Chance for one bean | Chance for four beans |
| --- | --- | --- |
| 1 | 0.500 | 0.06 |
| 2 | 0.625 | 0.15 |
| 3 | 0.695 | 0.23 |
| 4 | 0.742 | 0.30 |
| 5 | 0.775 | 0.36 |
| 6 | 0.800 | 0.41 |

After six rounds the chance is 0.41. So about 4 of your ten colonies should be empty. Two or six would be no surprise, because ten colonies are a small number too.

And the mean? In each round a coin adds 1 or takes 1 away, which adds a variance of 1 for each bean on the table. With 4 beans on average the variance is 24 after six rounds. The standard deviation of one colony is $\sqrt{24} = 4.9$. For the mean of ten colonies divide by $\sqrt{10}$, which gives 1.5. So expect a mean between 2.5 and 5.5.

If the mean stays near 4 and four colonies are empty, the other six must hold about 7 each. A visitor who counts only the living colonies thinks that beans do well. The lost ones have left no trace.

::: check chk:f5-12-lab-visitor
In the lab the ten colonies hold 40 beans in all after six rounds, and four colonies are empty. What is the mean of the colonies that are left? Why is this no sign that they are better?
:::
