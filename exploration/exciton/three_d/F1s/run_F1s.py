"""F1s (PREREG.md): supplementary check of F1's a0 = 0.25 stall, prompted by the external review of paper V v3 (rec. 2).

Same problem as F1 (N points on S^3, chordal Gaussian e^{-a d^2}, C's random starts, ladder a_k = 0.25 * 2^{k/4}), with a
different numerical treatment of the energy only:
  * mean-subtracted energy  E_sub = sum_{i<j} (e^{-a d_ij^2} - c_a),  c_a = E[e^{-a d^2}] over independent uniform points on
    S^3 = e^{-2a} I_1(2a) / a  (a constant per a, so the gradient is unchanged and the minimisers are the same);
  * accumulated in numpy long double (80-bit on x86), then cast to float64 for scipy;
  * L-BFGS-B with the relative-reduction test disabled (ftol = 0) and gtol = 1e-10 (as C/F1); caps 100 000 iterations at a0,
    8 000 per rung (F1's cap); on an abnormal line-search termination, up to 3 restarts from the current point.
Records one JSON per (target a, start) under records/ (resumable: existing records are skipped).

Usage: python run_F1s.py [--N 120] [--targets 1,2,4] [--seeds 0:50] [--procs 4] [--out records]
"""
import argparse
import json
import os
import sys
import time
from multiprocessing import Pool

import numpy as np
from scipy.optimize import minimize
from scipy.special import i1

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "C"))
sys.path.insert(0, os.path.join(HERE, "..", "F1"))
import run_C as R  # noqa: E402  (cell600, cell24, KERNELS, seed formula)
import run_F1 as F  # noqa: E402  (double-precision evaluator, ladder)

A0 = 0.25
TARGETS = {1.0: "gauss1", 2.0: "gauss2", 4.0: "gauss4"}
OPTS_A0 = dict(maxiter=100000, maxfun=200000, ftol=0.0, gtol=1e-10, maxcor=30)   # a0 stage: no relative-reduction test
OPTS_RUNG = dict(maxiter=8000, maxfun=16000, ftol=0.0, gtol=1e-10, maxcor=30)    # rungs: F1's caps, ftol = 0
MAX_RESTARTS = 3          # L-BFGS memory resets from the current point after an abnormal line-search termination
LD = np.longdouble


def c_mean(a):
    """E[e^{-a d^2}] for two independent uniform points on S^3: (2/pi) int_0^pi e^{-2a(1-cos t)} sin^2 t dt = e^{-2a} I_1(2a)/a."""
    return float(np.exp(-2 * a) * i1(2 * a) / a)


def energy_grad_ld(y, N, a, c):
    """Mean-subtracted energy and gradient in long double; returns (float E_sub, float64 gradient)."""
    Y = y.reshape(N, 4).astype(LD)
    r = np.sqrt((Y * Y).sum(1, keepdims=True))
    X = Y / r
    d2 = LD(2) - LD(2) * (X @ X.T)
    np.fill_diagonal(d2, LD(1))
    f = np.exp(-LD(a) * d2)
    np.fill_diagonal(f, LD(0))
    fm = f - LD(c)
    np.fill_diagonal(fm, LD(0))
    E = LD(0.5) * fm.sum()
    df = -LD(a) * f
    gX = LD(2) * (df.sum(1, keepdims=True) * X - df @ X)
    gY = (gX - (gX * X).sum(1, keepdims=True) * X) / r
    return float(E), gY.astype(np.float64).ravel()


def check_evaluator(tol=1e-11):
    """E_sub + N(N-1)/2 c == F1's E (relative), gradients equal; at non-gate N and a."""
    rng = np.random.default_rng(777)
    for N in (24, 60):
        for a in (0.25, 0.5, 3.0):
            c = c_mean(a)
            y = rng.normal(size=(N, 4)).ravel()
            E1, g1 = F.energy_grad(y, N, a)
            E2, g2 = energy_grad_ld(y, N, a, c)
            assert abs(E2 + N * (N - 1) / 2 * c - E1) <= tol * abs(E1), (N, a, E2 + N * (N - 1) / 2 * c - E1)
            assert np.abs(g1 - g2).max() <= 1e-10, (N, a, np.abs(g1 - g2).max())


def converge(y0, N, a, opts):
    """L-BFGS-B with ftol = 0; on abnormal termination restart from the current point (memory reset), MAX_RESTARTS times."""
    c = c_mean(a)
    fun = lambda y: energy_grad_ld(y, N, a, c)
    y, runs, nfev = y0, [], 0
    for k in range(MAX_RESTARTS + 1):
        res = minimize(fun, y, jac=True, method="L-BFGS-B", options=opts)
        y, nfev = res.x, nfev + int(res.nfev)
        runs.append(dict(nit=int(res.nit), nfev=int(res.nfev), msg=str(res.message), E_sub=float(res.fun)))
        if "ABNORMAL" not in str(res.message):
            break
    E, g = F.energy_grad(y, N, a)      # report F1's (double) energy for comparability with F1 and C
    return y, dict(E=float(E), E_sub=float(res.fun), gmax=float(np.abs(g).max()), nfev=nfev, runs=runs,
                   min_chord=F.min_chord(F.normalise(y, N).reshape(N, 4)))


def job(args):
    N, a_target, s, outdir = args
    path = os.path.join(outdir, f"N{N}_a{a_target:g}_s{s}.json")
    if os.path.exists(path):
        return path
    kernel = TARGETS[a_target]
    seed = 1000 * N + s + 100000 * list(R.KERNELS).index(kernel)       # C's / F1's start formula
    y0 = np.random.default_rng(seed).normal(size=(N, 4)).ravel()
    t0 = time.time()
    y, a0 = converge(y0, N, A0, OPTS_A0)
    y_a0 = y.tolist()
    rungs = []
    for a in F.ladder(a_target)[1:]:
        y, r = converge(y, N, a, OPTS_RUNG)
        rungs.append(dict(a=a, **{k: r[k] for k in ("E", "gmax", "nfev", "min_chord")}, msg=r["runs"][-1]["msg"]))
    rec = dict(N=N, a_target=a_target, kernel=kernel, start=s, seed=seed, a0=a0, rungs=rungs, t_s=time.time() - t0,
               y_a0=y_a0, y_end=y.tolist())
    tmp = path + ".tmp"
    json.dump(rec, open(tmp, "w"))
    os.replace(tmp, path)
    print(f"a={a_target:g} s={s}: a0 E={a0['E']:.9f} chord={a0['min_chord']:.6f} msg={a0['runs'][-1]['msg'][:28]} "
          f"nfev={a0['nfev']} | end E={rungs[-1]['E']:.9f} chord={rungs[-1]['min_chord']:.6f} ({rec['t_s']:.0f}s)", flush=True)
    return path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--N", type=int, default=120)
    ap.add_argument("--targets", default="1,2,4")
    ap.add_argument("--seeds", default="0:50")
    ap.add_argument("--procs", type=int, default=4)
    ap.add_argument("--out", default=os.path.join(HERE, "records"))
    ap.add_argument("--check", action="store_true", help="only run the evaluator check")
    a = ap.parse_args()
    check_evaluator()
    print("evaluator check passed", flush=True)
    if a.check:
        return
    os.makedirs(a.out, exist_ok=True)
    s0, s1 = map(int, a.seeds.split(":"))
    jobs = [(a.N, float(t), s, a.out) for t in a.targets.split(",") for s in range(s0, s1)]
    with Pool(a.procs) as p:
        for _ in p.imap_unordered(job, jobs):
            pass


if __name__ == "__main__":
    main()
