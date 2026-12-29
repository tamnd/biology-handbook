# Trust in scientists in 68 countries, asked in two ways

Country means of a survey that asked people in 68 countries how they see scientists, from November 2022 to August 2023. The file of the survey has one row for each person who answered. This folder has no such row: it holds means, spreads and shares for each country.

- `extract/trust-by-country.csv` has one row for each country. `people` is the number of rows in the file. `mean_a` is the weighted mean of twelve items on "most scientists" and `sd_a` its spread between people. `mean_b` and `sd_b` are the same for one question on confidence, and `percent_4_or_5_b` is the share of people who answered 4 or 5 to it. `people_a` and `people_b` count the complete answers.
- `extract/items-by-country.csv` has, for each of the twelve items, the share of people who answered 4 or 5.
- `extract/wording.csv` has the thirteen questions in the words of the English form, with the words at 1 and at 5.

Things to know before you use it:

- All answers go from 1 to 5. In the twelve items each step has words. In the question on confidence only 1 and 5 have words.
- The weights make the sample of a country fit its people by age, sex and education. The panels were asked on the web, with some interviews in person, so people without a connection are missing in many countries.
- The names of the countries are those of the file. Viet Nam is not among them.
- The article of the team counts 71,922 people. The open file that we read has 69,534 rows. Our means can differ from those of the article in the second decimal place.
- The forms in the other languages are with the data. In the Czech form that is posted there, the item on honesty has the words "very honest" at 1 and at 5, and "rather dishonest" at 4. In the Italian form, the item on qualification has the word for "not competent" at 4 and at 5. We do not know what the people saw on the screen. Do not read these two numbers as opinions of a country before the team has explained them.
