"""Friday the 13th and injury accidents in Japan, 2019-2024. Reads data/daily.csv and data/panel.csv.gz; writes results/results.json.
Usage (from the repository root): python -I -B v2/run.py"""
import itertools, json
from pathlib import Path
import numpy as np, pandas as pd
from scipy import optimize, stats
from scipy.special import gammaln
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

panel = pd.read_csv(D / "panel.csv.gz", parse_dates=["date"]).merge(day[["date", "holiday", "obon", "newyear", "ym"]], on="date").dropna(subset=["rain"]).reset_index(drop=True)
dow, dom = panel.date.dt.dayofweek.values, panel.date.dt.day.values; y = panel.total.values.astype(float)
base = np.column_stack([np.ones(len(panel)), panel.holiday, panel.obon, panel.newyear, np.log1p(panel.rain), np.log1p(panel.snow), dummies(panel.prefecture), dummies(dow), dummies(panel.ym)]).astype(float)
ids = [(1, panel.prefecture.values), (1, panel.date.values), (-1, np.arange(len(panel)))]
def prefecture_model(d, a):
    """Ratio for Friday the d-th against other Fridays: the sum of the terms for the d-th day and for Friday x d-th."""
    X = np.column_stack([dom == d, (dom == d) & (dow == 4), base]).astype(float); fit = lambda a: irls(X, y, a)
    if a is None:
        def nll(la):
            r = np.exp(-la); mu = fit(1 / r)[1]; return -(gammaln(y + r) - gammaln(r) - gammaln(y + 1) + r * np.log(r / (r + mu)) + y * np.log(mu / (r + mu))).sum()
        a = float(np.exp(optimize.minimize_scalar(nll, bounds=(-6, -2), method="bounded", options={"xatol": 1e-5}).x))
    b, mu = fit(a); V = clustered(X, y, mu, a, ids); return b[0] + b[1], np.sqrt(V[:2, :2].sum()), a
b13, se13, alpha = prefecture_model(13, None)
def z(b, se): return {"ratio": np.exp(b), "ci": [np.exp(b - 1.959964 * se), np.exp(b + 1.959964 * se)], "p": 2 * stats.norm.sf(abs(b / se)), "se_log": se}
others = {d: z(*prefecture_model(d, alpha)[:2]) for d in range(5, 29) if d != 13}
lb = np.array([np.log(v["ratio"]) for v in others.values()])
out["prefecture_model"] = {**z(b13, se13), "alpha": alpha, "rows": len(panel), "other_days": others, "other_days_n": len(others), "other_days_p_below_05": int(sum(v["p"] < 0.05 for v in others.values())),
                           "other_days_as_far_from_1": int((np.abs(lb) >= abs(b13)).sum())}
# Added after the results: the covariates of the first version (its cloud scores, and New Year as 1 to 3 January only), complete counts
cloud = pd.read_parquet(D.parents[1] / "data" / "processed" / "cloud_by_prefecture_daily.parquet").rename(columns={"prefecture_en": "prefecture"}); cloud["date"] = pd.to_datetime(cloud.date)
score = panel[["date", "prefecture"]].merge(cloud, how="left", on=["date", "prefecture"], validate="1:1")["cloud_cover"]; first = base.copy(); first[:, 3] = (panel.date.dt.month == 1) & (dom <= 3)
base = np.column_stack([first, score.fillna(score.median())]); out["prefecture_model_first_covariates"] = z(*prefecture_model(13, None)[:2])
(R / "results.json").write_text(json.dumps(out, indent=1, default=float) + "\n"); print("wrote", R / "results.json")
