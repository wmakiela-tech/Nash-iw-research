#!/usr/bin/env python3
"""PREREG_148 S5: order-of-magnitude demonstration of binary64 error in PYTHIA-style boosts.

Ports Vec4::bst(const Vec4&) from PYTHIA 8.318 src/Basics.cc (gamma = 1/sqrt(1 - beta^2),
beta = p/E) to Python floats (IEEE binary64) and compares with mpmath at 50 digits.
Not a reproduction of the generator. Usage: python3 -I boost_precision_demo_148.py <out_json>
"""
import json, math, random, sys
import mpmath as mp

mp.mp.dps = 50
OUT = sys.argv[1]
random.seed(1480)
GAMMAS = [1e2, 1e3, 1e4, 1e5, 4e5, 1e6]
N = 2000
M_SYS, K_ABS, M_D = 1.0, 0.3, 0.13957  # subsystem mass, daughter |k| and mass (GeV)

def bst_float(v, P):  # exact port of Vec4::bst(const Vec4& pIn), binary64
    tt, xx, yy, zz = v
    Pt, Px, Py, Pz = P
    bx, by, bz = Px / Pt, Py / Pt, Pz / Pt
    b2 = bx * bx + by * by + bz * bz
    if b2 >= 1.0:
        return None
    g = 1.0 / math.sqrt(1.0 - b2)
    p1 = bx * xx + by * yy + bz * zz
    p2 = g * (g * p1 / (1.0 + g) + tt)
    return (g * (tt + p1), xx + p2 * bx, yy + p2 * by, zz + p2 * bz)

def bst_mp(v, P):
    tt, xx, yy, zz = [mp.mpf(a) for a in v]
    Pt, Px, Py, Pz = [mp.mpf(a) for a in P]
    bx, by, bz = Px / Pt, Py / Pt, Pz / Pt
    g = 1 / mp.sqrt(1 - (bx * bx + by * by + bz * bz))
    p1 = bx * xx + by * yy + bz * zz
    p2 = g * (g * p1 / (1 + g) + tt)
    return (g * (tt + p1), xx + p2 * bx, yy + p2 * by, zz + p2 * bz)

def unit():
    z = 2 * random.random() - 1
    ph = 2 * math.pi * random.random()
    s = math.sqrt(1 - z * z)
    return (s * math.cos(ph), s * math.sin(ph), z)

res = {}
for G in GAMMAS:
    errA, errB = [], []
    for _ in range(N):
        n = unit()
        Pmp_t = mp.mpf(G) * M_SYS
        Pmp_p = mp.sqrt(Pmp_t ** 2 - M_SYS ** 2)
        Pmp = (Pmp_t, Pmp_p * n[0], Pmp_p * n[1], Pmp_p * n[2])  # intended exact subsystem
        Pd = tuple(float(a) for a in Pmp)  # what a binary64 record holds
        u = unit()
        Ek = math.sqrt(K_ABS ** 2 + M_D ** 2)
        k = (Ek, K_ABS * u[0], K_ABS * u[1], K_ABS * u[2])
        out = bst_float(k, Pd)
        if out is None:
            continue
        exA = bst_mp(k, Pd)   # same rounded inputs: isolates boost arithmetic
        exB = bst_mp(k, Pmp)  # intended exact subsystem: arithmetic + input representation
        errA.append(float(abs(mp.mpf(out[0]) - exA[0]) / exA[0]))
        errB.append(float(abs(mp.mpf(out[0]) - exB[0]) / exB[0]))
    def q(a, p):
        a = sorted(a); return a[min(len(a) - 1, int(p / 100 * len(a)))]
    res[str(G)] = dict(n=len(errA), A_q50=q(errA, 50), A_q90=q(errA, 90), B_q50=q(errB, 50), B_q90=q(errB, 90),
                       eps_gamma2=2.220446049250313e-16 * G * G)

def slope(key):
    xs = [math.log10(float(g)) for g in res if res[g][key] > 0]
    ys = [math.log10(res[g][key]) for g in res if res[g][key] > 0]
    n = len(xs); mx, my = sum(xs) / n, sum(ys) / n
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)

out = dict(source="PYTHIA 8.318 src/Basics.cc Vec4::bst(const Vec4&) port", results=res,
           slope_A_q50=slope("A_q50"), slope_B_q50=slope("B_q50"))
json.dump(out, open(OUT, "w"), indent=1)
for g, v in res.items():
    print(g, {k: ("%.2e" % x if isinstance(x, float) else x) for k, x in v.items()})
print("slope A_q50 %.3f  slope B_q50 %.3f" % (out["slope_A_q50"], out["slope_B_q50"]))
