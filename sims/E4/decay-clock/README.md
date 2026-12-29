# decay-clock

A simulation of E4, Chapter 1. Chance decides when each atom decays. How can the atoms of a crystal then tell its age, and how good is the answer?

## The model

A crystal starts with parent atoms and no daughter atoms. With P parent atoms left, the next decay comes after a random wait with the mean 1/(lambda P), where lambda = ln 2 / half-life. Each decay turns one parent atom into one daughter atom. Nothing enters or leaves the crystal. The age follows from the numbers of daughter and parent atoms:

    t = ln(1 + D/P)/lambda

So equal numbers of parent and daughter give exactly one half-life. The true moment at which they are equal is a matter of chance.

The default half-life is 4,468 million years, the value of uranium-238 (Jaffey and co-workers 1971, `refs/jaffey1971.yaml`: 4,468.3 with an error of 2.4). The other numbers are made up. The numbers of parent atoms that are left follow the binomial distribution, so the exact mean and the exact spread of the age are sums with no chance in them. For a large crystal the spread is close to

    sqrt((e^(lambda t) - 1)/atoms)/lambda

## Run

```sh
cd sims
go run ./E4/decay-clock -out E4/decay-clock/out
```

Flags: `-atoms` (1000), an even number; `-half` (4468) and `-age` (3000), in million years; `-crystals` (2000); `-lost` (0), the share of the daughter atoms that leaves the crystal before it is measured; `-seed` (1) and `-out`. The program prints its tables, and with `-out` it also writes the files.

## Output

- `one.csv`: the atoms of one crystal through two half-lives, with the age that they give.
- `ages.csv`: how many of the 2,000 crystals have each number of parent atoms left, how many are expected, and the age that this number gives.
- `sizes.csv`: the spread of the age for crystals of 10, 100, 1,000 and 10,000 atoms, from the simulation, from the exact sum and from the short formula.
- `summary.json`: the main numbers.

| True age | Parent atoms | Daughter atoms | Age from the atoms |
| --- | --- | --- | --- |
| 0 | 1,000 | 0 | 0 |
| 1,117 | 819 | 181 | 1,287 |
| 2,234 | 702 | 298 | 2,281 |
| 3,351 | 606 | 394 | 3,229 |
| 4,468 | 509 | 491 | 4,353 |

Times are in million years. In this crystal the numbers were equal after 4,568 million years, and the atoms then gave 4,468. Of 2,000 crystals with the true age 3,000 the mean age is 2,997 and the standard deviation is 158 million years. The exact values are 3,002 and 157. The exact mean is a little above the true age, because one atom too few raises the age by more than one atom too many lowers it.

| Atoms at the start | Spread | Exact spread | Percent of the age |
| --- | --- | --- | --- |
| 10 | 1,769 | 1,760 | 58.7 |
| 100 | 501 | 501 | 16.7 |
| 1,000 | 156 | 157 | 5.2 |
| 10,000 | 49 | 50 | 1.7 |

## Tests

The seeds are fixed. The limit is 4 standard errors, unless a line says something else.

- Equal numbers of parent and daughter give exactly one half-life, for five half-lives and three sizes of crystal, to 1 part in a million million. Three daughters for each parent give two half-lives, and seven give three.
- The formula gives back the time that went into the law of decay, for ages from 0 to 20,000 million years.
- After decay one by one, the parent atoms that are left in 20,000 crystals follow the binomial distribution, with a chi-squared below 39.1 for 12 degrees of freedom.
- The mean moment at which half of 1,000 atoms are gone is the sum of 1/(lambda n) for n from 501 to 1,000.
- The mean and the spread of the age of 5,000 small crystals agree with the exact sums, for 20, 100 and 1,000 atoms and three ages, and also with a loss of daughter atoms.
- For 100,000 atoms the exact spread is within 0.1 percent of the short formula.
- A crystal that has lost daughter atoms always seems too young.

## Things to change

- Run `-atoms 100`. The spread grows from 158 to 501 million years.
- Run `-atoms 100000 -crystals 1000`. The spread is 16 million years, and all 1,000 crystals give an age within 5 percent of the true one.
- Run `-lost 0.1`. The mean age falls to 2,753 million years. Equal numbers before the loss now give 4,137. No larger crystal cures this fault.
- Run `-seed 2`. The same kind of crystal has equal numbers after 4,884 million years.

## What the model leaves out

Uranium turns into lead through a chain of other atoms, and the model takes the chain as one step. A real crystal can hold some lead from the start, and it can lose lead when it is heated. Real crystals hold far more atoms than 1,000, so chance in the decay matters little for them. The range of a real date comes from the measurement and from the half-life.
