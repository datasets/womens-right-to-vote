Swiss women got the vote in national elections in 1971, 65 years after women in Finland and 123 years after Swiss men. This dataset gives the year for 199 countries and territories, from New Zealand in 1893 to Tonga in 2010.

The year is when virtually all adult women citizens could legally vote in national elections. A vote for only some women does not count, so it can be later than the date in school books. The US is dated 1965, the year of the Voting Rights Act, not 1920: until then literacy tests and poll taxes kept many Black women from voting. South Africa is dated 1994, not 1930, when only white women got the vote. The better-known dates are in the `earlier_date` column.

## What stands out

- **Most of the change came after 1945**: women had the vote in 1 of today's 199 countries in 1900, 20 in 1920, 50 in 1945, 131 in 1960 and 193 in 2025.
- **In 132 countries women and men got the vote in the same year.**
- **Kuwait was the last country where men could vote in national elections and women could not.** Women first voted there in 2006.
- **The vote can be lost, or lapse.** Spanish women won it in 1931 and lost it from 1939 until 1976. In 2025, 17 countries where women have the legal right had no national elections under way, among them Afghanistan and China. Neither women nor men could vote nationally in Brunei, Gaza, Qatar, Saudi Arabia, Somalia and the United Arab Emirates.

## Data

- `data/womens-vote-by-country.csv`: one row per country, with earlier dates, years lost, the year for men and a note.
- `data/countries-by-year.csv`: how many countries had given women and men the vote, each year since 1789.
- `data/index-by-year.csv`: the index itself, for 242 present and past countries.

## Caveats

- **Australia (1901) and Canada (1920) are dated too early by the index's own rule.** Most Aboriginal women could not vote until 1962, and many First Nations women until 1960.
- Age limits don't count. Iceland is dated 1915, when women had to be 40, and Ireland 1918, when they had to be 30.
- Turkey's 1930 was for local elections; national ones followed in 1934. Japan is dated 1952, the end of the occupation, but women voted from 1946.
- Countries that came out of the USSR, Yugoslavia, Czechoslovakia, Pakistan or Sudan take the earlier state's date.
- We changed India from 1947 to 1950, an error the index's author has confirmed to Our World in Data.
- Of 83 countries we compared with the Inter-Parliamentary Union's list, 48 match within a year. The notes explain most of the rest.
- The Vatican, where only cardinals vote for the pope, is not in the index.

## Source and licence

[Lexical Index of Electoral Democracy](https://doi.org/10.7910/DVN/WPKNIT) 6.9 by Svend-Erik Skaaning, first described with John Gerring and Henrikas Bartusevičius in 2015. It is in the public domain (CC0). We use [Our World in Data](https://ourworldindata.org/grapher/universal-suffrage-women-lexical)'s copy of the original file. The notes and earlier dates are ours.

## Upkeep

Updated annually: the index comes out each spring, and a job looks for a new release every month. Figures above are for the end of 2025.
