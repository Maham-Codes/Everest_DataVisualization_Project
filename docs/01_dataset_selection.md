# 01 | Finding our mountain

[Back to the story](../README.md) · [Next: cleaning](02_data_preparation.md)

Mountains have always made us curious. We chose Everest because its history lets us explore far more than altitude: changing participation, expedition roles, recorded success and human cost. The Himalayan Database, accessed through TidyTuesday according to our cleaning report, provides the historical member and expedition information. The extract is filtered to Everest and includes expedition dates and termination reasons joined from the expedition data.

## What is inside the dataset

Our extract has 21,813 rows, 26 original attributes, 2,145 distinct expeditions and 73 observed years between 1921 and 2019. One row is one person on one expedition, not necessarily a unique person or a summit attempt.

| Type | Examples | Why useful |
|---|---|---|
| Quantitative | age, highpoint_metres | Distribution and elevation context |
| Categorical | citizenship, season, sex, expedition_role | Group comparisons |
| Temporal | year, basecamp_date, highpoint_date, termination_date | Historical patterns |
| Boolean | success, oxygen_used, hired, died, injured, solo | Recorded outcomes and characteristics |
| Identifiers | expedition_id, member_id | Expedition counts and comparisons within expeditions |
| Geographic proxy | citizenship | Representative country locations, not residence or routes |

![Representative locations of the ten largest citizenship groups](../narrative_outputs/glacier_edition/matplotlib/16_citizenship_map.png)

The proportional symbol map communicates geographic participation using marker area rather than country area. It does not show climbing routes or all 112 cleaned citizenship labels.

## Data provenance and access

- [Himalayan Database](https://www.himalayandatabase.com/) — original data source named in the project.
- [TidyTuesday](https://github.com/rfordatascience/tidytuesday) — distribution project named in the cleaning report; the exact upstream release URL and redistribution terms should be confirmed before public release.
- [Raw extract](../data/raw/everest_climbers_raw.csv), [raw backup](../data/raw/everest_raw_backup.csv), [cleaned extract](../data/processed/everest_clean.csv).
- [Notebook 01](../01_everest_cleaning.ipynb) and [original cleaning report](../CLEANING_REPORT.md) document the extract and inspection.

The original source’s redistribution terms and privacy considerations apply to individual records. A unique member-record ID is not evidence of unique people across expeditions.
