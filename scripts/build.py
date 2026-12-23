"""When women won the vote, country by country, from the Lexical Index of Electoral Democracy (Skaaning, CC0).

Harvard Dataverse, where the index is deposited, answers scripts with a bot check, so this uses the copy of the
index's original Excel file that Our World in Data keeps in its public snapshot store. The address changes with
each release: chart metadata -> release date -> snapshot record (md5) -> file.

Writes data/womens-vote-by-country.csv, data/countries-by-year.csv and data/index-by-year.csv.
Needs openpyxl. Run: python3 scripts/build.py
"""
import csv
import hashlib
import json
import re
import time
import urllib.error
import urllib.request
from pathlib import Path

import openpyxl

ROOT = Path(__file__).resolve().parent.parent
CHART = "https://ourworldindata.org/grapher/universal-suffrage-women-lexical.metadata.json"
RECORD = "https://raw.githubusercontent.com/owid/etl/master/snapshots/democracy/{}/lexical_index.xlsx.dvc"
STORE = "https://snapshots.owid.io/{}/{}"
RAW = ROOT / "archive" / "lexical_index.xlsx"

# Plain names for places the index names differently
NAMES = {"Congo Brazzaville": "Congo", "Congo, Democratic Republic": "Democratic Republic of Congo",
         "Czech Republic": "Czechia", "Korea, North": "North Korea", "Korea, South": "South Korea",
         "Macedonia": "North Macedonia", "Sahrawi": "Western Sahara", "St. Kitts and Nevis": "Saint Kitts and Nevis",
         "St. Lucia": "Saint Lucia", "St. Vincent and the Grenadines": "Saint Vincent and the Grenadines",
         "Swaziland": "Eswatini", "Palestine/Gaza": "Palestine (Gaza)", "Palestine/West Bank": "Palestine (West Bank)",
         "Palestine/British Mandate": "Palestine (British Mandate)", "Germany, East": "East Germany",
         "Germany, West": "West Germany", "Korea": "Korea (to 1947)", "Papal states, the": "Papal States",
         "Vietnam, North": "North Vietnam", "Vietnam, South": "South Vietnam", "Yemen, North": "North Yemen",
         "Yemen, South": "South Yemen", "Cote d'Ivoire": "Côte d'Ivoire", "Wuerttemberg": "Württemberg",
         "Serbia-Montenegro": "Serbia and Montenegro"}

# Countries that came out of an earlier state: (earlier states, year the country joined it if later than the vote).
# With two earlier states the later date counts, because only then could women in both halves vote.
EARLIER = {**{c: (["USSR"], 0) for c in ["Armenia", "Azerbaijan", "Belarus", "Georgia", "Kazakhstan", "Kyrgyzstan",
                                         "Tajikistan", "Turkmenistan", "Ukraine", "Uzbekistan"]},
           "Moldova": (["USSR"], 1940),
           **{c: (["Yugoslavia"], 0) for c in ["Bosnia and Herzegovina", "Croatia", "Kosovo", "Montenegro",
                                               "North Macedonia", "Serbia", "Slovenia"]},
           "Czechia": (["Czechoslovakia"], 0), "Slovakia": (["Czechoslovakia"], 0),
           "Bangladesh": (["Pakistan"], 0), "South Sudan": (["Sudan"], 0),
           "Vietnam": (["North Vietnam", "South Vietnam"], 0), "Yemen": (["North Yemen", "South Yemen"], 0)}


def get(url):
    for attempt in range(5):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "DataHub (+https://datahub.io)"})
            return urllib.request.urlopen(req, timeout=120).read()
        except urllib.error.HTTPError:
            raise  # a refusal is an answer, not a dropped connection
        except OSError:
            if attempt == 4:
                raise
            time.sleep(5 * (attempt + 1))


def fetch():
    chart = json.loads(get(CHART))
    column = next(c for c in chart["columns"].values() if c["shortName"] == "female_suffrage_lied")
    path = json.loads(get(column["fullMetadata"]))["catalogPath"]
    release = re.fullmatch(r"grapher/democracy/(\d{4}-\d\d-\d\d)/lexical_index/lexical_index#female_suffrage_lied", path)[1]
    record = get(RECORD.format(release)).decode()
    assert "name: CC0" in record, "licence line changed"
    md5 = re.search(r"md5: ([0-9a-f]{32})", record)[1]
    body = get(STORE.format(md5[:2], md5[2:]))
    assert hashlib.md5(body).hexdigest() == md5, "download does not match its checksum"
    RAW.write_bytes(body)
    return re.search(r"version_producer: (\S+)", record)[1]


def read():
    rows = openpyxl.load_workbook(RAW, read_only=True).worksheets[0].iter_rows(values_only=True)
    head = [str(h).strip() for h in next(rows)]
    need = ["countryn", "year", "female_suffrage", "male_suffrage", "legislative_elections", "executive_elections", "sovereign"]
    pos = [head.index(n) for n in need]
    index = {}
    for r in rows:
        if r[pos[0]] is None:
            continue
        name, year, women, men, leg, exe, sov = (r[p] for p in pos)
        assert women in (0, 1) and men in (0, 1) and sov in (0, 1) and leg in (0, 1, 2) and exe in (0, 1, 2), r
        assert women <= men, ("women without men", name, year)
        name = NAMES.get(name.strip(), name.strip())
        assert year not in index.setdefault(name, {}), (name, year)
        # Known error, confirmed by the index's author: India's vote for all dates from 1950, not 1947
        if name == "India" and 1947 <= year <= 1949:
            women = men = 0
        index[name][year] = {"women": women, "men": men, "elections": int(bool(leg or exe)), "independent": sov}
    return {n: dict(sorted(s.items())) for n, s in sorted(index.items())}


def first(series, who):
    return next((y for y, v in series.items() if v[who]), None)


def losses(series, who, last):
    """Periods when a right already won was taken away: [[from, to]], to=None if still so in the last year."""
    out, had, prev = [], False, None
    for y, v in series.items():
        if v[who]:
            had = True
        elif had:
            if out and out[-1][1] == prev and prev == y - 1:
                out[-1][1] = y
            else:
                out.append([y, y])
        prev = y
    return [[a, None if b == last else b] for a, b in out]


def main():
    version = fetch()
    index = read()
    last = max(y for s in index.values() for y in s)
    assert min(y for s in index.values() for y in s) == 1789 and last >= 2025
    today = [n for n, s in index.items() if last in s]
    assert len(index) >= 242 and len(today) >= 199, (len(index), len(today))
    iso = dict(csv.reader(open(ROOT / "scripts" / "iso3.csv", encoding="utf-8")))
    notes = {r["country"]: r for r in csv.DictReader(open(ROOT / "scripts" / "notes.csv", encoding="utf-8"))}
    assert set(iso) - {"country"} == set(today), set(iso) ^ set(today)
    assert set(notes) <= set(today), set(notes) - set(today)

    def dates(name, who):
        """First year and losses, counting the earlier state a country came out of."""
        own = index[name]
        year, lost, source = first(own, who), losses(own, who, last), name
        states, joined = EARLIER.get(name, ([], 0))
        if states:
            before = [(max(first(index[s], who), joined), s) for s in states]
            y, s = max(before)
            if year is None or y < year:
                year, source = y, s
                lost = sorted(lost + [p for s in states for p in losses(index[s], who, None) if p[0] > y])
        return year, lost, source

    table, status = [], {}
    for name in today:
        women, lost, source = dates(name, "women")
        men, men_lost, _ = dates(name, "men")
        now = index[name][last]
        status[name] = {"women": (women, lost), "men": (men, men_lost)}
        elections = bool(now["elections"])
        assert not (now["men"] and not now["women"]), f"{name}: men can vote and women cannot; rewrite the README"
        note = notes.get(name, {})
        earlier = note.get("earlier_date", "")
        assert not earlier or int(earlier) < women, (name, earlier, women)
        states = EARLIER.get(name, ([], 0))[0] if source != name else []
        table.append({
            "country": name, "iso3": iso[name], "first_year": women, "earlier_date": earlier, "earlier_type": note.get("earlier_type", ""),
            "years_lost": "; ".join(f"{a}-{'' if b is None else b}" for a, b in lost),
            "men_first_year": men,
            "independent_then": "" if women is None else str(bool(index[source].get(women, {}).get("independent"))).lower(),
            "status_now": ("can vote" if elections else "legal right, no national elections") if now["women"]
            else ("no vote" if elections else "no vote, no national elections"),
            "dated_from": " and ".join(states), "note": note.get("note", "")})

    def has(name, who, year):
        start, lost = status[name][who]
        return start is not None and start <= year and not any(a <= year <= (b or last) for a, b in lost)

    counts = [{"year": y, "women": sum(has(n, "women", y) for n in today), "men": sum(has(n, "men", y) for n in today)}
              for y in range(1789, last + 1)]
    assert all(c["women"] <= c["men"] for c in counts)
    flat = [{"country": n, "year": y, **{k: str(bool(v[k])).lower() for k in ("women", "men", "elections", "independent")}}
            for n, s in index.items() for y, v in s.items()]
    for file, rows in [("womens-vote-by-country", table), ("countries-by-year", counts), ("index-by-year", flat)]:
        with open(ROOT / "data" / f"{file}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows({k: "" if v is None else v for k, v in r.items()} for r in rows)
    print(f"index {version}, {len(table)} countries, {len(flat)} index rows, 1789-{last}")


if __name__ == "__main__":
    main()
