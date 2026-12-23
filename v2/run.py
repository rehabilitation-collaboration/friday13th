"""Friday the 13th and injury accidents in Japan, 2019-2024. Reads data/daily.csv and data/panel.csv.gz; writes results/results.json.
Usage (from the repository root): python -I -B v2/run.py"""
import itertools, json
from pathlib import Path
import numpy as np, pandas as pd
from scipy import optimize, stats

D = Path(__file__).resolve().parent / "data"; R = D.parent / "results"
day = pd.read_csv(D / "daily.csv", parse_dates=["date"]); day["ym"] = day.date.dt.year * 100 + day.date.dt.month
fri = day[day.date.dt.dayofweek == 4].copy(); fri["is13"] = (fri.date.dt.day == 13).astype(int)
cases = fri[fri.is13 == 1]; months = fri[fri.ym.isin(cases.ym)]
assert len(cases) == 10 and (months.groupby("ym").size() == 4).all()
GROUPS = ["fatal", "injury", "day", "night", "young", "mid_low", "mid_high", "older"]

def interval(b, se, df): return {"ratio": np.exp(b), "ci": [np.exp(b + s * stats.t.ppf(0.975, df) * se) for s in (-1, 1)], "p_t": 2 * stats.t.sf(abs(b / se), df), "se_log": se, "df": df}
def ratio_of_totals(d, col):
    """Conditional Poisson estimate for matched Fridays (log ratio) with a standard error clustered by month."""
    g = [(x.loc[x.is13 == 1, col].sum(), x[col].sum(), len(x)) for _, x in d.groupby("ym") if x.is13.sum() == 1 and len(x) > 1]
    y, n, m = np.array(g, float).T; G = len(g)
    f = lambda b: (y - n * np.exp(b) / (np.exp(b) + m - 1)).sum(); b = optimize.brentq(f, -3, 3)
    p = np.exp(b) / (np.exp(b) + m - 1); se = np.sqrt(((y - n * p) ** 2).sum() * G / (G - 1)) / (n * p * (1 - p)).sum()
    return {**interval(b, se, G - 1), "months": G, "accidents_on_13th": int(y.sum()), "mean_13th": y.mean(), "mean_other": ((n - y) / (m - 1)).mean()}
def shuffled_p(col):
    """Every choice of one Friday in each of the ten months: share with a ratio at least as far from 1 (log scale)."""
    w = np.stack([x.sort_values("date")[col].values for _, x in months.groupby("ym")]).astype(float); total = w.sum()
    s = w[0]
    for r in w[1:]: s = (s[:, None] + r[None, :]).ravel()
    lr = np.abs(np.log(s / ((total - s) / 3))); obs = cases[col].sum(); o = abs(np.log(obs / ((total - obs) / 3)))
    return {"p": float((lr >= o - 1e-9).mean()), "arrangements": len(s)}
out = {"accidents": int(day.total.sum()), "late_2024": int(day.late_2024.sum()), "days": len(day), "fridays": len(fri), "other_fridays_mean": fri[fri.is13 == 0].total.mean()}
out["months"] = [{"date": str(c.date.date()), "count": int(c.total), "others": [int(v) for v in months[(months.ym == c.ym) & (months.is13 == 0)].total],
                  "ratio": c.total / months[(months.ym == c.ym) & (months.is13 == 0)].total.mean(), "obon": int(c.obon), "late": int(c.late_2024)} for c in cases.itertuples()]
out["main"] = {**ratio_of_totals(months, "total"), "shuffled": shuffled_p("total")}
out["as_counted_in_first_version"] = ratio_of_totals(months.assign(total=months.total - months.late_2024), "total")
out["groups"] = {g: {**ratio_of_totals(months, g), "shuffled": shuffled_p(g)} for g in GROUPS}
free = fri[(fri.holiday + fri.obon + fri.newyear) == 0]; out["no_holidays"] = {**ratio_of_totals(free, "total"), "fridays_left_out": len(fri) - len(free)}

def dummies(v): return pd.get_dummies(pd.Categorical(v), drop_first=True, dtype=float).values
def irls(X, y, a=0.0, b=None):
    if b is None: b = np.linalg.lstsq(X, np.log(y + 0.5), rcond=None)[0]
    for _ in range(100):
        e = np.clip(X @ b, -20, 20); mu = np.exp(e); w = mu / (1 + a * mu); new = np.linalg.solve((X * w[:, None]).T @ X, X.T @ (w * (e + (y - mu) / mu)))
        done = np.abs(new - b).max() < 1e-10; b = new
        if done: return b, np.exp(X @ b)
    raise RuntimeError("no convergence")
def clustered(X, y, mu, a, ids):
    B = np.linalg.inv((X * (mu / (1 + a * mu))[:, None]).T @ X); S = X * ((y - mu) / (1 + a * mu))[:, None]; V = 0
    for sign, g in ids:
        c, _ = pd.factorize(g); G = c.max() + 1; M = np.zeros((G, X.shape[1])); np.add.at(M, c, S); V = V + sign * G / (G - 1) * B @ (M.T @ M) @ B
    return V
def adjusted(d):
    """Fridays only: Poisson with a term for every month, holidays, Obon, New Year, rain and snow."""
    X = np.column_stack([np.ones(len(d)), d.is13, d.holiday, d.obon, d.newyear, d.log_rain, d.log_snow, dummies(d.ym)]).astype(float); y = d.total.values.astype(float)
    b, mu = irls(X, y); V = clustered(X, y, mu, 0.0, [(1, d.ym)]); return {**interval(b[1], np.sqrt(V[1, 1]), 9), "fridays": len(d), "coefficients": dict(zip(["holiday", "obon", "newyear", "log_rain", "log_snow"], np.exp(b[2:7]).tolist()))}
out["adjusted"] = adjusted(fri)

(R / "results.json").write_text(json.dumps(out, indent=1, default=float) + "\n"); print("wrote", R / "results.json")
