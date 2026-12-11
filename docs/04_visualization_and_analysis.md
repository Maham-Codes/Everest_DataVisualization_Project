# 04 | Beyond the summit: visualization and analytical evidence

[Back to the story](../README.md) · [Previous](03_data_reduction.md) · [Next: ethics](05_ethics_and_design.md)

Our first plots raised more questions than they answered. We moved from descriptive comparisons to carefully defined analytical populations, then assembled a narrative and an interactive explorer.

## Notebook 02: Exploratory analysis

[Notebook 02](../02_everest_eda.ipynb) validates the cleaned data, derives decade, age bands, readable labels and eligible elapsed times, and exports [analysis features](../eda_outputs/everest_analysis_features.csv). It investigates historical participation, demographics, success by season/oxygen/age/role/sex, risk, hired personnel and multivariate stratification. Its 17 Plotly exports accompany static Matplotlib figures and supporting tables.

![Stratified success patterns with sparse cells suppressed](../eda_outputs/chapter_07_multivariate_success_patterns/matplotlib/stratified_heatmap.png)

The heatmap helps compare multiple characteristics without mixing all populations together. Suppressed cells are not zero outcomes. The [EDA handoff](../eda_outputs/chapter_08_validated_narrative_findings/tables/analytical_handoff.csv) records questions for deeper investigation.

## Notebook 03: Looking beneath the surface

[Notebook 03](../03_everest_advanced_analytics.ipynb) consumes Notebook 02's feature dataset and exports nine interactive charts. We compare similar groups, estimate uncertainty while accounting for shared expeditions, and use statistical models to see how associations change after adjustment. We also explore unusual historical years and test whether expedition profiles form meaningful groups. The notebook contains the detailed methods.

### Historical change

![Recorded success and death proportions connected chronologically](../narrative_outputs/glacier_edition/matplotlib/17_success_risk_trajectory.png)

Between the 1980s and 2010s recorded success rose from 8.71% to 62.47%, while recorded death proportion fell from 2.90% to 0.94%. The axes represent two different proportions; the line connects decades, not a causal relationship. Investigate historical practices and coverage rather than declaring the mountain safe.

### Oxygen and comparable populations

![Successive analytical restrictions and retained records](../narrative_outputs/glacier_edition/matplotlib/18_selection_waterfall.png)

The analysis restricts 21,813 records to 15,083 nonhired, 11,288 climber-role records, 9,255 spring records and 6,890 from 2000–2019. These restrictions do not delete source data. The pooled oxygen association is 75.20 percentage points (95% expedition-bootstrap interval 72.82–77.57). A within-expedition analysis uses 4,458 records in 497 expeditions with both recorded oxygen categories; the overlap-weighted difference is 71.58 points (68.60–74.57), or 71.56 excluding 2014–15.

![Within-expedition oxygen association and sensitivity interval](../narrative_outputs/act_04_mathematical_evidence/matplotlib/14_within_expedition.png)

This supports further review of oxygen recording and expedition logistics, not a treatment effect or pre-climb prediction. Oxygen can be recorded during ascent; no recorded use is not verified nonuse.

### Demographic comparisons and model adjustment

![Recorded sex odds ratios across different analytical stages](../narrative_outputs/glacier_edition/matplotlib/20_connected_odds.png)

Crude recorded male-versus-female odds ratio is 1.32, restricted climbers 0.83, complete cases 0.82, adjusted model A 1.05 and adjusted model B 1.06 (0.87–1.28). Models A and B use the same 9,073 complete cases; A includes age, year, spring and recorded sex, and B adds retrospective oxygen use. Cluster-robust intervals account for expedition dependence. The change reflects selection and adjustment, not a causal decomposition; odds-ratio noncollapsibility also matters. Avoid crude demographic screening. The oxygen estimate also changes when disrupted years are excluded, reminding us that model estimates depend on the records included.

### When evidence is insufficient

We found no stable single turning point in the historical trend: removing individual years moved the candidate date from 1986 as far as 2008. Some seasonal mortality comparisons contained too few outcomes for reliable interpretation, and the expedition clusters were not sufficiently distinct. We chose not to turn those patterns into confident claims. This does not prove that the groups are equal or that risk is absent.

[Complete evidence ledger](../narrative_outputs/final_evidence_ledger.csv) · [Advanced outputs](../advanced_analytics_outputs/)

## Notebook 04: Turning evidence into a story

[Notebook 04](../04_everest_narrative.ipynb) uses the existing statistical exports to organize four narrative acts, demographic context and five Glacier edition encodings. The 20 charts have static PNGs, standalone Plotly HTML and data tables. Download HTML and open locally for full interaction; GitHub generally displays source rather than executing Plotly HTML.

| Visualization | Source formats | Interpretation guardrail |
|---|---|---|
| Participation and recorded success rose together | [PNG](../narrative_outputs/act_01_historical_evolution/matplotlib/01_participation_and_success.png) · [HTML](../narrative_outputs/act_01_historical_evolution/plotly/01_participation_and_success.html) · [CSV](../narrative_outputs/act_01_historical_evolution/tables/01_participation_and_success.csv) | 1940s success rate omitted (n=3). Member records are not unique people. |
| Spring has the highest recorded summit success | [PNG](../narrative_outputs/act_02_success_patterns/matplotlib/02_seasonal_success.png) · [HTML](../narrative_outputs/act_02_success_patterns/plotly/02_seasonal_success.html) · [CSV](../narrative_outputs/act_02_success_patterns/tables/02_seasonal_success.csv) | All recorded member roles included; season is not a causal explanation. Rates omitted for n < 30. |
| Recorded oxygen use is associated with success within spring, 2010s | [PNG](../narrative_outputs/act_02_success_patterns/matplotlib/03_oxygen_within_spring.png) · [HTML](../narrative_outputs/act_02_success_patterns/plotly/03_oxygen_within_spring.html) · [CSV](../narrative_outputs/act_02_success_patterns/tables/03_oxygen_within_spring.csv) | Oxygen may be recorded during ascent; selection and other confounding remain. Rates omitted for n < 30. |
| More recorded deaths need not mean a higher recorded death rate | [PNG](../narrative_outputs/act_03_human_cost/matplotlib/04_death_counts_and_rates.png) · [HTML](../narrative_outputs/act_03_human_cost/plotly/04_death_counts_and_rates.html) · [CSV](../narrative_outputs/act_03_human_cost/tables/04_death_counts_and_rates.csv) | 1980s to 2010s comparison. Rates are not unbiased estimates of climbing risk. |
| Recorded summit success fell sharply in 2014 and 2015 | [PNG](../narrative_outputs/act_03_human_cost/matplotlib/05_disrupted_years.png) · [HTML](../narrative_outputs/act_03_human_cost/plotly/05_disrupted_years.html) · [CSV](../narrative_outputs/act_03_human_cost/tables/05_disrupted_years.csv) | The dataset measures outcomes, not the causes of historical disruptions. Rates omitted for n < 30. |
| Recorded success differs by employment status | [PNG](../narrative_outputs/act_03_human_cost/matplotlib/06_member_success.png) · [HTML](../narrative_outputs/act_03_human_cost/plotly/06_member_success.html) · [CSV](../narrative_outputs/act_03_human_cost/tables/06_member_success.csv) | Hired records are selectively documented; comparisons are descriptive. Rates omitted for n < 30. |
| Recorded death proportions differ by employment status | [PNG](../narrative_outputs/act_03_human_cost/matplotlib/07_member_deaths.png) · [HTML](../narrative_outputs/act_03_human_cost/plotly/07_member_deaths.html) · [CSV](../narrative_outputs/act_03_human_cost/tables/07_member_deaths.csv) | Selective documentation prevents unbiased occupational risk comparisons. Rates omitted for n < 30. |
| Recorded participation is concentrated in a few citizenship groups | [PNG](../narrative_outputs/supporting_demographics/matplotlib/08_citizenship.png) · [HTML](../narrative_outputs/supporting_demographics/plotly/08_citizenship.html) · [CSV](../narrative_outputs/supporting_demographics/tables/08_citizenship.csv) | First-listed citizenship convention inherited from Notebook 01; counts include hired personnel. |
| How we constructed a comparable population | [PNG](../narrative_outputs/act_04_mathematical_evidence/matplotlib/09_subset_flow.png) · [HTML](../narrative_outputs/act_04_mathematical_evidence/plotly/09_subset_flow.html) · [CSV](../narrative_outputs/act_04_mathematical_evidence/tables/09_subset_flow.csv) | Excluded records remain in the original dataset. |
| Oxygen association across comparable periods | [PNG](../narrative_outputs/act_04_mathematical_evidence/matplotlib/10_oxygen.png) · [HTML](../narrative_outputs/act_04_mathematical_evidence/plotly/10_oxygen.html) · [CSV](../narrative_outputs/act_04_mathematical_evidence/tables/10_oxygen.csv) | Expedition bootstrap intervals; retrospective association. |
| Exploratory associations with summit success | [PNG](../narrative_outputs/act_04_mathematical_evidence/matplotlib/11_season_and_oxygen.png) · [HTML](../narrative_outputs/act_04_mathematical_evidence/plotly/11_season_and_oxygen.html) · [CSV](../narrative_outputs/act_04_mathematical_evidence/tables/11_season_and_oxygen.csv) | Clustered inference and Holm correction in Notebook 03. |
| How selection and adjustment change the recorded sex comparison | [PNG](../narrative_outputs/act_04_mathematical_evidence/matplotlib/12_sex_stages.png) · [HTML](../narrative_outputs/act_04_mathematical_evidence/plotly/12_sex_stages.html) · [CSV](../narrative_outputs/act_04_mathematical_evidence/tables/12_sex_stages.csv) | An interval crossing one does not establish equality. |
| Adjusted associations and sensitivity analysis | [PNG](../narrative_outputs/act_04_mathematical_evidence/matplotlib/13_adjusted_models.png) · [HTML](../narrative_outputs/act_04_mathematical_evidence/plotly/13_adjusted_models.html) · [CSV](../narrative_outputs/act_04_mathematical_evidence/tables/13_adjusted_models.csv) | Model B includes retrospective oxygen use; no causal interpretation. |
| Oxygen association within mixed-use expeditions | [PNG](../narrative_outputs/act_04_mathematical_evidence/matplotlib/14_within_expedition.png) · [HTML](../narrative_outputs/act_04_mathematical_evidence/plotly/14_within_expedition.html) · [CSV](../narrative_outputs/act_04_mathematical_evidence/tables/14_within_expedition.csv) | Overlap-weighted differences; residual confounding remains. |
| Historical anomalies identified by a mathematical rule | [PNG](../narrative_outputs/act_04_mathematical_evidence/matplotlib/15_anomalies.png) · [HTML](../narrative_outputs/act_04_mathematical_evidence/plotly/15_anomalies.html) · [CSV](../narrative_outputs/act_04_mathematical_evidence/tables/15_anomalies.csv) | Flags are exploratory; historical causes require external evidence. |
| Where recorded participation is concentrated | [PNG](../narrative_outputs/glacier_edition/matplotlib/16_citizenship_map.png) · [HTML](../narrative_outputs/glacier_edition/plotly/16_citizenship_map.html) · [CSV](../narrative_outputs/glacier_edition/tables/16_citizenship_map.csv) | Top ten citizenship labels; representative points, not routes or residence. |
| Success and recorded fatalities evolved together | [PNG](../narrative_outputs/glacier_edition/matplotlib/17_success_risk_trajectory.png) · [HTML](../narrative_outputs/glacier_edition/plotly/17_success_risk_trajectory.html) · [CSV](../narrative_outputs/glacier_edition/tables/17_success_risk_trajectory.csv) | Chronological connections; historical coverage changes limit risk comparisons. |
| How the analytical population was constructed | [PNG](../narrative_outputs/glacier_edition/matplotlib/18_selection_waterfall.png) · [HTML](../narrative_outputs/glacier_edition/plotly/18_selection_waterfall.html) · [CSV](../narrative_outputs/glacier_edition/tables/18_selection_waterfall.csv) | Each floating bar shows excluded records; final bar shows retained records. |
| A century of recorded summit outcomes | [PNG](../narrative_outputs/glacier_edition/matplotlib/19_year_grid.png) · [HTML](../narrative_outputs/glacier_edition/plotly/19_year_grid.html) · [CSV](../narrative_outputs/glacier_edition/tables/19_year_grid.csv) | × no records; ○ fewer than 30 records; blue scale shows reported rates. |
| How analytical choices change the apparent association | [PNG](../narrative_outputs/glacier_edition/matplotlib/20_connected_odds.png) · [HTML](../narrative_outputs/glacier_edition/plotly/20_connected_odds.html) · [CSV](../narrative_outputs/glacier_edition/tables/20_connected_odds.csv) | Different populations and models; intervals crossing one do not prove equality. |

## Streamlit: the interactive research explorer

[App](../dashboard/app.py) · [Chart helpers](../dashboard/glacier_charts.py) · [Bundled evidence](../dashboard/evidence/) · [Dashboard notes](../dashboard/README.md)

![Streamlit Overview screenshot](../accessibility/streamlit/overview.png)

| View | Interaction and purpose |
|---|---|
| Overview | Geography and citizenship counts; hover for details |
| History | Decade trajectory and year grid |
| Success | Population waterfall and within-expedition intervals |
| Hidden patterns | Odds-ratio stages and evidence |
| Risk | Counts and historical anomalies |
| Explorer | Year, season, role and member-type filters; aggregate rate recalculation |
| Evidence | Evidence ledger and CSV download |

Explorer filters apply to bundled aggregate counts, not the fixed statistical estimates on the narrative pages. Rates below 30 records are withheld. The revised dashboard design uses darker labels, stronger marks, numerical alternatives and visible keyboard focus styles.
