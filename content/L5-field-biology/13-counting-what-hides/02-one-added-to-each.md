---
title: One added to each
---

It is raining, and An has made the smallest pond in the world: a cup with four beans, two of them with a pencil line. An closes both eyes and takes out two. Neither has a line. The rule of the last section says $2 \times 2 / 0$, and there is no such number.

A hand can pick exactly the two plain beans, so the rule needs a repair.

## All the hands of a small cup

Call the marked beans A and B and the plain ones c and d. There are six possible hands: AB, Ac, Ad, Bc, Bd, cd. If the hand does not care, each comes equally often. One of the six has no marked bean, four have one, and one has two.

Douglas Chapman published a repair in 1951 [@chapman1951]. Add one to each of the three counts, reckon as before, and at the end take one away.

$$ \hat N = \frac{(M+1)(C+1)}{R+1} - 1 $$

The bottom is never zero. For the cup, $M$ and $C$ are both 2, so the top is $3 \times 3 = 9$.

::: example ex:l5-13-cup-of-four (Six hands, one mean)
*No marked bean*, one hand: $9 / 1 - 1 = 8$. *One marked bean*, four hands: $9 / 2 - 1 = 3.5$. *Two marked beans*, one hand: $9 / 3 - 1 = 2$.

*The mean of all six hands:*
$$ \frac{8 + 4 \times 3.5 + 2}{6} = 4 $$
:::

The cup has four beans, and the mean is four. No single hand gives four. The rule misses in both directions, and over all hands the misses cancel. A rule with this habit is called *unbiased*. This does not say that your answer today is right.

## It works for larger jars, too

::: proposition prop:l5-13-chapman-unbiased (The Chapman estimate does not pull to one side)
A closed place has $N$ animals, and $M$ of them are marked. A second catch takes $C$ animals, and $R$ of them carry a mark. Every animal is equally likely to be in the second catch, so every group of $C$ animals has the same chance. Let $M + C$ be at least $N$. Then the mean of
$$ \frac{(M+1)(C+1)}{R+1} - 1 $$
over all possible second catches is equal to $N$.
:::

*Closed* means that between the two catches no animal comes, goes, is born or dies, and that no mark is lost.

The proof needs one sign: $\binom{n}{k}$ is the number of ways to choose $k$ things out of $n$. For the cup, $\binom{4}{2} = 6$. When $k$ is larger than $n$ there is no way, and the number is 0.

::: proof
We speak of beads: $M$ red ones, $N - M$ white ones, and a hand of $C$.

*Step 1. Count the hands.* There are $\binom{N}{C}$ hands, all with the same chance. For a hand with $r$ red beads, choose $r$ of the $M$ red ones and $C - r$ of the white ones. This gives $\binom{M}{r}\binom{N-M}{C-r}$ hands.

*Step 2. Say what to show.* We show that the mean of $(M+1)(C+1)/(R+1)$ is $N + 1$. To find it, add up this value over all hands and divide by the number of hands.

*Step 3. A swap.* A club with $M + 1$ people sends a team of $r + 1$ with a captain. Choose the captain first and then $r$ others: there are $(M+1)\binom{M}{r}$ ways. Or choose the team first and then its captain: there are $(r+1)\binom{M+1}{r+1}$ ways. Both count the same teams, so both are equal. Divide by $r + 1$:
$$ \frac{M+1}{r+1}\binom{M}{r} = \binom{M+1}{r+1} $$

*Step 4. A second jar.* Add up $(M+1)/(R+1)$ over all hands. By Steps 1 and 3 the hands with $r$ red beads give $\binom{M+1}{r+1}\binom{N-M}{C-r}$. Read this as a count in another jar. It has one more red bead, so $N + 1$ in all, and from it we take larger hands of $C + 1$ beads. The product counts the larger hands with $r + 1$ red beads. Let $r$ run through 0, 1, 2 and so on. The sum counts all larger hands with at least one red bead.

*Step 5. Here the condition enters.* Did we miss the larger hands with no red bead? Such a hand needs $C + 1$ white beads. There are $N - M$ white ones, and because $M + C$ is at least $N$, this is at most $C$. So there is no such hand. The sum counts every larger hand, and there are $\binom{N+1}{C+1}$ of them.

*Step 6. The same swap again.* We still have the factor $C + 1$. By Step 3, with $N$ and $C$ in place of $M$ and $r$, $(C+1)\binom{N+1}{C+1} = (N+1)\binom{N}{C}$. Divide by the number of hands, $\binom{N}{C}$, and the mean is $N + 1$.

*Step 7. Take one away.* The mean of the estimate is $N + 1 - 1 = N$.
:::

Read Step 4 twice. The ones that we added are one more red bead and one more place in the hand.

## When the condition does not hold

Mark 50 of 200 fish and catch 50. The sum is 100, far below 200. Now some larger hands are missing from the sum in Step 5, so the mean comes out too small. How much? We worked it out exactly from Step 1. For 5 beans with 2 marked and a hand of 2, the mean is 4.70. For 200 fish with 25 and 25 it is 195.8. With 50 and 50 the pull is too small to see, because a hand with no mark almost never comes. A textbook asks for at least seven marked animals in the second catch [@krebs2021].

::: example ex:l5-13-chapman-jar (The jar of 40 and 50 once more)
$$ \hat N = \frac{41 \times 51}{11} - 1 = 189.1 $$

The simple rule gave 200.
:::

*Ten minutes with four slips of paper.* Write A, B, c and d on the slips and fold them. Draw two, count the capitals, put them back and shake. Do this 30 times. Write 8, 3.5 or 2 for each draw and take the mean. How near to 4 is it?

You have only one second catch. How far off can this one be?
