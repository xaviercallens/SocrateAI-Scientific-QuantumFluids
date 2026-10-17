"""F1s analysis (PREREG.md): gates F1s-a (a0 basin) and F1s-b (ladder end, F1a criterion), Hessian check of the a0 state of
start 0 per target, comparison with F1.  Writes summary.json and prints a Markdown fragment."""
import glob
import json
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "C"))
sys.path.insert(0, os.path.join(HERE, "..", "F1"))
import run_C as R  # noqa: E402
import run_F1 as F  # noqa: E402

TOL_E, TOL_CHORD, CHORD600, CHORD_BASIN = 1e-8, 1e-6, 2 * np.sin(np.pi / 10), 0.61
C6 = R.cell600()
E600 = {a: R.energy(C6, "g", a) for a in (0.25, 1.0, 2.0, 4.0)}


def hessian_neg(y, N, a, h=1e-4):
    """Count of eigenvalues < -1e-8 of the tangent Hessian on (S^3)^N by central differences (as F1/supp_hessian.py)."""
    y = F.normalise(y, N).ravel()      # DEVIATIONS.md item 1: F.normalise returns (N, 4); the frozen version omitted .ravel()
    n = y.size
    g0 = F.energy_grad(y, N, a)[1]
    H = np.zeros((n, n))
    for i in range(n):
        e = np.zeros(n); e[i] = h
        H[:, i] = (F.energy_grad(F.normalise(y + e, N).ravel(), N, a)[1] - F.energy_grad(F.normalise(y - e, N).ravel(), N, a)[1]) / (2 * h)
    H = 0.5 * (H + H.T)
    X = y.reshape(N, 4)
    # project onto the tangent space of (S^3)^N (remove radial directions)
    P = np.eye(n)
    for k in range(N):
        v = np.zeros(n); v[4 * k:4 * k + 4] = X[k]
        P -= np.outer(v, v)
    w = np.linalg.eigvalsh(P @ H @ P)
    return int((w < -1e-8).sum()), float(w.min()), float(np.abs(g0).max())


def main():
    recs = [json.load(open(p)) for p in sorted(glob.glob(os.path.join(HERE, "records", "N120_a*_s*.json")))]
    f1 = {}
    p = os.path.join(HERE, "..", "F1", "records_N120.jsonl")
    for l in open(p):
        r = json.loads(l); f1[(r["a_target"], r["start"])] = r
    out = {"targets": {}}
    lines = ["| target a | starts | F1s-a: a0 in 600-cell basin (E 1e-8, chord >= 0.61) | a0 under F1's strict criterion (chord 1e-6) | F1s-b: ladder end = 600-cell (F1a criterion) | F1 homotopy hits (same starts) | a0 stop message counts | median nfev a0 |",
             "|---|---|---|---|---|---|---|---|"]
    for a in (1.0, 2.0, 4.0):
        rs = [r for r in recs if abs(r["a_target"] - a) < 1e-12]
        if not rs:
            continue
        basin = sum(abs(r["a0"]["E"] - E600[0.25]) / E600[0.25] <= TOL_E and r["a0"]["min_chord"] >= CHORD_BASIN for r in rs)
        strict = sum(abs(r["a0"]["E"] - E600[0.25]) / E600[0.25] <= TOL_E and abs(r["a0"]["min_chord"] - CHORD600) <= TOL_CHORD for r in rs)
        end = sum(abs(r["rungs"][-1]["E"] - E600[a]) / E600[a] <= TOL_E and abs(r["rungs"][-1]["min_chord"] - CHORD600) <= TOL_CHORD for r in rs)
        f1hits = sum(abs(f1[(a, r["start"])]["homotopy"]["E"] - E600[a]) / E600[a] <= TOL_E
                     and abs(f1[(a, r["start"])]["homotopy"]["min_chord"] - CHORD600) <= TOL_CHORD for r in rs if (a, r["start"]) in f1)
        msgs = {}
        for r in rs:
            m = r["a0"]["runs"][-1]["msg"][:40]; msgs[m] = msgs.get(m, 0) + 1
        med = float(np.median([r["a0"]["nfev"] for r in rs]))
        row = dict(a=a, n=len(rs), F1s_a_basin=basin, a0_strict=strict, F1s_b_end=end, F1_homotopy_hits=f1hits, a0_msgs=msgs,
                   median_nfev_a0=med, gate_a=(basin >= 45) if len(rs) == 50 else None, gate_b=(end >= 45) if len(rs) == 50 else None)
        s0 = [r for r in rs if r["start"] == 0]
        if s0:
            neg, wmin, gmax = hessian_neg(np.array(s0[0]["y_a0"]), 120, 0.25)
            row["hessian_a0_start0"] = dict(neg_eigs=neg, min_eig=wmin, gmax=gmax)
        out["targets"][str(a)] = row
        lines.append(f"| {a:g} | {len(rs)} | {basin} | {strict} | {end} | {f1hits} | {msgs} | {med:.0f} |")
    tot = sum(v["F1s_a_basin"] for v in out["targets"].values()); n = sum(v["n"] for v in out["targets"].values())
    out["F1s_a_total"] = [tot, n]; out["gate_F1s_a"] = (tot >= 135) if n == 150 else None
    out["gate_F1s_b"] = all(v["gate_b"] for v in out["targets"].values()) if n == 150 else None
    json.dump(out, open(os.path.join(HERE, "summary.json"), "w"), indent=1,
              default=lambda o: int(o) if isinstance(o, np.integer) else bool(o))   # DEVIATIONS.md item 2: numpy scalars
    print("\n".join(lines))
    print(f"F1s-a: {tot}/{n} (gate >= 135/150: {out['gate_F1s_a']});  F1s-b: {out['gate_F1s_b']}")
    for a, v in out["targets"].items():
        if "hessian_a0_start0" in v:
            print(f"a={a} start 0 a0 Hessian: {v['hessian_a0_start0']}")


if __name__ == "__main__":
    main()
