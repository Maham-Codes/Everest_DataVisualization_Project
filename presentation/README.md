# Presentation charts

Six mountain-themed charts made for the class presentation *Everest: Beyond the Summit*.
They are built from the same cleaned data as the rest of the project.

Regenerate them with:

```
python presentation/make_charts.py
```

| File | Chart | What it shows |
|---|---|---|
| `charts/ridgeline.png` | Ridgeline (joy plot) of `highpoint_metres` by decade | High points move from spread out (6,000–8,500 m) to one sharp peak at the 8,849 m summit |
| `charts/calendar.png` | Calendar heatmap of summits per day in May, 2000–2019 | 94.7% of summits happen in May; 291 people summited on 23 May 2019 |
| `charts/deaths.png` | Deaths by year and altitude, marked by cause group | 117 of 303 deaths with a recorded height were at or above 8,000 m |
| `charts/pyramid.png` | Subset flow drawn as a stepped pyramid | 21,813 records narrowed to 4,458 comparable records for the oxygen comparison |
| `charts/route.png` | Connected scatter: success % vs death % by decade | Success rose from 8.7% to 62.5% and the death rate fell, while deaths rose from 60 to 83 |
| `charts/waffle.png` | Waffle of 100 mountain icons per group | Hired staff summited 73 in 100, non-hired 34 in 100 |

Inputs: `data/processed/everest_clean.csv`, `aggregated/everest_by_decade.csv`.
The oxygen and hired-staff figures shown on the slides come from
`narrative_outputs/act_04_mathematical_evidence/tables/` and `narrative_outputs/act_03_human_cost/`.
