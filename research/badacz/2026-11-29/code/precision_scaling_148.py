#!/usr/bin/env python3
"""PREREG_148 (BW C05): scaling of STOP A event energy residuals with primary energy.

Usage: python3 -I precision_scaling_148.py <data_root> <out_json>
data_root contains the 8 artifact directories with <primary>_w<0|1>_e<k>.csv files.
No generator is run; only existing CSVs are read.
"""
import csv, glob, hashlib, json, math, os, sys
import numpy as np
from scipy import stats

ROOT, OUT = sys.argv[1], sys.argv[2]
EN = {0: 1e4, 1: 3e4, 2: 1e5, 3: 3e5, 4: 1e6, 5: 2e6}
ARMS = [("up", 0), ("up", 1), ("gluon", 0), ("gluon", 1)]
SPECIES = ["211", "-211", "321", "-321", "130", "2212", "-2212", "2112", "-2112"]
QS = [50, 90, 99]
NBOOT, SEED = 2000, 148

files = sorted(glob.glob(os.path.join(ROOT, "*", "*.csv")))
# fingerprint = sha256 of `sha256sum */*.csv` output run inside data_root (path-sorted lines "hash  dir/file")
lines = "".join(hashlib.sha256(open(f, "rb").read()).hexdigest() + "  " + os.path.relpath(f, ROOT) + "\n" for f in files)
fingerprint = hashlib.sha256(lines.encode()).hexdigest()

cells = {}
for f in files:
    name = os.path.basename(f)[:-4]
    prim, w, e = name.split("_")
    key = (prim, int(w[1]), int(e[1]))
    r, C, rows = [], [], []
    with open(f) as fh:
        for row in csv.DictReader(fh):
            x = float(row["Efinal_over_2E"])
            r.append(abs(x - 1.0))
            sE = sum(float(row["E_" + s]) for s in SPECIES)
            sE2 = sum(float(row["E2_" + s]) for s in SPECIES)
            C.append(sE2 / sE ** 2 if sE > 0 else float("nan"))
            rows.append((int(row["attempt"]), int(row["accepted"]), x))
    cells[key] = dict(r=np.array(r), C=np.array(C), rows=rows, file=os.path.basename(f))

def slope(E, q):
    x, y = np.log10(E), np.log10(q)
    return float(np.polyfit(x, y, 1)[0])

rng = np.random.default_rng(SEED)
out = dict(prereg="IW_BADACZ_STOPA_PRECISION_SCALING_PREREG_148_20261129", data_fingerprint=fingerprint,
           n_files=len(files), cells={}, S1={}, S2={}, S3={}, S4={})

for (prim, w, e), c in sorted(cells.items()):
    r = c["r"]
    out["cells"][f"{prim}_w{w}_e{e}"] = dict(E=EN[e], n=int(r.size), n_zero=int((r == 0).sum()),
        q50=float(np.percentile(r, 50)), q90=float(np.percentile(r, 90)), q99=float(np.percentile(r, 99)),
        max=float(r.max()), n_gt_1e6=int((r > 1e-6).sum()))

def label(b, lo, hi):
    if 1.6 <= b <= 2.4 and lo >= 1.2 and hi <= 3.0:
        return "SUPPORT"
    if (b <= 1.2 or b >= 3.0) and (hi < 1.6 or lo > 2.4):
        return "FAIL"
    return "HOLD"

for prim, w in ARMS:
    arm = f"{prim}_w{w}"
    res = {}
    for qq in [90, 99]:
        E = np.array([EN[k] for k in (3, 4, 5)])
        q = np.array([np.percentile(cells[(prim, w, k)]["r"], qq) for k in (3, 4, 5)])
        b = slope(E, q)
        boots = np.empty(NBOOT)
        for i in range(NBOOT):
            qb = [np.percentile(rng.choice(cells[(prim, w, k)]["r"], size=cells[(prim, w, k)]["r"].size, replace=True), qq) for k in (3, 4, 5)]
            boots[i] = slope(E, np.array(qb))
        lo, hi = float(np.percentile(boots, 2.5)), float(np.percentile(boots, 97.5))
        res[f"q{qq}"] = dict(b=b, ci95=[lo, hi], label=label(b, lo, hi))
    out["S1"][arm] = res

def verdict(S1):
    lab = {arm: (v["q90"]["label"], v["q99"]["label"]) for arm, v in S1.items()}
    nsup = sum(1 for a in lab.values() if a == ("SUPPORT", "SUPPORT"))
    nfail = sum(1 for a in lab.values() if a == ("FAIL", "FAIL"))
    return "SUPPORT" if nsup >= 3 else ("FAIL" if nfail >= 3 else "HOLD")
out["S1_verdict"] = verdict(out["S1"])

for prim, w in ARMS:
    arm = f"{prim}_w{w}"
    E = np.array([EN[k] for k in range(6)])
    d = {}
    for qq in QS:
        q = np.array([np.percentile(cells[(prim, w, k)]["r"], qq) for k in range(6)])
        d[f"q{qq}_full_slope"] = slope(E, q) if np.all(q > 0) else None
        d[f"q{qq}_segment_slopes"] = [slope(E[k:k+2], q[k:k+2]) if q[k] > 0 and q[k+1] > 0 else None for k in range(5)]
    out["S2"][arm] = d

npos = 0
for prim, w in ARMS:
    for k in (3, 4, 5):
        c = cells[(prim, w, k)]
        m = np.isfinite(c["C"])
        rho, p = stats.spearmanr(c["r"][m], c["C"][m])
        ok = bool(rho > 0 and p < 0.01)
        npos += ok
        out["S3"][f"{prim}_w{w}_e{k}"] = dict(rho=float(rho), p=float(p), positive_sig=ok)
out["S3_n_positive_sig_of_12"] = int(npos)
out["S3_consistent"] = bool(npos >= 9)

c = cells[("gluon", 1, 0)]
i = int(np.argmax(c["r"]))
out["S4"] = dict(cell="gluon_w1_e0", row_attempt=c["rows"][i][0], row_accepted=c["rows"][i][1],
                 Efinal_over_2E=c["rows"][i][2], r=float(c["r"][i]),
                 second_largest_r=float(np.sort(c["r"])[-2]), cell_q99=float(np.percentile(c["r"], 99)))

json.dump(out, open(OUT, "w"), indent=1)
print(json.dumps({k: out[k] for k in ["data_fingerprint", "n_files", "S1_verdict", "S3_n_positive_sig_of_12"]}, indent=1))
for arm, v in out["S1"].items():
    print(arm, {q: (round(x["b"], 3), [round(y, 3) for y in x["ci95"]], x["label"]) for q, x in v.items()})
