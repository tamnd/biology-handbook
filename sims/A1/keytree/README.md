# keytree

The simulation of A1, Chapter 2. An identification key asks yes or no questions until one species is left. How many questions does it need, and does the order of the questions matter?

## The input

`animals.csv` has the ten animals of a card game and eight traits: bath sponge, moon jelly, planarian, common starfish, sea squirt, common carp, common earthworm, garden snail, garden spider and honey bee. The animals are real. The table was made by hand for this program from common knowledge of the adult animals, and it has no source. Use it to learn about keys and not as data about animals.

| Trait | What yes means |
| --- | --- |
| `lives_on_land` | the adult lives on or in the soil or on plants |
| `two_openings` | the gut has a mouth and a second opening |
| `many_equal_cuts` | more than two cuts through the middle give two equal halves |
| `jointed_legs` | the animal has legs with joints and a hard outer cover |
| `row_of_rings` | the body behind the head is a row of rings that you can see |
| `backbone` | the animal has a backbone |
| `coiled_shell` | the animal has a coiled shell |
| `fixed_to_the_ground` | the adult is fixed to the ground and does not walk or swim |

## The model

A key starts with all animals in one group. A question splits the group into yes and no. Each of the two groups gets a question of its own, until each animal has its own end. A question that does not split a group is not asked there. The path of an animal is the number of questions from the start to its end.

The program builds keys in three ways:

- **The halving rule.** Ask the question that splits the group most evenly. With equal splits, take the one that stands first in the table.
- **A fixed order of the traits.** Ask the first trait of the order that splits the group. The program tries all 40,320 orders of the eight traits.
- **By chance.** Ask one of the questions that split the group, each with the same chance.

A key with a longest path of k questions has at most 2^k ends. So N species need a longest path of at least the logarithm of N in base 2, rounded up. For ten animals this is 4.

## Run

```sh
cd sims
go run ./A1/keytree -out A1/keytree/out
```

Flags: `-seed` (20270101); `-runs` (20000), the number of keys by chance; `-table`, a CSV file of your own with the columns `animal`, `scientific_name` and up to nine traits with the answers yes and no; and `-out`. With no `-out`, the program prints a summary of one line. It stops with an error when two animals have the same answers, because no key can tell them apart.

## Output

- `keys.csv`: three whole keys, "halving", "worst order" and "chance", for a figure. Each row is a question or an end. `node` and `parent` give the tree, and `answer` is the answer that leads from the parent to this row. `depth` is the number of questions before it, and `animals_left` is the size of the group. Then comes the `trait` of the question or the `animal` of the end. "Worst order" is the first order with the greatest longest path. "Chance" is the first of the keys by chance.
- `orders.csv`: how many of the 40,320 orders give each longest path.
- `chance.csv`: the same for the 20,000 keys by chance.
- `every-key.csv`: for 2 to 8 species, all keys that are possible when each split of each group has a question: their number, the bound, and the smallest, greatest and mean longest path.
- `sizes.csv`: for 1 to 64 animals in a row, where a question can cut the row at each place: the bound, the longest and the mean path by the halving rule, the same when the questions take away one animal at a time, and the exact mean path by chance.
- `summary.json`: the numbers for the ten animals.

For the ten animals:

| Key | Longest path | Mean path |
| --- | --- | --- |
| The bound | 4 | |
| Halving rule | 4 | 3.4 |
| All orders | 4 in 4,060 orders, 5 in 8,912, 6 in 22,044, 7 in 5,304 | 3.4 to 4.7 |
| By chance, 20,000 keys | 4 in 2,058 keys, 5 in 4,421, 6 in 10,897, 7 in 2,624 | 4.00 on average |

So one order in ten reaches the bound, and one key by chance in ten does so too. The key "worst order" has a longest path of 7 and a mean path of 4.2. For this table the halving rule finds a key at the bound with no search.

## Tests

A path is a whole number, so the tests of paths permit no error. The seeds are fixed, so each test gives the same result on each run.

- No key has a longest path below the bound, and some keys reach it, for 1 to 8 species. The test makes every key that is possible: 1 x 3 x 5 x ... x (2N - 3) keys for N species, which is 135,135 keys for 8 species. The greatest longest path is N - 1.
- All 40,320 orders of the eight traits of the ten animals give a key, and none has a longest path below 4.
- The halving rule reaches the bound for each number of animals from 1 to 64 when each group can be cut in half. The mean path is the smallest that is possible, k + 2(N - 2^k)/N with k the logarithm rounded down. For the ten animals the longest path is 4 and the sum of the paths is 34.
- No key by chance goes below the bound, in 4,000 keys from 200 tables with 2 to 64 animals and random answers.
- For animals in a row, the mean path of a key by chance is 2(1 + 1/2 + ... + 1/N) - 2. The test has 20,000 keys for each of N = 4, 10 and 30. The mean may be off by 4 standard errors, at most 0.02, because the keys are built by chance. With a new seed, a correct program would fail one of these comparisons about once in 16,000.

## Things to change

- Make a table of your own with ten species of a garden and run it with `-table`.
- Take the column `lives_on_land` out of a copy of the table. The longest path of the halving rule goes from 4 to 6, because most of the traits that are left split off one or two animals at a time.
- Read the columns `halving_longest` and `one_at_a_time_longest` of `sizes.csv` for 64 animals: 6 and 63.

## What the model leaves out

Each answer in the table is certain. A person with a real animal can give a wrong answer, and a key with a short path has no question left that finds the mistake. A good key starts with traits that are easy to see, and the program does not know which ones are easy. Some species are common, and a key for daily use can give them the short paths. The halving rule looks at one question at a time, so on some tables another key has a shorter path. A key tells which animal it is. It does not tell which animals are close relatives: a branch of a key is not a branch of the tree of life.
