# Everest Climbers 1921–2019: Data Inspection & Cleaning Report

**Project:** Data Visualization, Part 1 (Inspect) and Part 2 (Clean)
**Input:** `everest_climbers_raw.csv` (21,813 rows × 26 columns)
**Output:** `everest_clean.csv` (21,813 rows × 28 columns)
**Code:** `everest_cleaning.ipynb` (run top to bottom; an exported copy with all outputs is in `everest_cleaning.html`)

Each row is **one person on one Everest expedition**. The data comes from _The Himalayan Database_ (via TidyTuesday),
filtered to Everest, with the expedition dates and termination reason joined from the expeditions file.

**Guiding principle:** _never invent data._ A value that is not known stays missing and is left out only of the
chart that needs it, and we state how many rows are left out. No rows were deleted during cleaning.

---

## Files produced

| File                                       | Contents                                                                        |
| ------------------------------------------ | ------------------------------------------------------------------------------- |
| `data/raw/data/raw/everest_raw_backup.csv` | Byte-for-byte copy of the raw file (before/after reference)                     |
| `everest_clean.csv`                        | Cleaned dataset used for all visualizations                                     |
| `everest_cleaning.ipynb` / `.html`         | Full code, outputs and explanations for every step                              |
| `tables/cleaning_log.csv`                  | One row per cleaning action: step, column, action, rows affected, justification |
| `tables/missing_values_strategy.csv`       | Missing count and chosen strategy for every column                              |
| `tables/citizenship_changes.csv`           | Every citizenship value changed (old → new, rows, rule)                         |
| `tables/role_group_mapping.csv`            | All 299 original role labels → assigned role group                              |
| `tables/before_after_summary.csv`          | Before/after summary table                                                      |
| `figures/01_missing_values_raw.png`        | Missing values per column (raw)                                                 |
| `figures/02_role_groups.png`               | Role labels grouped into role groups                                            |
| `figures/03_age_boxplot_iqr.png`           | Age box plot + histogram with IQR fences                                        |

---

# PART 1: INSPECT

### 1.1 Raw backup

data/raw/data/raw/everest_raw_backup.csv
The raw file was copied to `everest_raw_backup.csv` and also loaded into memory as `df_raw`, which is **never modified**.
All cleaning happens on a separate copy `df`, so every step can be compared before and after.

### 1.2 Shape

- **21,813 rows × 26 columns**
- 2,145 expeditions, years 1921–2019 (73 distinct years)

### 1.3 Data types

| Type            | Columns                                                                                                                                                                                                     |
| --------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| text (`object`) | expedition_id, member_id, peak_id, peak_name, season, sex, citizenship, expedition_role, death_cause, injury_type, **basecamp_date, highpoint_date, termination_date**, termination_reason, trekking_agency |
| integer         | year                                                                                                                                                                                                        |
| float           | age, highpoint_metres, death_height_metres, injury_height_metres                                                                                                                                            |
| boolean         | hired, success, solo, oxygen_used, died, injured                                                                                                                                                            |

**Problem found:** the three date columns were read as text, not dates.

### 1.4 Missing values (raw)

| Column               | Missing |     % | Meaning              |
| -------------------- | ------: | ----: | -------------------- |
| injury_height_metres |  21,511 | 98.62 | mostly "not injured" |
| death_height_metres  |  21,510 | 98.61 | mostly "did not die" |
| death_cause          |  21,507 | 98.60 | "did not die"        |
| injury_type          |  21,328 | 97.78 | "not injured"        |
| highpoint_metres     |   5,395 | 24.73 | unknown              |
| termination_date     |   3,994 | 18.31 | unknown              |
| trekking_agency      |   3,033 | 13.90 | no agency recorded   |
| basecamp_date        |   1,191 |  5.46 | unknown              |
| age                  |     816 |  3.74 | unknown              |
| highpoint_date       |     359 |  1.65 | unknown              |
| expedition_role      |       3 |  0.01 | unknown              |
| all other 15 columns |       0 |     0 |                      |

Total missing cells: **100,647**.

### 1.5 Duplicates

- Fully duplicated rows: **0**
- Duplicated `member_id`: **0** (it is a unique key)
- 1,776 rows match another row on every column except `member_id`. These are different people on the same expedition
  with the same profile (typically several Nepali hired workers of the same sex and age with the same outcome).
  They are separate people, so **nothing was removed**.

### 1.6 Unique values / categories (raw)

| Column             |  Unique | Notes                                                                                       |
| ------------------ | ------: | ------------------------------------------------------------------------------------------- |
| peak_id, peak_name |   **1** | constant (EVER / Everest)                                                                   |
| season             |       4 | Spring 18,654 · Autumn 2,608 · Winter 353 · Summer 198                                      |
| sex                |       2 | M 20,053 · F 1,760                                                                          |
| citizenship        | **168** | historical names (W Germany, USSR), abbreviations (S Korea), 56 dual combinations (UK/USA…) |
| expedition_role    | **299** | many variants (`Climber (N Face)`) and typos (`H-A WOrker`, `H-A Worder`, `H-A Assistand`)  |
| death_cause        |      12 | Avalanche 77, Fall 71, AMS 36, …                                                            |
| injury_type        |      11 | Exposure/frostbite 180, AMS 116, …                                                          |
| termination_reason |      15 | Success (main peak) 15,824, Bad weather 2,297, …                                            |
| trekking_agency    |     283 |                                                                                             |

### 1.7 Numeric summary (raw)

- `age`: 12–85, mean 36.6, median 35, Q1 29, Q3 43
- `highpoint_metres`: 4,910–8,850 (8,850 = summit)

### 1.8 Inspection findings → cleaning plan

| #   | Finding                                                 | Step |
| --- | ------------------------------------------------------- | ---- |
| 1   | Dates stored as text                                    | 2.2  |
| 2   | 11 columns with missing values, with different meanings | 2.3  |
| 3   | Inconsistent citizenship labels and dual citizenship    | 2.4  |
| 4   | 299 role labels, too many to chart                      | 2.5  |
| 5   | Constant / derivable columns                            | 2.6  |
| 6   | Age range 12–85, possible outliers                      | 2.7  |

---

# PART 2: CLEAN

## 2.1 Whitespace

**Action:** stripped leading/trailing spaces from every text column.
**Result:** 0 cells changed (the file was already clean in this respect).
**Why:** `"Nepal "` and `"Nepal"` would otherwise count as two categories. The step is kept so the pipeline stays safe if the data is refreshed.

## 2.2 Dates

### Conversion

| Column           | Before | After      | Missing before | Missing after (conversion) |
| ---------------- | ------ | ---------- | -------------: | -------------------------: |
| basecamp_date    | text   | datetime64 |          1,191 |                      1,191 |
| highpoint_date   | text   | datetime64 |            359 |                        359 |
| termination_date | text   | datetime64 |          3,994 |                      3,994 |

Converted with `pd.to_datetime(format="%Y-%m-%d", errors="coerce")`. Missing counts did not change, so **0 values failed to parse**.
Missing dates stay `NaT` and are **not invented**.

### Impossible date orders

Rule: `basecamp_date ≤ highpoint_date ≤ termination_date`.

| Check                            |    Rows | Expeditions |
| -------------------------------- | ------: | ----------: |
| highpoint before basecamp        |       0 |           0 |
| **termination before highpoint** | **208** |      **13** |
| termination before basecamp      |       0 |           0 |

The 13 expeditions are all Spring, 2005–2019 (EVER05168, EVER05174, EVER05193, EVER05196, EVER06123, EVER06152, EVER08129,
EVER12165, EVER12174, EVER13181, EVER15132, EVER19159, EVER19169).

**Which date is wrong?** The highpoint dates (13–31 May) are inside Everest's normal summit window, and 11 of the 13
expeditions are recorded as _Success (main peak)_, so their summit (highpoint) really happened. The termination dates
(22 April to 24 May) are therefore the suspect values.

**Action:**

- `termination_date` set to `NaT` for these 208 rows. The wrong value is **removed, not guessed**.
- New boolean column `date_order_issue` = True for these 208 rows, so the correction is visible.
- After the fix, 0 rows have an impossible order.

### Winter year (no change)

Some winter expeditions have dates in `year + 1` (22 basecamp, 127 highpoint, 207 termination dates). All of them are
Winter and exactly +1 year. The Himalayan Database labels a winter season by the year it _starts_ (Dec–Feb), so this is a
dataset convention, **not an error**. Nothing was changed, and `year` means the season year.

## 2.3 Missing values: strategy per column

First we checked the "did not happen" interpretation:

|              | death_cause blank | death_cause present |
| ------------ | ----------------: | ------------------: |
| died = False |            21,507 |                   0 |
| died = True  |                 0 |                 306 |

|                 | injury_type blank | injury_type present |
| --------------- | ----------------: | ------------------: |
| injured = False |            21,328 |                   0 |
| injured = True  |                 0 |                 485 |

The match is perfect. The 3 deaths and 183 injuries without a recorded height have genuinely unknown heights.

Missing data is concentrated in early years: `age` is 20–33% missing per decade before 1970 but ≤ 3% after 2000.
`trekking_agency` is ~100% missing before 1980, when commercial agencies were not used or recorded.

| Column                                            |                    Missing | Strategy                                        | Justification                                                                                                                                                             |
| ------------------------------------------------- | -------------------------: | ----------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| death_cause                                       |                     21,507 | **Keep NaN** (= did not die). Rows not dropped. | Blank means no death (verified 1:1 with `died`). Dropping would delete 98.6% of the data.                                                                                 |
| death_height_metres                               |                     21,510 | **Keep NaN.** Not filled.                       | No death, or height unknown (3 deaths). A filled-in height would be invented.                                                                                             |
| injury_type                                       |                     21,328 | **Keep NaN** (= not injured). Rows not dropped. | Verified 1:1 with `injured`.                                                                                                                                              |
| injury_height_metres                              |                     21,511 | **Keep NaN.** Not filled.                       | No injury, or height unknown (183 injuries).                                                                                                                              |
| highpoint_metres                                  |                      5,395 | **Keep NaN**                                    | Not invented. Every summiter has a value (8,850), so the gaps are among non-summiters; imputing would distort that analysis. Excluded only from height charts.            |
| age                                               |                        816 | **Keep NaN**                                    | Mean/median filling would invent ages and pull early climbers toward the modern average. **816 rows (3.7%) are excluded from age charts.** All other charts use all rows. |
| basecamp_date / highpoint_date / termination_date | 1,191 / 359 / 3,994 (+208) | **Keep NaT**                                    | Dates are never invented. +208 come from step 2.2.                                                                                                                        |
| trekking_agency                                   |                      3,033 | **Fill with `"None recorded"`**                 | Blank = no agency on record (mostly pre-1990). An explicit label keeps these rows in agency charts without inventing an agency.                                           |
| expedition_role                                   |                          3 | **Keep NaN**; `role_group = "Unknown"`          | Not guessed.                                                                                                                                                              |
| all other columns                                 |                          0 | nothing to do                                   |                                                                                                                                                                           |

## 2.4 Citizenship

**Rules (in order):**

1. **Remove `?` and spaces** (`Nepal?` → `Nepal`). _This file contains 0 values with `?`. The rule is still applied, so the code also works on other extracts of the database._
2. **Dual citizenship → first-listed country.** The Himalayan Database lists the primary citizenship first, so `UK/USA → UK` and `USA/UK → USA`. This is simple, reproducible, and counts every person once. A new boolean column **`dual_citizenship`** (99 rows True) keeps the fact that the person had two.
3. **Historical/abbreviated names → current name of the same state:** W Germany → Germany, S Korea → South Korea, S Africa → South Africa, Macedonia → North Macedonia, Bosnia-Herzegovina → Bosnia and Herzegovina.
4. **USSR, Yugoslavia and Czechoslovakia are kept as they are.** These were multi-nation states, and a USSR climber could have been Russian, Ukrainian, Kazakh, etc. Assigning one successor state would invent information.

**Result:** 168 → **112** distinct values; **995 rows** changed; 61 distinct values changed.

### Complete list of changes

| Original               | Cleaned                | Rows | Rule                          |
| ---------------------- | ---------------------- | ---: | ----------------------------- |
| S Korea                | South Korea            |  722 | renamed                       |
| S Africa               | South Africa           |  112 | renamed                       |
| W Germany              | Germany                |   53 | renamed                       |
| Macedonia              | North Macedonia        |    6 | renamed                       |
| Bosnia-Herzegovina     | Bosnia and Herzegovina |    3 | renamed                       |
| S Africa/Zambia        | South Africa           |    4 | dual → first listed + renamed |
| W Germany/Iran         | Germany                |    3 | dual → first listed + renamed |
| Bosnia-Herzegovina/USA | Bosnia and Herzegovina |    2 | dual → first listed + renamed |
| Ireland/UK             | Ireland                |    7 | dual → first listed           |
| USA/UK                 | USA                    |    7 | dual → first listed           |
| UK/USA                 | UK                     |    4 | dual → first listed           |
| New Zealand/Australia  | New Zealand            |    4 | dual → first listed           |
| USA/Ireland            | USA                    |    4 | dual → first listed           |
| Nepal/Australia        | Nepal                  |    3 | dual → first listed           |
| USA/Poland             | USA                    |    3 | dual → first listed           |
| USA/Canada             | USA                    |    3 | dual → first listed           |
| USA/Switzerland        | USA                    |    3 | dual → first listed           |
| USA/Ethiopia           | USA                    |    2 | dual → first listed           |
| Turkey/USA             | Turkey                 |    2 | dual → first listed           |
| UK/Canada              | UK                     |    2 | dual → first listed           |
| UK/Nepal               | UK                     |    2 | dual → first listed           |
| UK/India               | UK                     |    2 | dual → first listed           |
| Argentina/Canada       | Argentina              |    2 | dual → first listed           |
| France/USA             | France                 |    2 | dual → first listed           |
| Nepal/India            | Nepal                  |    2 | dual → first listed           |
| France/Algeria         | France                 |    1 | dual → first listed           |
| Egypt/UK               | Egypt                  |    1 | dual → first listed           |
| Australia/USA          | Australia              |    1 | dual → first listed           |
| Australia/New Zealand  | Australia              |    1 | dual → first listed           |
| Poland/Canada          | Poland                 |    1 | dual → first listed           |
| Russia/Kazakhstan      | Russia                 |    1 | dual → first listed           |
| New Zealand/UK         | New Zealand            |    1 | dual → first listed           |
| Paraguay/Germany       | Paraguay               |    1 | dual → first listed           |
| India/Nepal            | India                  |    1 | dual → first listed           |
| France/Switzerland     | France                 |    1 | dual → first listed           |
| Japan/China            | Japan                  |    1 | dual → first listed           |
| Nepal/Canada           | Nepal                  |    1 | dual → first listed           |
| Azerbaijan/Russia      | Azerbaijan             |    1 | dual → first listed           |
| Canada/Macedonia       | Canada                 |    1 | dual → first listed           |
| Canada/UK              | Canada                 |    1 | dual → first listed           |
| Canada/USA             | Canada                 |    1 | dual → first listed           |
| China/USA              | China                  |    1 | dual → first listed           |
| Ecuador/Germany        | Ecuador                |    1 | dual → first listed           |
| Serbia/Jordan          | Serbia                 |    1 | dual → first listed           |
| Saudi Arabia/USA       | Saudi Arabia           |    1 | dual → first listed           |
| UK/Kenya               | UK                     |    1 | dual → first listed           |
| UK/Iceland             | UK                     |    1 | dual → first listed           |
| UK/Australia           | UK                     |    1 | dual → first listed           |
| UK/Bangladesh          | UK                     |    1 | dual → first listed           |
| Slovakia/USA           | Slovakia               |    1 | dual → first listed           |
| Spain/Brazil           | Spain                  |    1 | dual → first listed           |
| Spain/USA              | Spain                  |    1 | dual → first listed           |
| Switzerland/Greece     | Switzerland            |    1 | dual → first listed           |
| Singapore/Malaysia     | Singapore              |    1 | dual → first listed           |
| USA/Dominican Republic | USA                    |    1 | dual → first listed           |
| UK/S Africa            | UK                     |    1 | dual → first listed           |
| USA/Brazil             | USA                    |    1 | dual → first listed           |
| UK/Russia              | UK                     |    1 | dual → first listed           |
| USA/China              | USA                    |    1 | dual → first listed           |
| USA/Romania            | USA                    |    1 | dual → first listed           |
| USA/Jamaica            | USA                    |    1 | dual → first listed           |

## 2.5 Expedition role groups

**Problem:** 299 role labels, including location variants (`Climber (N Face)`), combined roles (`Leader/Exp Doctor`) and typos (`H-A WOrker`).

**Method:**

1. Remove `(…)` remarks and `?`, then take the **primary role** = the text before the first `/`, `,` or `&`.
2. Apply keyword rules **in order**. The first match wins. Short keywords are matched as whole words, so `Reporter` does not match `porter` and `Press Officer` does not match `pres(ident)`.

| Order | Group                     | Keywords                                                                                                        | Examples                                      |
| ----- | ------------------------- | --------------------------------------------------------------------------------------------------------------- | --------------------------------------------- |
| 0     | Other (non-climbers)      | non-climber, trekker                                                                                            | Non-Climber, Trekker                          |
| 1     | Hired high-altitude staff | h-a, ha-, sirdar, rope, porter, naike, kitchen boy, icefall doctor, ladder                                      | H-A Worker, Sirdar, Rope Team, Icefall Doctor |
| 2     | Leadership                | leader, ldr, dep, deputy, commander, commandant, president, organizer, convenor                                 | Leader, Deputy Leader, Climbing Leader        |
| 3     | Media                     | film, camera, journalist, reporter, photo, tv, bbc, press, producer, video, writer, media, movie                | Film Team, Cameraman, Journalist              |
| 4     | Medical & science         | doctor, nurse, medical, scien, research, physiolog, meteorolog, surveyor                                        | Exp Doctor, Scientist                         |
| 5     | Climber                   | guide                                                                                                           | Climbing Guide                                |
| 6     | Base camp & support       | bc, abc, c1/c2, manager, mgr, cook, kitchen, staff, support, liaison, officer, transport, radio, interpreter, … | BC Manager, Cook, Liaison Officer             |
| 7     | Climber                   | climb, member, everest                                                                                          | Climber, Member                               |
| —     | Other                     | no match                                                                                                        | Historian, Hang-glider Pilot                  |
| —     | Unknown                   | role missing                                                                                                    | 3 rows                                        |

The order matters. _Icefall Doctor_ is a Sherpa route-fixing job, so it must match staff before "doctor". _Climbing Leader_
must match leadership before "climb".

**Result:** 299 labels → **7 role groups + Unknown** (new column `role_group`; the original `expedition_role` is kept).

| Role group                |   Rows |    % | Distinct labels | % hired |
| ------------------------- | -----: | ---: | --------------: | ------: |
| Climber                   | 11,295 | 51.8 |              55 |     0.1 |
| Hired high-altitude staff |  6,703 | 30.7 |              27 |   100.0 |
| Leadership                |  2,699 | 12.4 |              74 |     0.1 |
| Medical & science         |    458 |  2.1 |              26 |     0.0 |
| Base camp & support       |    392 |  1.8 |              73 |     4.3 |
| Media                     |    240 |  1.1 |              35 |     0.4 |
| Other                     |     23 |  0.1 |               9 |     0.0 |
| Unknown                   |      3 |  0.0 |               — |       — |

**Validation:** the independent `hired` column agrees with the grouping. 100% of hired high-altitude staff are `hired = True`
and only 0.1% of climbers are. The full label → group mapping is in `tables/role_group_mapping.csv`.

## 2.6 Redundant columns

| Column          | Decision             | Reason                                                                                                                                                                                                                                                                                               |
| --------------- | -------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| peak_id         | **Dropped**          | Only one value (`EVER`), so it carries no information                                                                                                                                                                                                                                                |
| peak_name       | **Dropped**          | Only one value (`Everest`)                                                                                                                                                                                                                                                                           |
| died            | **Kept** (derivable) | `died == death_cause.notna()` for **all 21,813 rows (0 mismatches)**. Kept because it is a complete True/False flag with no NaN: `df.died.mean()` is the death rate, which is simpler and safer in charts than testing for blanks. Since it agrees 100% with `death_cause`, it cannot contradict it. |
| injured         | **Kept** (derivable) | `injured == injury_type.notna()` for all rows (0 mismatches). Same reason.                                                                                                                                                                                                                           |
| expedition_role | **Kept**             | Original detail kept next to `role_group` for traceability                                                                                                                                                                                                                                           |
| all others      | **Kept**             | Each answers a question for the visualizations (time, season, sex, age, country, role, oxygen, success, death, injury, dates, agency)                                                                                                                                                                |

**New columns added:** `date_order_issue` (2.2), `dual_citizenship` (2.4), `role_group` (2.5), `age_iqr_outlier` (2.7).

## 2.7 Age outliers (box plot + IQR rule)

Ages used: **20,997** (816 missing ages excluded).

|  Q1 | Median |  Q3 | IQR | Lower fence (Q1 − 1.5·IQR) | Upper fence (Q3 + 1.5·IQR) |
| --: | -----: | --: | --: | -------------------------: | -------------------------: |
|  29 |     35 |  43 |  14 |                      **8** |                     **64** |

- Below 8: **0**
- Above 64: **177** (ages 65–85)

See `figures/03_age_boxplot_iqr.png`.

**Decision: keep all ages; flag outliers in `age_iqr_outlier`.**

- The IQR rule shows a value is _rare_, not that it is _wrong_. Age has a long right tail, and on a skewed variable the IQR rule naturally flags the tail.
- All values are physically plausible. Nothing is ≤ 0 or > 100, and nothing is below the lower fence.
- The extremes match documented real records: a 13-year-old American summiter (2010) and a 13-year-old Indian girl (2014), the youngest summiters;
  an 80-year-old Japanese summiter (2013), the oldest summiter; and an 85-year-old Nepali leader who died in 2017 trying to regain the oldest-summiter record.
- Removing older climbers would bias any age vs. success / death analysis.

## 2.8 Before / after summary

| Metric                                           |  Before (raw) |                       After (clean) |
| ------------------------------------------------ | ------------: | ----------------------------------: |
| Rows                                             |        21,813 |                              21,813 |
| Columns                                          |            26 |                                  28 |
| Exact duplicate rows                             |             0 |                                   0 |
| Missing cells (total)                            |       100,647 |                              97,822 |
| Date columns type                                | text (object) |                          datetime64 |
| Impossible date orders (termination < highpoint) |           208 |                                   0 |
| Distinct citizenship values                      |           168 |                                 112 |
| Dual-citizenship strings (contain "/")           |            99 | 0 (kept as `dual_citizenship` flag) |
| Role labels → role groups (incl. Unknown)        |           299 |                                   8 |
| Constant columns                                 |             2 |                                   0 |
| Missing trekking_agency                          |         3,033 |                 0 ("None recorded") |
| Rows with age (usable for age charts)            |        20,997 |                              20,997 |
| Rows removed                                     |             — |                               **0** |

**Missing values that changed (on purpose):** `termination_date` +208 (impossible dates removed) and `trekking_agency` −3,033 (labelled).
Every other column has exactly the same missing values as the raw data. **Nothing was invented.**

## 2.9 Final cleaned dataset: `everest_clean.csv`

21,813 rows × 28 columns. Dates are saved as `YYYY-MM-DD`; read them with
`pd.read_csv("everest_clean.csv", parse_dates=["basecamp_date", "highpoint_date", "termination_date"])`.

| Column               | Type  | Description                                                   |
| -------------------- | ----- | ------------------------------------------------------------- |
| expedition_id        | text  | Expedition key                                                |
| member_id            | text  | Unique row key (person on an expedition)                      |
| year                 | int   | Season year (winter = year the season starts)                 |
| season               | text  | Spring / Autumn / Winter / Summer                             |
| sex                  | text  | M / F                                                         |
| age                  | float | Age; NaN = unknown (816)                                      |
| age_iqr_outlier      | bool  | **New.** Age > 64 (IQR rule); kept                            |
| citizenship          | text  | **Cleaned.** One standardized country                         |
| dual_citizenship     | bool  | **New.** Raw value listed two countries                       |
| expedition_role      | text  | Original role label                                           |
| role_group           | text  | **New.** 7 role groups + Unknown                              |
| hired                | bool  | Hired staff                                                   |
| highpoint_metres     | float | Highest altitude reached; NaN = unknown                       |
| success              | bool  | Reached the summit                                            |
| solo                 | bool  | Solo climb                                                    |
| oxygen_used          | bool  | Used supplementary oxygen                                     |
| died                 | bool  | Died (= death_cause present)                                  |
| death_cause          | text  | NaN = did not die                                             |
| death_height_metres  | float | NaN = did not die / unknown                                   |
| injured              | bool  | Injured (= injury_type present)                               |
| injury_type          | text  | NaN = not injured                                             |
| injury_height_metres | float | NaN = not injured / unknown                                   |
| basecamp_date        | date  | **Cleaned.** Arrival at base camp                             |
| highpoint_date       | date  | **Cleaned.** Date of highpoint                                |
| termination_date     | date  | **Cleaned.** End of expedition; 208 impossible values removed |
| date_order_issue     | bool  | **New.** termination_date was removed for this row            |
| termination_reason   | text  | Why the expedition ended                                      |
| trekking_agency      | text  | **Cleaned.** "None recorded" if blank                         |

---

## Notes for the visualization stage

- **Age charts:** use `df.dropna(subset=["age"])` and state _"816 climbers (3.7%) with unknown age excluded"_.
- **Height charts:** drop NaN `highpoint_metres` / `death_height_metres` for that chart only and state the count.
- **Death/injury cause charts:** filter `died == True` / `injured == True`; blanks are not "unknown causes".
- **Duration charts** (e.g. days from base camp to termination): `termination_date` is missing for 4,202 rows, including the 208 flagged ones.
- **Country charts:** USSR, Yugoslavia and Czechoslovakia appear as their own (historical) countries.
