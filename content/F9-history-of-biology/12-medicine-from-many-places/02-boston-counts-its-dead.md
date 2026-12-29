---
title: Boston counts its dead
---

*This section tells of an epidemic, of a new method that was tried on children and on enslaved people, and of deaths. You may stop here, or read it with another person. It is history and not medical advice.*

In 1726 a thin book came out in London, with a table near its middle. The table has ten rows, one for each age, from nine months to 67 years. It says how many people were inoculated, and how many were suspected to have died of it. The author was Zabdiel Boylston, a physician from Boston [@boylston1726, p. 40]. Behind the table lies one hard year.

In April 1721 ships from the West Indies brought smallpox to Boston. On 6 June Mather sent the physicians of the town an account of the two printed reports and asked them to consult [@mather1911diary]. One of them began. On 26 June Boylston inoculated three people. He could not try the method on himself, he writes, and so he chose "my own dear Child, and two of my Servants" [@boylston1726, p. 2]. The child was Thomas, about six years old. The servants were Jack, 36, and Jackey, two and a half. The book calls Jack "my Negro Man". It does not say that anybody asked Jack, or the parents of Jackey. All three lived.

More enslaved people followed, African and Native, from the houses of many owners. For most of them the book gives the name of the owner and not their own. One was an Indian girl of about 17 in the house of a Mr Dorr. Eight others in this house had the method too and recovered. She lay in a cold room of her own, and she died [@boylston1726, p. 28 to 30]. Her name is not in the book. So the first numbers on this method rest in part on people who could not say no. Consent became a rule much later ([[informed-consent>]]).

## A fair worry

Many in the town were furious. In November somebody threw a grenade into Mather's house, into a room where a relative lay who had been inoculated. It did not go off [@mather1911diary].

Not all opposition was rage. On 21 July 1721 the physicians of Boston agreed on a resolve. One sentence in it was a good argument: "That the Operation tends to spread and continue the Infection in a Place longer than it might otherwise be" [@boylston1726, p. 61]. An inoculated person had true smallpox, and others could catch it.

So the question of the time was one of numbers. Was it more dangerous to wait or to be inoculated?

## The two rows

Boylston set two counts side by side. For the town he used an official print: 5,759 people had had smallpox in the usual way, and 844 of them had died. For the method he counted his own 244 patients, and about 36 more whom the doctors Roby and Thompson had inoculated in towns near Boston. That makes 280, and six had died, all among his own [@boylston1726, p. 39].

| Group | People | Died | Died of every 100 |
| --- | --- | --- | --- |
| smallpox in the usual way | 5,759 | 844 | 14.7 |
| inoculated | 280 | 6 | 2.1 |

: Boston and nearby towns, 1721 and the start of 1722, after Boylston. {#tbl:f9-12-boston}

@tbl:f9-12-boston gives the counts and @fig:f9-12-boston-rates draws them. Some later books print 247 inoculated people, and a careful study of 2008 has 282 [@boylstonwilliams2008]. We use 280, because we could count it in the book of 1726. The six deaths are the same in all of them, and so is the argument.

::: figure fig:f9-12-boston-rates {fig=f9-12-boston-rates width=1 alt="Two grids of 100 small squares, one square for each person of a hundred. Left, smallpox in the usual way: 14.7 squares are dark, for 844 deaths among 5,759 people. Right, inoculated: 2.1 squares are dark, for 6 deaths among 280 people."}
Deaths of every hundred people in the two groups. The small dark part of a square stands for the part of a person that a mean can have and a person cannot.
:::

::: example ex:f9-12-expected-deaths (How many deaths would 280 people have had?)
Suppose that the inoculation changed nothing. Then the 280 are a group like any other.

*Step 1.* Put both groups together: $5759 + 280 = 6039$ people and $844 + 6 = 850$ deaths.

*Step 2.* Give the 280 their fair part of the deaths:

$$ 280 \times \frac{850}{6039} = 39.4 . $$

*Step 3.* Compare. We expect about 39 deaths, and the count is 6. Could luck do this? A computer can count all the ways to deal 850 deaths to 6,039 people. In only about 1 of 440 billion of them do 6 or fewer fall on the 280.
:::

::: simulation sim:f9-12-boston (Could it be luck?) {sim=boston}
The program `boston` starts with the counts of 1721 and 1722. Of 280 inoculated people 6 died, and of 5,759 people with smallpox in the usual way 844 died. Together these are 6,039 people and 850 deaths. Now suppose that the inoculation changed nothing. Then the 280 are a group like any other. So the program deals the 850 deaths to all 6,039 people at random, 10,000 times, and counts how many fall on the 280. The mean is 39.40 deaths, and the exact mean is $280 \times 850 / 6039 = 39.41$. The smallest number in all the deals is 20, and the largest is 65. The real count of 6 lies far below them. The exact chance of 6 or fewer is about 1 in 440,000,000,000. The program writes the deals to `sims/F9/boston/out/`.

So luck is no good explanation. But the two groups were not made by lot. The inoculated people could be younger, richer or better nursed than the others. The program answers "is it luck?" and not "is it the inoculation?".

*What it leaves out.* The larger group holds only people who fell ill, and nobody who escaped the disease. The program also takes each number as Boylston printed it [@boylston1726]. With 247 or 282 inoculated people the chance is still less than 1 in 6,000,000,000. This is history and not medical advice.

*What to change.* In the folder `sims`, run `go run ./F9/boston -inoculated 25 -died 1`, a group about a tenth as large. Before you look, say if luck could explain 1 death among 25 people. Then try `-died 30` with the full group, and find the real count in the drawing.
:::

## Were the two groups alike?

Luck is ruled out. But nobody drew lots in Boston ([[random-assignment>]]), and three other reasons for the gap remain.

*Who was chosen.* Critics said that the inoculators left out pregnant women and people in poor health [@boylstonwilliams2008]. Then the method would look better than it was.

*Which ages.* The table by age shows that this matters. Of the 116 patients under 20 one died, of the 106 between 20 and 40 two, and of the 22 from 40 on three [@boylston1726, p. 40]. The print of the town gives no ages, so nobody can compare people of the same age.

*Who was counted.* The first row holds only people who fell ill. Those who escaped the disease are missing. An inoculated person could no longer escape it.

Boylston had a reason on the other side. He believed that some of his six had caught the disease before he saw them.

Do these three explain a gap of nearly seven times? They could make it smaller. That they make all of it is hard to believe, but the table cannot settle it. A second count helps more than an argument. The English physician Thomas Nettleton proposed the comparison in 1722, and James Jurin, secretary of the Royal Society in London, asked for reports from everywhere. In England 13 of 624 inoculated people had died, again 2.1 of every hundred [@boylstonwilliams2008].

What is still argued is how large the gain was for the whole town. The method saved most of those who had it, and it may have given the disease to others who had not chosen it. We know of no count of them.

::: check chk:f9-12-escaped
Suppose that half of the people in a town escape smallpox in an epidemic, and that 15 of 100 who fall ill die. How many of 100 people in the town die? Compare this with 2 of 100 for the inoculated. Is the method still better for each person?
:::
