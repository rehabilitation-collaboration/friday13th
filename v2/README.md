# v2: analysis of the replacement version

The first posted version is retracted (see the notice at the top of the repository README). This folder holds the data and
analysis of the version that replaces it. The files outside `v2/` belong to the first version.

## Run

From the repository root, with Python 3.14 and the packages in `v2/requirements.txt`:

```
python -I -B v2/run.py &&
python -I -B v2/other_fits.py &&
python -I -B v2/report.py &&
python -I v2/paper/build.py
```

`run.py` writes `results/results.json`. `report.py` makes the tables and the figure. `paper/build.py` fills the numbers into
`paper/template.md` and writes the manuscript and its PDF. `other_fits.py` is described below.

## Data

- `data/daily.csv`: accidents per day in Japan. `late_2024` counts the accidents of 2024 that were in the 2025 file. The age
  groups are `young` (24 or younger), `mid_low` (25 to 44), `mid_high` (45 to 64) and `older` (65 or older) by the first party.
  `log_rain` and `log_snow` are means over prefectures of log(1 + mm) and log(1 + cm), weighted by accidents.
- `data/panel.csv.gz`: accidents, rain and snow per day and prefecture. Rain is missing for 15 prefecture-days.
- `data/prefectures.csv`: police prefecture codes.

`build_data.py` made these files from the seven yearly files `honhyo_2019.csv` to `honhyo_2025.csv` of the
[National Police Agency](https://www.npa.go.jp/publications/statistics/koutsuu/opendata/index_opendata.html), which are free to
download and are not copied here, and from `data/processed/weather_by_prefecture_daily.parquet` and
`data/jp_holidays_2019_2024.csv` of this repository. The weather values are daily values of the Japan Meteorological Agency.

## Fits of the main model of the first version

The first version's main model was a negative binomial model of daily counts in the 47 prefectures. `other_fits.py` corrects it.
Its terms are the 13th of any month, Friday the 13th, prefecture, weekday, each month of each year, holidays, Obon, New Year
(29 December to 3 January), and log rain and snow. The sum of the first two terms gives the ratio of Friday the 13th to other
Fridays. The 15 prefecture-days without rain data (145 accidents) are left out. Standard errors are clustered by prefecture and date.
The other fits add the cloud scores of the first version, which were given to words in weather summaries (missing values set to
the median), or its shorter New Year period.

| Fit | Ratio (95% CI) |
|---|---|
| Corrected model | 1.03 (0.99 to 1.07) |
| Cloud scores added | 1.04 (1.00 to 1.07) |
| New Year as 1 to 3 January only | 1.04 (1.00 to 1.08) |
| Both | 1.05 (1.01 to 1.08) |

The corrected model was also fitted with each other date from the 5th to the 28th in place of the 13th. Four of these 23 dates had
P < 0.05 for their Fridays. Either the intervals are too narrow or some dates differ for other reasons.
The audit of the first version, with the late reports of 2024 estimated, gave 1.05 (1.01 to 1.09) for a fit close to the last one, with the
other covariates of the first version (snow depth, and rain and snow without logarithms).
