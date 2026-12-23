"""Daily counts of police-recorded injury accidents, 2019-2024, from the seven yearly NPA files.
Usage: python -I -B build_data.py <folder with 2019/honhyo_2019.csv ... 2025/honhyo_2025.csv> <weather_by_prefecture_daily.parquet> <holidays.csv> <out folder>"""
import sys
from pathlib import Path
import numpy as np, pandas as pd
raw, weather, holidays, out = map(Path, sys.argv[1:5])
SHORT = {"資料区分": "kind", "都道府県コード": "pref", "警察署等コード": "station", "本票番号": "no", "事故内容": "severity", "昼夜": "daynight", "年齢（当事者A）": "age",
         "祝日(発生年月日)": "holiday_code", "発生日時年": "y", "発生日時月": "m", "発生日時日": "d"}
AGE = {1: "young", 25: "mid_low", 35: "mid_low", 45: "mid_high", 55: "mid_high", 65: "older", 75: "older"}
parts = []
for year in range(2019, 2026):
    d = pd.read_csv(raw / str(year) / f"honhyo_{year}.csv", encoding="cp932", dtype=str, keep_default_na=False)
    d.columns = [c.replace("　", "").strip() for c in d.columns]
    d = d.rename(columns=SHORT)[list(SHORT.values())].astype(int); d["file"] = year; parts.append(d)
a = pd.concat(parts, ignore_index=True)
assert not a.duplicated(["file", "pref", "station", "no"]).any()
a["date"] = pd.to_datetime(dict(year=a.y, month=a.m, day=a.d)); read = len(a)
a = a[a.y.between(2019, 2024)]
assert set(a.severity) == {1, 2} and set(a.daynight) <= {11, 12, 13, 21, 22, 23} and set(a.age) <= set(AGE) | {0}
days = pd.date_range("2019-01-01", "2024-12-31"); c = pd.DataFrame(index=days)
c["total"] = a.groupby("date").size(); c["late_2024"] = a[(a.y == 2024) & (a.file == 2025)].groupby("date").size()
groups = {"fatal": a.severity == 1, "injury": a.severity == 2, "day": a.daynight < 20, "night": a.daynight > 20}
groups |= {g: a.age.map(AGE) == g for g in ("young", "mid_low", "mid_high", "older")}
for g, keep in groups.items(): c[g] = a[keep].groupby("date").size()
c = c.fillna(0).astype(int)
flagged = set(a[a.holiday_code == 1].date); listed = set(pd.to_datetime(pd.read_csv(holidays).date)) & set(days)
print("holidays in one source only:", sorted(str(x.date()) for x in flagged ^ listed))
c["holiday"] = [int(x in listed) for x in days]
c["obon"] = [int(x.month == 8 and 13 <= x.day <= 16) for x in days]
c["newyear"] = [int((x.month, x.day) in {(12, 29), (12, 30), (12, 31), (1, 1), (1, 2), (1, 3)}) for x in days]
w = pd.read_parquet(weather); order = pd.read_csv(out / "prefectures.csv")
name = dict(zip(order.code, order.prefecture)); a["prefecture"] = a.pref.map(name); assert a.prefecture.notna().all()
panel = a.groupby(["date", "prefecture"]).size().reindex(pd.MultiIndex.from_product([days, sorted(set(name.values()))], names=["date", "prefecture"]), fill_value=0).rename("total").reset_index()
panel = panel.merge(w.rename(columns={"prefecture_en": "prefecture", "precipitation_mm": "rain", "snowfall_cm": "snow"})[["date", "prefecture", "rain", "snow"]], how="left", on=["date", "prefecture"], validate="1:1")
panel["weight"] = panel.groupby("prefecture").total.transform("sum")
for v in ("rain", "snow"):
    ok = panel[panel[v].notna()]; lv = np.log1p(ok[v]) * ok.weight
    c["log_" + v] = (lv.groupby(ok.date).sum() / ok.weight.groupby(ok.date).sum()).round(6)
c.rename_axis("date").to_csv(out / "daily.csv"); panel.drop(columns="weight").to_csv(out / "panel.csv.gz", index=False, compression={"method": "gzip", "mtime": 0})
print("records read", read, "| used", len(a), "| 2024 accidents in the 2025 file", int(c.late_2024.sum()), "| missing rain, snow", int(panel.rain.isna().sum()), int(panel.snow.isna().sum()), "| age of party A unknown", int((a.age == 0).sum()))
