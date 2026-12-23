# v2: analysis of the replacement version

The first posted version is retracted (see the notice at the top of the repository README). This folder holds the data and
analysis of the version that replaces it. The files outside `v2/` belong to the first version.

## Run

From the repository root, with Python 3.14 and the packages in `v2/requirements.txt`:

```
python -I -B v2/run.py &&
python -I -B v2/report.py &&
python -I v2/paper/build.py
```

`run.py` writes `results/results.json`. `report.py` makes the table and the figure. `paper/build.py` fills the numbers into
`paper/template.md` and writes the manuscript and its PDF. `run.py` also reads the cloud scores of the first version
(`data/processed/cloud_by_prefecture_daily.parquet`) for the one fit with its covariates.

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

## Results not used in the paper

The audit of the first version ran the prefecture model with the late reports of 2024 estimated from earlier years. With the
covariates of the first version and a term for each month of each year, it gave 1.05 (1.01 to 1.09) for Friday the 13th against
other Fridays.
