# 02 | Preparing for the expedition

[Back to the story](../README.md) · [Previous](01_dataset_selection.md) · [Next: reduction](03_data_reduction.md)

Before we could explore Everest, we needed to understand the gaps in its records. Our rule was simple: never invent observations. Notebook 01 preserves the raw file and works on a copy, retaining every member record.

## Missing values and dates

![Missing values by raw attribute](../figures/01_missing_values_raw.png)

We distinguish structural absence from unknown information. Event details are usually absent when no injury or death is recorded; we keep those fields missing rather than manufacturing heights or causes. Unknown age (816 records) and highpoint elevation (5,395 records) are retained and omitted only from analyses requiring them. We label 3,033 missing agency entries `None recorded`, not proof of no agency. Three dates are parsed; 208 termination dates earlier than highpoint are set to missing and flagged, not guessed.

## Categories and redundancy

![Recorded expedition roles grouped into eight categories](../figures/02_role_groups.png)

We standardize citizenship using first-listed citizenship for 99 slash-separated entries and retain a dual-citizenship flag. The number of citizenship labels falls from 168 to 112. Ordered keyword rules group 299 role descriptions into seven groups plus Unknown, with a mapping table so the original labels can be traced. Peak ID and peak name are constant in this Everest-only extract and removed. Date-order, age-outlier and dual-citizenship flags plus role grouping account for the net increase in columns.

## Outliers

![Age histogram and boxplot with IQR fences](../figures/03_age_boxplot_iqr.png)

The IQR rule flags 177 ages above 64. Rare ages are not automatically errors: we retain them with `age_iqr_outlier` instead of trimming the population. The flag does not independently verify every age.

## Before and after

| Metric                                             | Before (raw)   | After (clean)   |
|:---------------------------------------------------|:---------------|:----------------|
| Rows                                               | 21,813         | 21,813          |
| Columns                                            | 26             | 28              |
| Exact duplicate rows                               | 0              | 0               |
| Missing cells (total)                              | 100,647        | 97,822          |
| Date columns type                                  | text (object)  | datetime64      |
| Impossible date orders (termination < highpoint)   | 208            | 0               |
| Distinct citizenship values                        | 168            | 112             |
| Dual-citizenship strings (contain '/')             | 99             | 0               |
| Distinct role labels → role groups (incl. Unknown) | 299            | 8               |
| Constant columns (peak_id, peak_name)              | 2              | 0               |
| Missing trekking_agency                            | 3033           | 0               |
| Rows with age (usable for age charts)              | 20,997         | 20,997          |
| Age outliers removed                               | 0              | 0               |

Missing-cell counts span different column sets and are not directly comparable as a completeness rate. Date types refer to the in-memory representation; CSV readers must parse them again. Structural missingness and incomplete event details still require careful interpretation.

## Explore our cleaning process

Run [Notebook 01](../01_everest_cleaning.ipynb) from the repository root. It backs up the raw CSV, records transformations, writes the cleaned file and verifies the round trip. The [executed HTML](../everest_cleaning.html) shows the code and results before and after cleaning.

- [Cleaning log](../tables/cleaning_log.csv)
- [Missing strategies](../tables/missing_values_strategy.csv)
- [Citizenship changes](../tables/citizenship_changes.csv)
- [Role mapping](../tables/role_group_mapping.csv)
- [Before/after summary](../tables/before_after_summary.csv)
- [Full cleaning report](../CLEANING_REPORT.md)
