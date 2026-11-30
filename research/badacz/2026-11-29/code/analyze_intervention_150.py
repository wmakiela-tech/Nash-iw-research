#!/usr/bin/env python3
"""PREREG_150 decision: BASE vs PATCH_B residual quantiles, and build control vs wheel CSVs.
Usage: python3 -I analyze_intervention_150.py <out_dir_150> <wheel_data_root> <out_json>"""
import csv, glob, json, os, sys
import numpy as np

OUT, WHEEL, JS = sys.argv[1], sys.argv[2], sys.argv[3]
CELLS = [("up", 0, 4), ("up", 0, 5), ("gluon", 0, 4), ("gluon", 0, 5)]

def load(path):
    with open(path) as f:
        return np.array([abs(float(r["Efinal_over_2E"]) - 1.0) for r in csv.DictReader(f)])

res = dict(prereg="IW_BADACZ_STOPA_PRECISION_INTERVENTION_PREREG_150_20261129", cells={})
n_build_ok = n_support = n_notdom = 0
for prim, w, e in CELLS:
    tag = f"{prim}_w{w}_e{e}"
    base = load(os.path.join(OUT, f"base_{tag}.csv"))
    patch = load(os.path.join(OUT, f"patch_{tag}.csv"))
    wheel = load(glob.glob(os.path.join(WHEEL, "*", f"{tag}.csv"))[0])
    q = lambda a, p: float(np.percentile(a, p))
    d = dict(n_base=int(base.size), n_patch=int(patch.size), n_wheel=int(wheel.size))
    for name, a in (("base", base), ("patch", patch), ("wheel", wheel)):
        d[name] = dict(q50=q(a, 50), q90=q(a, 90), q99=q(a, 99), max=float(a.max()), n_gt_1e6=int((a > 1e-6).sum()),
                       n_zero=int((a == 0).sum()))
    dlog = [abs(np.log10(d["base"][k] / d["wheel"][k])) for k in ("q50", "q90")]
    d["build_control_dlog10"] = dlog
    d["build_control_pass"] = bool(max(dlog) <= 0.18)
    n_build_ok += d["build_control_pass"]
    R = {k: (d["base"][k] / d["patch"][k] if d["patch"][k] > 0 else float("inf")) for k in ("q50", "q90")}
    d["R"] = R
    d["support_cell"] = bool(R["q50"] >= 10 and R["q90"] >= 10)
    d["notdom_cell"] = bool(R["q50"] < 2 and R["q90"] < 2)
    n_support += d["support_cell"]; n_notdom += d["notdom_cell"]
    res["cells"][tag] = d
res["build_control"] = "PASS" if n_build_ok >= 3 else "DISCREPANT"
res["verdict"] = "SUPPORT_BOOST_DOMINANT" if n_support >= 3 else ("BOOST_NOT_DOMINANT" if n_notdom >= 3 else "PARTIAL")
json.dump(res, open(JS, "w"), indent=1)
print(res["build_control"], res["verdict"])
for tag, d in res["cells"].items():
    print(tag, "base q50 %.3g q90 %.3g | patch q50 %.3g q90 %.3g | wheel q50 %.3g q90 %.3g | R %.3g %.3g | >1e-6 base %d patch %d"
          % (d["base"]["q50"], d["base"]["q90"], d["patch"]["q50"], d["patch"]["q90"], d["wheel"]["q50"], d["wheel"]["q90"],
             d["R"]["q50"], d["R"]["q90"], d["base"]["n_gt_1e6"], d["patch"]["n_gt_1e6"]))
