---
title: Expected numbers
---

A ratio is a statement about chances, but a count is a set of whole numbers. To compare the two you must put them in the same form. The easy way is to carry the ratio over to the count. Suppose a cross should give three round seeds for every wrinkled one, and a plant bore 7,324 seeds in all. How many round and how many wrinkled should you expect? The answer is the ratio applied to the total, and it is the first thing to work out before any test.

A ratio such as three to one divides the offspring into parts. Three to one has four parts in all: three of them round, one wrinkled. So a fraction $3/4$ of the seeds should be round and $1/4$ wrinkled. These fractions are the chances from @sec:two-rules-of-chance, read as shares of a large count. Multiply each fraction by the total and you have the number of each kind that the ratio predicts. That number has a name.

::: definition def:expected-number (The expected number)
The **expected number** of a class of offspring is the total count multiplied by the fraction of the offspring that the ratio gives to that class:
$$ E = N \times p, $$
where $N$ is the total number counted and $p$ is the fraction, between 0 and 1, that the ratio assigns to the class. The expected numbers of all the classes add up to $N$.
:::

The expected number is almost never a whole number, and that is correct. It is not a prediction that you will count exactly that many seeds. It is the long-run average: the number you would approach if the same cross were repeated without end. A single count scatters around it. Keep the expected numbers to one or two decimal places, and do not round them to whole seeds, because the test in @sec:when-does-a-count-fit uses them as they are.

::: example ex:g1-03-expected-monohybrid (Expected numbers for a three-to-one cross)
Mendel counted 7,324 seeds from selfed hybrids and read the ratio as three round to one wrinkled [@mendel1866]. What numbers does three to one predict?

Three to one has four parts, so round takes the fraction $3/4$ and wrinkled takes $1/4$. With $N = 7{,}324$,
$$ 7{,}324 \times \tfrac{3}{4} = 5{,}493 \quad\text{round}, $$
$$ 7{,}324 \times \tfrac{1}{4} = 1{,}831 \quad\text{wrinkled}. $$
The two expected numbers add to $5{,}493 + 1{,}831 = 7{,}324$, the whole count, as they must. Mendel's real count was 5,474 round and 1,850 wrinkled, close to these but not equal to them.
:::

The same method works for any ratio, however many classes it has. A two-gene cross gives the four classes of the 9 : 3 : 3 : 1 pattern, which comes from the independent sorting of two genes (Th27, Chapter 2). Here the ratio has $9 + 3 + 3 + 1 = 16$ parts, so the fractions are $9/16$, $3/16$, $3/16$ and $1/16$. Multiply each by the total and you have four expected numbers.

::: example ex:g1-03-expected-dihybrid (Expected numbers for a nine to three to three to one cross)
Mendel's two-gene cross of seed shape and colour gave 556 seeds, which he sorted into four classes [@mendel1866]. What does 9 : 3 : 3 : 1 predict for each class?

The ratio has 16 parts, so with $N = 556$,
$$ 556 \times \tfrac{9}{16} = 312.75 \quad\text{round yellow}, $$
$$ 556 \times \tfrac{3}{16} = 104.25 \quad\text{round green}, $$
$$ 556 \times \tfrac{3}{16} = 104.25 \quad\text{wrinkled yellow}, $$
$$ 556 \times \tfrac{1}{16} = 34.75 \quad\text{wrinkled green}. $$
The four add to $312.75 + 104.25 + 104.25 + 34.75 = 556$. None is a whole number, and none needs to be: each is an average that a real count approaches, not a seed total you must see.
:::

You now have, for any cross, two sets of numbers in the same form: the numbers you counted and the numbers the ratio leads you to expect. @fig:g1-03-chisq-worked, which you meet in full later, lays the two sets side by side for the four-class cross. The gaps between them are the raw material of the test. A gap of a few seeds in a class of a hundred is nothing; a gap of forty would be a great deal. The next sections make "a few" and "a great deal" exact, first by asking how far a single count should stray by chance.

::: check chk:g1-03-why-fractions
A cross is expected to give offspring in the ratio 9 : 3 : 3 : 1. What fraction of the offspring does each class take, and why do the four fractions add to one?
:::

::: check chk:g1-03-not-whole
The expected number of wrinkled green seeds in Mendel's two-gene cross is 34.75, not a whole number. Why is it right to leave it as 34.75, and what would you lose by rounding it to 35?
:::

::: check chk:g1-03-expected-240
A three-to-one cross gives 240 offspring in all. Work out the expected number of each kind. Then say why a real count of 185 and 55 is not a sign that the ratio is wrong.
:::
