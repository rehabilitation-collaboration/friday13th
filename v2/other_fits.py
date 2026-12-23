"""Fits of the main model of the first version after correction: daily counts in 47 prefectures. The third sensitivity analysis of the paper.
Reads data/daily.csv, data/panel.csv.gz and the cloud scores of the first version; writes results/other_fits.json.
Usage (from the repository root): python -I -B v2/other_fits.py"""
import json
from pathlib import Path
import numpy as np, pandas as pd
from scipy import optimize, stats
from scipy.special import gammaln
D = Path(__file__).resolve().parent / "data"; R = D.parent / "results"; day = pd.read_csv(D / "daily.csv", parse_dates=["date"]); day["ym"] = day.date.dt.year * 100 + day.date.dt.month; out = {}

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
cloud = pd.read_parquet(D.parents[1] / "data" / "processed" / "cloud_by_prefecture_daily.parquet").rename(columns={"prefecture_en": "prefecture"}); cloud["date"] = pd.to_datetime(cloud.date)
score = panel[["date", "prefecture"]].merge(cloud, how="left", on=["date", "prefecture"], validate="1:1")["cloud_cover"]; score = score.fillna(score.median()).values
own = base.copy(); short = base.copy(); short[:, 3] = (panel.date.dt.month == 1) & (dom <= 3); out["variants"] = {}
for name, b in (("cloud scores added", np.column_stack([own, score])), ("New Year as 1 to 3 January only", short), ("both", np.column_stack([short, score]))):
    base = b; out["variants"][name] = z(*prefecture_model(13, None)[:2])
every = [out["prefecture_model"], *out["variants"].values()]; out["range"] = [min(v["ratio"] for v in every), max(v["ratio"] for v in every)]; out["intervals_above_1"] = sum(v["ci"][0] > 1 for v in every); out["fits"] = len(every)
(R / "other_fits.json").write_text(json.dumps(out, indent=1, default=float) + "\n")
for n, v in (("corrected model", out["prefecture_model"]), *out["variants"].items()): print("%-34s %.3f (%.3f to %.3f)" % (n, v["ratio"], *v["ci"]))
print("other dates with P < 0.05:", out["prefecture_model"]["other_days_p_below_05"], "of", out["prefecture_model"]["other_days_n"], "| fits", out["fits"], "above 1:", out["intervals_above_1"])
