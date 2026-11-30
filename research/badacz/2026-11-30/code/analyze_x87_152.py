#!/usr/bin/env python3
"""PREREG_152 decision: BASE (PREREG_150 CSVs) vs X87 residual quantiles, bootstrap CIs, ANOMALY flag vs PATCH_B.
Usage: python3 -I analyze_x87_152.py <dir_150> <dir_152> <out_json>"""
import csv, json, os, sys
import numpy as np

D150, D152, JS = sys.argv[1], sys.argv[2], sys.argv[3]
CELLS = ["up_w0_e4", "up_w0_e5", "gluon_w0_e4", "gluon_w0_e5"]
rng = np.random.default_rng(152)
NB = 2000

def load(path):
    with open(path) as f:
        return np.array([abs(float(r["Efinal_over_2E"]) - 1.0) for r in csv.DictReader(f)])

def summ(a):
    return dict(n=int(a.size), q50=float(np.percentile(a, 50)), q90=float(np.percentile(a, 90)),
                q99=float(np.percentile(a, 99)), max=float(a.max()), n_gt_1e6=int((a > 1e-6).sum()))

res = dict(prereg="IW_BADACZ_STOPA_PRECISION_X87_PREREG_152_20261130", cells={})
n_dom = n_not = n_anom = n_sane = 0
for tag in CELLS:
    base = load(os.path.join(D150, f"base_{tag}.csv"))
    patch = load(os.path.join(D150, f"patch_{tag}.csv"))
    x87 = load(os.path.join(D152, f"x87_{tag}.csv"))
    d = dict(base=summ(base), patch_b=summ(patch), x87=summ(x87))
    d["sane"] = bool(x87.size == 2000)
    n_sane += d["sane"]
    R, CI = {}, {}
    for p, k in ((50, "q50"), (90, "q90")):
        R[k] = d["base"][k] / d["x87"][k] if d["x87"][k] > 0 else float("inf")
        bb = np.percentile(base[rng.integers(0, base.size, (NB, base.size))], p, axis=1)
        bx = np.percentile(x87[rng.integers(0, x87.size, (NB, x87.size))], p, axis=1)
        rr = bb / np.where(bx > 0, bx, np.nan)
        CI[k] = [float(np.nanpercentile(rr, 2.5)), float(np.nanpercentile(rr, 97.5))]
    d["R"], d["R_CI95"] = R, CI
    d["R_patch_b"] = {k: d["base"][k] / d["patch_b"][k] for k in ("q50", "q90")}
    d["dom_cell"] = bool(R["q50"] >= 10 and R["q90"] >= 10)
    d["not_cell"] = bool(R["q50"] < 2 and R["q90"] < 2)
    d["ci_straddles_threshold"] = bool(any(lo < t <= hi for k in CI for (lo, hi) in [CI[k]] for t in (2, 10)))
    d["anomaly_cell"] = bool(all(R[k] < 0.7 * d["R_patch_b"][k] for k in ("q50", "q90")))
    n_dom += d["dom_cell"]; n_not += d["not_cell"]; n_anom += d["anomaly_cell"]
    res["cells"][tag] = d
if n_sane < 4:
    res["verdict"] = "BUILD_OR_RUN_FAIL"
else:
    res["verdict"] = ("INTERMEDIATE_CANCELLATION_DOMINANT" if n_dom >= 3 else
                      "NOT_INTERMEDIATE_CANCELLATION" if n_not >= 3 else "PARTIAL")
res["anomaly_vs_patch_b"] = bool(n_anom >= 3)
json.dump(res, open(JS, "w"), indent=1)
print(res["verdict"], "ANOMALY" if res["anomaly_vs_patch_b"] else "")
for tag, d in res["cells"].items():
    print(tag, "base q50 %.3g q90 %.3g | x87 q50 %.3g q90 %.3g | R %.3g [%.3g,%.3g] %.3g [%.3g,%.3g] | R_PB %.3g %.3g | >1e-6 %d->%d | max %.3g->%.3g"
          % (d["base"]["q50"], d["base"]["q90"], d["x87"]["q50"], d["x87"]["q90"], d["R"]["q50"], *d["R_CI95"]["q50"],
             d["R"]["q90"], *d["R_CI95"]["q90"], d["R_patch_b"]["q50"], d["R_patch_b"]["q90"],
             d["base"]["n_gt_1e6"], d["x87"]["n_gt_1e6"], d["base"]["max"], d["x87"]["max"]))
