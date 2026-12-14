# EVEREST | Beyond the Summit

**A century of ambition, achievement and human cost · 1921–2019**

![A century of ambition, achievement and human cost](Everest.png)

We have always been fascinated by mountains. When we think about Everest, the first image that comes to mind is usually a climber standing on the summit. But what happens before that moment? Who gets there, who helps them, and what changes when thousands of people begin attempting the same extraordinary challenge?

We explored the Himalayan Database to find out. What began as a simple question became a story about a changing mountain, the limitations of historical records and the people behind each recorded outcome.

| 21,813 member records | 2,145 expeditions | 10,036 recorded successes | 306 recorded deaths             |
| --------------------- | ----------------- | ------------------------- | ------------------------------- |
| 1921–2019             | 73 observed years | 46.0% recorded success    | 1.40% recorded death proportion |

One record represents a person on an expedition, not necessarily a unique individual or a summit attempt. All percentages describe recorded members, not individual climbing probabilities.

## Base camp | Making sense of the records

We preserved every row while addressing missing information, inconsistent citizenship labels and roles, impossible dates and redundant attributes. We flagged unusual ages rather than deleting plausible extremes. Aggregating by year, decade and citizenship helped us see the historical picture while preserving the detailed source for further analysis.

[Dataset selection](docs/01_dataset_selection.md) · [Cleaning](docs/02_data_preparation.md) · [Reduction](docs/03_data_reduction.md)

## Act I | A mountain transformed

![Success and recorded death proportions across modern decades](narrative_outputs/glacier_edition/matplotlib/17_success_risk_trajectory.png)

Recorded summit success increased from **8.71% in the 1980s to 62.47% in the 2010s**, while recorded death proportion declined from 2.90% to 0.94%. Yet the number of recorded deaths rose from 60 to 83 across those endpoints. A lower proportion does not necessarily mean fewer deaths, and changing historical coverage prevents a simple conclusion about safety.

**Why it matters:** investigate changes in expedition operations, participant composition and recording practices using both counts and rates.

## Act II | Success is not a simple answer

![Recorded summit success by season](narrative_outputs/act_02_success_patterns/matplotlib/02_seasonal_success.png)

Spring recorded 52.13% success compared with 11.00% in autumn. We also found a substantial association with recorded oxygen use, but the raw groups mix different roles and periods. We narrowed the comparison to nonhired climber-role spring records in 2000–2019, then looked within expeditions containing both oxygen categories.

![Within-expedition oxygen difference and uncertainty](narrative_outputs/act_04_mathematical_evidence/matplotlib/14_within_expedition.png)

The within-expedition overlap-weighted difference was **71.58 percentage points** (95% bootstrap interval 68.60–74.57), and remained similar excluding 2014–15. Oxygen is recorded retrospectively, so this is not a causal treatment effect.

**What we can do:** prioritize investigation of oxygen documentation, timing and expedition logistics with specialists; do not turn this association into personal safety advice.

## Act III | The people behind the summit

![Recorded success by hired status](narrative_outputs/act_03_human_cost/matplotlib/06_member_success.png)

6,730 records represent hired personnel. Their recorded success proportion was 72.96%, versus 33.99% for nonhired records. Recorded death proportions were 1.78% and 1.23% respectively. Different responsibilities and selective coverage mean these are not fair occupational risk comparisons. They do, however, remind us that the summit story includes the people supporting expeditions.

**What we can do:** make hired personnel visible in aggregate reporting, improve coverage and investigate exposure and responsibilities before making occupational comparisons.

## Act IV | Questioning our own findings

![Crude, restricted and adjusted demographic odds ratios](narrative_outputs/glacier_edition/matplotlib/20_connected_odds.png)

The recorded male-versus-female success odds ratio changed from 1.32 in all records to 0.83 in restricted climbers and 1.06 in adjusted model B (interval 0.87–1.28). This taught us why crude group comparisons can mislead. Three sparse fatality contrasts were withheld; clustering failed its quality gate; the candidate historical breakpoint was unstable. We chose to show uncertainty instead of manufacturing a conclusion.

**What we can do:** avoid crude demographic screening, collect more complete evidence and validate exploratory findings independently.

## From insights to actions

| Evidence                                                                    | Responsible next step                                                        |
| --------------------------------------------------------------------------- | ---------------------------------------------------------------------------- |
| Historical success and mortality proportions changed                        | Review operational and recording changes; monitor counts alongside rates     |
| Oxygen association persists in restricted and within-expedition comparisons | Investigate exposure timing and logistics; avoid causal or predictive claims |
| Demographic association changes with population and adjustment              | Use comparable populations and uncertainty, not crude rankings               |
| Hired personnel show distinct recorded outcomes                             | Improve documentation of roles and exposure                                  |
| Breakpoint is unstable and fatality comparisons are sparse                  | Seek independent historical evidence and stronger coverage                   |
| Expedition clustering quality gate fails                                    | Do not market unsupported expedition profiles                                |

[Full evidence ledger](narrative_outputs/final_evidence_ledger.csv) · [Analysis and visualization catalogue](docs/04_visualization_and_analysis.md)

## Explore the project

| Notebook                                                     | Purpose                                                        |
| ------------------------------------------------------------ | -------------------------------------------------------------- |
| [01 Cleaning](01_everest_cleaning.ipynb)                     | Inspect, clean, validate and aggregate                         |
| [02 EDA](02_everest_eda.ipynb)                               | Explore patterns and engineer analysis features                |
| [03 Advanced analytics](03_everest_advanced_analytics.ipynb) | Quantify associations and uncertainty; evaluate evidence gates |
| [04 Narrative](04_everest_narrative.ipynb)                   | Assemble evidence into a coherent visual story                 |

There are 46 standalone interactive Plotly HTML exports across the three analysis notebooks, accompanied by Matplotlib PNGs and tables. For an interactive example, download [the historical year grid HTML](narrative_outputs/glacier_edition/plotly/19_year_grid.html) and open it in a browser. GitHub's file preview does not execute these interactive charts.

### Run locally

From the repository root, with Python installed:

```bash
python -m pip install -r requirements.txt
python -m streamlit run dashboard/app.py
```

The Streamlit snapshot reads bundled evidence and does not require a notebook rerun. It includes Overview, History, Success, Hidden patterns, Risk, Explorer and Evidence. Geographic assets may require internet access. The Explorer filters aggregate counts; fixed statistical findings do not change with its filters.

For full reproduction, open the four notebooks in Jupyter or VS Code and run them in numerical order from the project root. Notebook 02 reads the cleaned CSV; Notebook 03 reads its analysis features; Notebook 04 reads the analytical exports. Regenerate the dashboard evidence snapshot if source results change. Dependencies are listed in [requirements.txt](requirements.txt); they are not version-pinned, so exact environment reproduction is not guaranteed.

## Behind the story

Curious about how we got here? Follow the journey through the data, from the first raw records to the final visualizations.

| Explore                                                       | What you will find                                                    |
| ------------------------------------------------------------- | --------------------------------------------------------------------- |
| [Finding our mountain](docs/01_dataset_selection.md)          | Where the records come from and what they mean                        |
| [Preparing for the expedition](docs/02_data_preparation.md)   | How we cleaned the data without losing people from the story          |
| [Seeing the bigger picture](docs/03_data_reduction.md)        | How we turned thousands of records into useful summaries              |
| [Beyond the summit](docs/04_visualization_and_analysis.md)    | Our visual discoveries, statistical evidence and interactive explorer |
| [Telling the story responsibly](docs/05_ethics_and_design.md) | Accessibility, ethical design and the limits of our evidence          |

## A story everyone should be able to explore

Our Glacier theme combines clear typography, a blue sequential palette, distinct marker shapes and numerical alternatives. We follow accessibility practices informed by the Revised Section 508 Standards and WCAG, including avoiding color-only explanations and improving contrast. We tested color vision simulations and increased OS text scaling in the dashboard. These checks are not a formal declaration of full conformance. See our [accessibility and design notes](docs/05_ethics_and_design.md) for the screenshots and scope of testing.

## About the data

The records come from [The Himalayan Database](https://www.himalayandatabase.com/) via [TidyTuesday](https://github.com/rfordatascience/tidytuesday), as documented in our [cleaning notes](CLEANING_REPORT.md). Historical coverage varies, and these observations end in 2019. Our results describe recorded outcomes, not predictions or personal climbing safety guidance. The original data source's redistribution terms and privacy considerations apply to member-level records.

_Everest may be measured in metres, but its story cannot be measured by altitude alone. The summit is only one part of the journey._
