# Everest Climbers 1921–2019: Data Reduction Report (Part 3)

**Input:** `everest_clean.csv` (21,813 rows × 28 columns, output of Part 2; see `CLEANING_REPORT.md`)
**Output:** three aggregated tables in `aggregated/`
**Code:** `everest_cleaning.ipynb`, section *PART 3* (an exported copy with all outputs is in `everest_cleaning.html`)

---

## 1. Why the data was reduced

The cleaned dataset has one row per **person per expedition**. Our visualization questions are about **trends and
comparisons**: how many people climb Everest, how often they succeed and how often they die, **over time** and **by
country**. For those questions the unit of analysis is a year, a decade or a country, not an individual climber.

| Reason | Explanation |
|---|---|
| **Rates need groups** | A single climber either summited or not (0/1). A *success rate* or *death rate* only exists for a group, so it has to be computed by aggregating. |
| **Readable charts** | 21,813 individual points overplot into an unreadable mass. 73 years, 10 decades or 47 well-sampled countries can be read at a glance. |
| **One definition, consistent numbers** | Rates are computed once, in one documented place. Every chart shows the same numbers instead of each chart re-computing them, possibly with different filters. |
| **Fair comparisons** | Raw counts grow enormously over time (48 climbers in the 1920s vs 8,799 in the 2010s) and between countries (Nepal 6,845 vs several countries with 1–2). Rates per 100 climbers put groups of different sizes on the same scale. |
| **Smaller, faster files** | ~4.4 MB → a few KB, which keeps interactive charts and dashboards fast. |

**What is lost:** individual detail (age, role, oxygen, dates, causes of death) is not in the aggregated tables. This is
acceptable because `everest_clean.csv` is kept unchanged for charts that need individual-level data (e.g. age
distribution, death heights). Nothing is thrown away permanently.

---

## 2. Method

All three tables are produced by the **same function** (`aggregate()` in the notebook), so the definitions are identical.

| Column | Definition |
|---|---|
| `expeditions` | number of distinct `expedition_id` |
| `climbers` | number of person-expedition records: **all members, including hired staff** |
| `hired_staff` | climbers with `hired == True` |
| `summits` | climbers with `success == True` |
| `deaths` | climbers with `died == True` |
| `success_rate_pct` | `summits / climbers × 100` (2 decimals) |
| `death_rate_pct` | `deaths / climbers × 100` (2 decimals) |
| `low_sample` | `True` if `climbers < 30`: the rate rests on too few people to be reliable |

**Grouping keys**
* **Year:** `year` (the season year; winter seasons are labelled with the year they start; see Part 2.2).
* **Decade:** `year // 10 × 10` → 1920, 1930, … 2010 (plus a text label "1920s"…). The 2010s are complete (2010–2019).
* **Country:** the cleaned `citizenship` (Part 2.4: one country per person; dual citizenship → first-listed country;
  historical USSR / Yugoslavia / Czechoslovakia kept as separate entries).

**Important notes**
* `climbers` counts **records, not unique people.** There is no person ID that links the same climber across expeditions
  (`member_id` is per expedition), so someone who went three times counts three times. This matches how Himalayan
  Database statistics are normally reported ("per member").
* Rates include **hired staff** (mostly Nepali high-altitude workers). They are true members of the expedition and face the
  same mountain. The `hired_staff` column lets you see their share in each group.
* **Years with no expeditions get no row** (26 years, e.g. 1940–1946 during WWII). They are not filled with 0 climbers,
  because a rate of 0/0 is undefined. **In a line chart these years must appear as gaps**, not be bridged by a line.
* **Expeditions are not additive across countries.** A multinational expedition counts once for each country taking part.
  Across years and decades it adds up exactly (2,145).
* The `low_sample` threshold of 30 is a common rule of thumb. Below it, one extra death or summit changes the rate by more than 3 percentage points.

---

## 3. Row counts before and after

| Table | One row = | Rows | Columns | File size | Rows as % of input |
|---|---|---:|---:|---:|---:|
| `everest_clean.csv` (input) | person on an expedition | **21,813** | 28 | 4,431.9 KB | 100% |
| `aggregated/everest_by_year.csv` | year | **73** | 9 | 2.6 KB | 0.335% |
| `aggregated/everest_by_decade.csv` | decade | **10** | 10 | 0.5 KB | 0.046% |
| `aggregated/everest_by_country.csv` | country | **112** | 9 | 4.2 KB | 0.513% |

(Also saved as `tables/data_reduction_row_counts.csv`.)

### Check that nothing was lost
Every record is counted exactly once in each table. The column totals equal the cleaned data:

| Total | Clean data | Σ by_year | Σ by_decade | Σ by_country |
|---|---:|---:|---:|---:|
| climbers | 21,813 | 21,813 | 21,813 | 21,813 |
| summits | 10,036 | 10,036 | 10,036 | 10,036 |
| deaths | 306 | 306 | 306 | 306 |
| hired_staff | 6,730 | 6,730 | 6,730 | 6,730 |

The notebook enforces this with an `assert`. If any total differed, it would stop with an error.

---

## 4. The aggregated tables

### 4.1 By decade (`everest_by_decade.csv`, all 10 rows)

| Decade | Expeditions | Climbers | Hired | Summits | Deaths | Success rate % | Death rate % | low_sample |
|---|---:|---:|---:|---:|---:|---:|---:|:---:|
| 1920s | 3 | 48 | 15 | 0 | 13 | 0.00 | 27.08 | |
| 1930s | 5 | 121 | 78 | 0 | 1 | 0.00 | 0.83 | |
| 1940s | 1 | 3 | 2 | 0 | 0 | 0.00 | 0.00 | ✔ |
| 1950s | 9 | 109 | 45 | 6 | 1 | 5.50 | 0.92 | |
| 1960s | 14 | 170 | 25 | 18 | 6 | 10.59 | 3.53 | |
| 1970s | 28 | 642 | 52 | 80 | 29 | 12.46 | 4.52 | |
| 1980s | 141 | 2,067 | 145 | 180 | 60 | 8.71 | 2.90 | |
| 1990s | 331 | 3,504 | 524 | 879 | 62 | 25.09 | 1.77 | |
| 2000s | 745 | 6,350 | 2,003 | 3,376 | 51 | 53.17 | 0.80 | |
| 2010s | 868 | 8,799 | 3,841 | 5,497 | 83 | 62.47 | 0.94 | |

What the table already shows: climbers rose from 48 (1920s) to 8,799 (2010s). Success rose from 0% to 62%, and the
death rate fell from 27% (1920s, incl. the 1922 avalanche that killed 7) to under 1% since 2000. The 1940s (one 1947
attempt, 3 people) are flagged `low_sample`.

### 4.2 By year (`everest_by_year.csv`, 73 rows; last 10 shown)

| Year | Expeditions | Climbers | Hired | Summits | Deaths | Success rate % | Death rate % |
|---|---:|---:|---:|---:|---:|---:|---:|
| 2010 | 85 | 790 | 342 | 532 | 3 | 67.34 | 0.38 |
| 2011 | 99 | 837 | 379 | 541 | 4 | 64.64 | 0.48 |
| 2012 | 93 | 872 | 352 | 573 | 10 | 65.71 | 1.15 |
| 2013 | 90 | 902 | 410 | 678 | 8 | 75.17 | 0.89 |
| 2014 | 68 | 519 | 116 | 133 | 17 | 25.63 | 3.28 |
| 2015 | 81 | 904 | 385 | 0 | 14 | 0.00 | 1.55 |
| 2016 | 80 | 893 | 439 | 680 | 5 | 76.15 | 0.56 |
| 2017 | 96 | 970 | 425 | 680 | 6 | 70.10 | 0.62 |
| 2018 | 87 | 1,029 | 463 | 809 | 5 | 78.62 | 0.49 |
| 2019 | 89 | 1,083 | 530 | 871 | 11 | 80.42 | 1.02 |

The yearly table picks up real events, which is a good check that the data is sound: **2014** (Khumbu Icefall avalanche,
season largely cancelled: 25.6% success, 17 deaths) and **2015** (Nepal earthquake: 0 summits).

* **18 years are `low_sample`** (fewer than 30 climbers): 1921, 1922, 1924, 1934, 1935, 1938, 1947, 1950, 1951, 1953, 1956,
  1958, 1962–1967. All are before 1968, when expeditions were few and small. For example, 1953 (the first ascent) had 23 members and 2 summits.
* **26 years have no row** because no expedition took place: 1923, 1925–1932, 1937, 1939–1946, 1948, 1949, 1954, 1955, 1957, 1959, 1961, 1968.

### 4.3 By country (`everest_by_country.csv`, 112 rows; top 15 by climbers)

| Country | Expeditions | Climbers | Hired | Summits | Deaths | Success rate % | Death rate % |
|---|---:|---:|---:|---:|---:|---:|---:|
| Nepal | 1,512 | 6,845 | 6,322 | 4,860 | 120 | 71.00 | 1.75 |
| USA | 568 | 2,485 | 0 | 891 | 15 | 35.86 | 0.60 |
| UK | 388 | 1,472 | 0 | 470 | 18 | 31.93 | 1.22 |
| China | 132 | 1,257 | 365 | 741 | 11 | 58.95 | 0.88 |
| India | 189 | 1,229 | 42 | 536 | 25 | 43.61 | 2.03 |
| Japan | 197 | 1,026 | 0 | 253 | 19 | 24.66 | 1.85 |
| South Korea | 90 | 722 | 0 | 135 | 11 | 18.70 | 1.52 |
| Spain | 137 | 624 | 0 | 102 | 5 | 16.35 | 0.80 |
| France | 170 | 541 | 0 | 130 | 6 | 24.03 | 1.11 |
| Russia | 66 | 418 | 0 | 209 | 8 | 50.00 | 1.91 |
| Italy | 108 | 411 | 0 | 83 | 3 | 20.19 | 0.73 |
| Canada | 223 | 406 | 0 | 136 | 4 | 33.50 | 0.99 |
| Australia | 189 | 341 | 0 | 125 | 8 | 36.66 | 2.35 |
| Germany | 153 | 308 | 0 | 94 | 8 | 30.52 | 2.60 |
| Switzerland | 109 | 299 | 0 | 80 | 2 | 26.76 | 0.67 |

* **47 countries** have ≥ 30 climbers and together cover 21,257 of 21,813 records (97.5%).
* **65 countries are `low_sample`.** These small groups produce the most extreme rates, e.g. Albania (6 climbers) 100% success,
  Saudi Arabia / Kosovo (5 climbers) 100% success, North Macedonia (6 climbers) 16.7% death rate. **Country rankings
  and maps should use `low_sample == False`**, or show the climber count next to the rate.
* Nepal's high success rate reflects that 92% of Nepali records are hired high-altitude staff (6,322 of 6,845), who reach
  the summit repeatedly while guiding. Charts comparing countries should say this, or split by `hired`.

---

## 5. Files

| File | Contents |
|---|---|
| `aggregated/everest_by_year.csv` | 73 rows: year, expeditions, climbers, hired_staff, summits, deaths, success_rate_pct, death_rate_pct, low_sample |
| `aggregated/everest_by_decade.csv` | 10 rows: decade, decade_label + the same measures |
| `aggregated/everest_by_country.csv` | 112 rows: country + the same measures (sorted by climbers) |
| `tables/data_reduction_row_counts.csv` | Row counts, columns and file sizes before vs after |

## 6. Notes for the visualization stage
* **Trend over time:** use `by_year` for detail (show the gap years as breaks) or `by_decade` for a clean overview.
* **Rates and counts are different measures.** Do not put `climbers` and `success_rate_pct` on one chart with two y-axes. Use two aligned charts instead.
* **Country comparisons:** filter `low_sample == False` and consider showing hired vs non-hired separately for Nepal.
* **Individual-level charts** (age, death height, oxygen use) should still use `everest_clean.csv`.
