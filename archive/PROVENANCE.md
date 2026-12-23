# Provenance

## Lexical Index of Electoral Democracy (LIED) v6.9

- Original deposit: Skaaning, Svend-Erik, 2021, "Lexical Index of Electoral Democracy (LIED) dataset v6.0", https://doi.org/10.7910/DVN/WPKNIT, Harvard Dataverse. Version 6.9 published 2026-04-01.
- Harvard Dataverse answers scripts with a bot check (HTTP 202, `x-amzn-waf-action: challenge`, 23 Dec 2026), so nothing was fetched from it.
- File used: `lexical_index.xlsx`, Our World in Data's unmodified snapshot of the original file (accessed by them 2026-04-02), https://snapshots.owid.io/61/9479f645afd67fdeffc50a4244905c, found through https://raw.githubusercontent.com/owid/etl/master/snapshots/democracy/2026-04-02/lexical_index.xlsx.dvc
- Retrieved 2026-12-23. md5 619479f645afd67fdeffc50a4244905c (matches the snapshot record). sha256 4de421e6ab9636247e332b69cf3964b8c915e5ad797d3f2c4381185f78deefc7.

### Licence

- DataCite record for the DOI (https://api.datacite.org/dois/10.7910/DVN/WPKNIT): "Creative Commons Zero v1.0 Universal", https://creativecommons.org/publicdomain/zero/1.0/legalcode.
- Our World in Data's snapshot record: "license: name: CC0, url: https://creativecommons.org/publicdomain/zero/1.0/". Its own FAQ says third-party data "is subject to the license terms of those providers".

### Definition (index codebook, quoted by Our World in Data)

- `male_suffrage`: "Indicates whether virtually all male citizens are allowed to vote in national elections. Legal restrictions pertaining to age, criminal conviction, incompetence, and local residency are not considered. Informal restrictions such as those obtaining in the American South prior to 1965 are also not considered. 1=present, 0=absent."
- `female_suffrage`: "Indicates whether virtually all female citizens are allowed to vote in national elections. Similar coding rules apply. 1=present, 0=absent."
- Scores are for 31 December of each year.
- Race and literacy rules written in law therefore do count in most countries (South Africa 1994, Brazil 1985, Peru 1979). The index is not fully consistent: it dates the US at 1965 for men and women, but Australia at 1901 and Canada at 1920 despite legal exclusions of Aboriginal and First Nations people.
- In the index no country-year has women with the vote and men without it.

## Rules we added

1. First year: first year coded 1 for women. Losses: years coded 0 after a 1 in the same country's series.
2. India: 1947-1949 set to 0. Our World in Data records the error as confirmed by Skaaning, with a fix due in the 2027 release (`lexical_index.corrections.yml` in github.com/owid/etl, reported 2026-07-09).
3. Countries that came out of an earlier state take that state's date if it is earlier than their own: USSR (1922) for ten republics, 1940 for Moldova; Yugoslavia (1945) for seven; Czechoslovakia (1920) for two; Pakistan (1956) for Bangladesh; Sudan (1964) for South Sudan. Russia, Estonia, Latvia and Lithuania have their own earlier rows. Vietnam and Yemen take the later date of their two halves.
4. Gaps where the index has no row (Germany 1945-1989, the Baltic states 1940-1990) are not counted as losses.

## Hand check

`date-check.csv` compares 89 countries with the Inter-Parliamentary Union's "Women's Suffrage: A World Chronology" (http://archive.ipu.org/wmn-e/suffrage.htm, read 2026-12-23), which has a date for 83 of them: 34 the same year, 14 within a year, 35 further apart. IPU marks: one star, with conditions; two stars, conditions lifted. The comparison uses the IPU's date without conditions where it gives one, otherwise the closest of its dates. Over all 184 countries on both lists, 106 are within a year and 142 within five.

The explanations were checked against Wikipedia ("Timeline of women's suffrage", "Women's suffrage in Kuwait", "2006 Kuwaiti general election", "History of Ecuador (1960-1979)", "2021 Peruvian general election", "Occupation of Japan", "2024 Qatari constitutional referendum") on 2026-12-23. No reason found for Tonga (2010 here, 1960 at the IPU) or the Maldives (1965 and 1932). The dates 1970 for Chile's and 1973 for the Philippines' literacy rule rest on the index plus general knowledge, not a source read for this build.
