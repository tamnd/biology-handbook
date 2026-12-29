# fatloss

The simulation of M2, Chapter 11. When 10 kg of fat are burned with oxygen, what goes in, what comes out, and in which form do the atoms of the fat leave?

This is a balance of atoms. It knows nothing about a body, and it gives no advice on weight or diet. For such a question, ask a doctor or a nurse.

## The model

The fat C55H104O6 stands for the mixture of fats in the human body (`meerman2014`). The program balances

    a fat + b O2 -> c CO2 + d H2O

One molecule CcHhOo gives c molecules of carbon dioxide and h/2 of water. The oxygen that they hold and that was not in the fat comes from the air. The program takes 4 molecules, so that all numbers are whole, and divides by the largest common divisor. The masses follow from the atomic weights 12.011, 1.008 and 15.999. All numbers are whole numbers and fractions, and the program rounds only when it prints. There is no chance in the model.

**Where the fat's own mass goes.** Its carbon leaves in carbon dioxide, and its hydrogen in water. Its six oxygen atoms need a rule, because both products hold oxygen and the balanced equation does not say which atom ends where. The program has the rule of Meerman and Brown: carbon dioxide and water share the six atoms in the ratio 2 to 1, so four go to carbon dioxide and two to water. Their reason has two parts:

- In the body, carbon dioxide and water exchange their oxygen atoms quickly, through carbonic acid. Lifson and co-workers showed this in 1949 with heavy oxygen (`lifson1949`). So no oxygen atom of the fat belongs to one of the two products.
- One molecule of carbon dioxide holds two atoms of oxygen, and one molecule of water holds one. The authors divide the six atoms in this ratio.

The page of the journal refused our request, so we read this passage of the paper as other pages quote it, and the calculation in the entry 111261 of BioNumbers. The paper has a correction (BMJ 2014;349:g7782), which we could not read. The numbers here do not rest on it, because the program calculates them again.

The rule is a way to keep the books and not a measurement of single atoms. So the program also prints what other rules give.

## Run

```sh
cd sims
go run ./M2/fatloss -out M2/fatloss/out
```

Flags: `-fat` (C55H104O6), a formula with C, H and O; `-kg` (10), the mass of the fat; `-rule` (2/3), the share of the fat's own oxygen atoms that go to carbon dioxide; and `-out`.

## Output

- `masses.csv`: the molecules and the masses of all four substances, and how much of the mass of each product was in the fat.
- `rules.csv`: the share of the fat's own mass in carbon dioxide and in water, for four rules.
- `summary.json`: the main numbers.

With the default settings the equation is

    C55H104O6 + 78 O2 -> 55 CO2 + 52 H2O

10 kg of fat take 28.97 kg of oxygen and give 28.10 kg of carbon dioxide and 10.87 kg of water. Of the fat's own mass, 84.1 percent (8.41 kg) leaves as carbon dioxide and 15.9 percent (1.59 kg) as water. With other rules for the oxygen, the share of carbon dioxide is:

| Rule for the six oxygen atoms of the fat | Carbon dioxide | Water |
| --- | --- | --- |
| all of it to water | 76.7% | 23.3% |
| two of three atoms to carbon dioxide | 84.1% | 15.9% |
| as in the products | 84.3% | 15.7% |
| all of it to carbon dioxide | 87.8% | 12.2% |

## Tests

- Five equations known from books: the default fat, tristearin C57H110O6 (2 molecules with 163 O2), triolein, palmitic acid and glucose.
- The atoms agree and the numbers are the smallest ones for 217 fats, with 36 to 66 carbons in their three chains and up to 6 double bonds.
- 10 kg of fat take 29 kg of oxygen and give 28 kg of carbon dioxide and 11 kg of water, to the nearest kilogram, as in the paper. The masses on both sides are equal as whole numbers.
- 84 percent of the fat's mass leaves as carbon dioxide and 16 percent as water, compared with the sum that the paper does by hand: 661 + 64 of 861.
- The second fat, tristearin, against numbers worked out by hand: 83.97 percent, and 29.252 kg of oxygen for 10 kg.

## Things to change

- Run `-fat C57H104O6`, triolein, the main fat of olive oil. How much do the masses change?
- Run `-rule 0` and `-rule 1`. The oxygen of the fat is 11 percent of its mass, so no rule can move the answer by more than that.
- Run `-fat C6H12O6`. Glucose brings much of its oxygen with it. Compare the oxygen from the air with that of the fat.

## What the model leaves out

The balance takes a fat that is burned completely. In a body, fat is only one of the fuels, and some of its carbon can leave in other forms, such as ketone bodies in the urine. The model has no time, no energy and no person in it: it does not say how fast fat is burned, or why. Body fat is a mixture whose composition differs between people. Breathing faster burns no more fat: the balance says in which form the atoms leave, not what makes them leave.
