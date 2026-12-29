# whois

The simulation of F11, Chapter 5. A table of genetic markers has no names in it. How many markers does it take until two people almost never agree?

## The model

All people here are invented. Each marker has two forms, A and B, and form A has the share q among all copies (one half by default). A person has two copies, one from each parent, so a person is AA, AB or BB. Two people agree at a marker when they have the same pair of forms.

- **Two unrelated people** agree at one marker with the chance q^4 + (2q(1 - q))^2 + (1 - q)^4. For q = 1/2 this is 3/8.
- **Two full siblings** get their copies from the same two parents. One quarter of the pairs share both copies and always agree. One half share one copy, and then the other copies must have the same form. One quarter share none, and they agree as often as unrelated people. For q = 1/2 this is 1/4 + 1/4 + 3/32 = 19/32.

The markers are independent, so for k markers the chance is the product: (3/8)^k and (19/32)^k. The program works out these numbers with fractions. Then it makes pairs of people by chance and counts the pairs that agree. It compares only pairs that it has made itself.

## Run

```sh
cd sims
go run ./F11/whois -out F11/whois/out
```

Flags, the numbers that you may change: `-q` (1/2), the share of form A; `-markers` (30), the number of markers in the last row of the table; `-crowd` (1000000), the people in the crowd; `-pairs` (200000), the pairs that are drawn for each number of markers; `-seed` (20270101), the start of the random numbers; and `-out`. With no `-out`, the program prints the result. The program reads no file and has no flag for one.

## Output

- `result.txt`: the result in words and two tables.
- `exact.csv`: the exact chances, and the pairs that one expects to agree in the crowd.
- `draws.csv`: the pairs that agreed in the draws, beside the expected numbers.
- `summary.json`: the main numbers.

| Markers | Two unrelated people agree | Pairs expected in a crowd of 1,000,000 | Two full siblings agree |
| --- | --- | --- | --- |
| 1 | 0.375 | 187,499,812,500 | 0.594 |
| 5 | 0.00742 | 3,707,882,034 | 0.0738 |
| 10 | 5.5 x 10^-5 | 27,496,806 | 0.00545 |
| 20 | 3.0 x 10^-9 | 1,512 | 3.0 x 10^-5 |
| 30 | 1.7 x 10^-13 | 0.0832 | 1.6 x 10^-7 |

A million people make almost 500,000 million pairs. So 20 markers still leave about 1,512 pairs that agree, and 30 markers will probably leave none. Relatives change the answer: at 30 markers two full siblings agree about a million times as often as two unrelated people (970,891 times).

## Tests

- For q = 1/2 the chances are exactly 3/8 and 19/32, and at 30 markers about 1.66 x 10^-13 and 1.61 x 10^-7.
- The test makes every way in which the copies of two people can fall, and every family with every way to hand the copies on. For three values of q the sum is exactly the formula.
- For 1 to 4 markers the test makes every pair of people and counts those that agree: 6^k of 16^k.
- For q = 1/10 the chance is 0.6886. No share gives a chance below 3/8, for 199 values of q, and siblings always agree more often than unrelated people.
- The draws agree with the exact chance for 1 to 8 markers, with q = 1/2 and q = 1/10. Each of the 32 counts comes from 200,000 pairs and may be off by 4 standard errors. The largest distance was 1.89. With new seeds, a correct program would fail one of them about once in 500 times.

## Things to change

- Run it with `-q 1/10`. One form is now rare, and most people are BB. Two unrelated people agree at one marker in 69 of 100 cases, and at 30 markers 6,886,208 pairs of the crowd are expected to agree.
- Run it with `-crowd 1000`, a village. With 10 markers one expects 27.5 pairs that agree, and with 20 markers 0.00151.

## What the model leaves out

Real markers have different shares, and the forms are not spread evenly over the world. Markers that lie close together on one chromosome are handed on together, so they are not independent, and least of all in a family. Real crowds are full of cousins. Identical twins agree at all markers. A real reading has errors. The program counts how often invented people agree. It cannot decide whether anyone may collect, keep or share the markers of a person.
