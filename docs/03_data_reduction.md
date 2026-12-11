# 03 | Seeing the bigger picture

[Back to the story](../README.md) · [Previous](02_data_preparation.md) · [Next: visualization](04_visualization_and_analysis.md)

Standing too close to a mountain makes it hard to see its shape. Similarly, individual records are not the easiest way to understand a century of change. We use aggregation to move from member-level detail to years, decades and citizenship groups, without discarding the original dataset.

## Three ways to look at Everest

| table                                    | unit (one row = …)      |   rows |   columns |   file_size_KB |   rows_vs_input_% |
|:-----------------------------------------|:------------------------|-------:|----------:|---------------:|------------------:|
| data/processed/everest_clean.csv (input) | person on an expedition |  21813 |        28 |         4431.9 |           100     |
| aggregated/everest_by_year.csv           | year                    |     73 |         9 |            2.6 |             0.335 |
| aggregated/everest_by_decade.csv         | decade                  |     10 |        10 |            0.5 |             0.046 |
| aggregated/everest_by_country.csv        | country                 |    112 |         9 |            4.2 |             0.513 |

Annual aggregation retains about 0.335% of the input row count; decade aggregation 0.046%; citizenship aggregation 0.513%. These are reductions in rows, not percentages of people retained. The compact files make historical plots and group comparisons easier to construct.

## Keeping the numbers honest

For every group, count recorded members, successful records, deaths and hired staff. A rate is the corresponding outcome count divided by the member-record count, not an average of already rounded subgroup rates. Count distinct expeditions within each group; do not sum overlapping country expedition counts. The aggregates reconcile to 21,813 records, 10,036 successes, 306 deaths and 6,730 hired records. The member-level data remain necessary for comparisons between similar groups and statistical estimates of uncertainty.

![Participation and recorded success by decade](../narrative_outputs/act_01_historical_evolution/matplotlib/01_participation_and_success.png)

Aligned panels let us compare count and rate without a misleading dual axis. The 1940s rate is withheld because only three records are available. Missing years are gaps, not zero activity.

## Explore the summaries

- [Notebook 01](../01_everest_cleaning.ipynb), Part 3
- [Full reduction report](../DATA_REDUCTION_REPORT.md)
- [Reduction audit](../tables/data_reduction_row_counts.csv)
- [Annual data](../aggregated/everest_by_year.csv), [decade data](../aggregated/everest_by_decade.csv), [citizenship data](../aggregated/everest_by_country.csv)

Notebook 02 creates additional analysis features in a separate file rather than rewriting the clean input. Notebook 03 also explores expedition-level profiles via standardized features and K-means, but the resulting groups were not distinct enough to support a meaningful interpretation.
