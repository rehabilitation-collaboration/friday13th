"""Tables and figure of the paper from results/results.json. Usage (from the repository root): python -I -B v2/report.py"""
import datetime as dt, json
from pathlib import Path
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
R = Path(__file__).resolve().parent / "results"; D = json.loads((R / "results.json").read_text())
def table(name, head, rows): (R / name).write_text("\n".join("| " + " | ".join(r) + " |" for r in [head, ["---"] * len(head)] + rows) + "\n")
def ci(r): return "%.2f (%.2f to %.2f)" % (r["ratio"], *r["ci"])
def long(d): x = dt.date.fromisoformat(d); return "%d %s" % (x.day, x.strftime("%B %Y"))
LABEL = {"fatal": "Fatal accidents", "injury": "Non-fatal injury accidents", "day": "Daytime", "night": "Night-time", "young": "First party aged 24 or younger", "mid_low": "First party aged 25 to 44",
         "mid_high": "First party aged 45 to 64", "older": "First party aged 65 or older"}
table("table1.md", ["Accidents", "Total on the ten Friday the 13ths", "Mean per Friday the 13th", "Mean per other Friday, same months", "Ratio (95% CI)"],
      [[n, format(r["accidents_on_13th"], ","), "%.1f" % r["mean_13th"], "%.1f" % r["mean_other"], ci(r)] for n, r in [("All", D["main"])] + [(LABEL[g], D["groups"][g]) for g in LABEL]])
plt.rcParams.update({"font.size": 9, "axes.spines.top": False, "axes.spines.right": False}); fig, ax = plt.subplots(figsize=(6.4, 3.4))
for i, m in enumerate(D["months"]):
    ax.plot(m["others"], [i] * 3, "o", mfc="white", mec="0.45", ms=6, label=None if i else "Other Fridays of the month"); ax.plot(m["count"], i, "D", color="#c0502d", ms=6, label=None if i else "Friday the 13th")
ax.set_yticks(range(10), [long(m["date"]) for m in D["months"]]); ax.invert_yaxis(); ax.set_xlim(600, 1500); ax.set_xlabel("Injury accidents per day")
ax.legend(frameon=False, ncol=2, loc="upper center", bbox_to_anchor=(0.5, 1.13)); fig.tight_layout(); fig.savefig(R / "figure1.png", dpi=200)
