"""F1s2 (PREREG.md): the F1 homotopy started at a0 = 0.5 instead of 0.25, with F1s's numerics (mean-subtracted long-double
energy, ftol = 0).  One a0 stage per start (seeds of C's gauss4 kernel, starts 0-49), then three ladders a_k = 0.5 * 2^{k/4}
to a = 1, 2, 4 (rungs 4, 8, 12) from the same a0 state.  Records one JSON per start under records/ (resumable).
Usage: python run_F1s2.py [--seeds 0:50] [--procs 4] [--out records]"""
import argparse
import json
import os
import sys
import time
from multiprocessing import Pool

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "F1s"))
sys.path.insert(0, os.path.join(HERE, "..", "C"))
import run_C as R  # noqa: E402
import run_F1s as S  # noqa: E402  (converge, OPTS_A0, OPTS_RUNG, check_evaluator)

A0 = 0.5
N = 120


def ladder(a_target):
    k_end = int(round(4 * np.log2(a_target / A0)))
    return [A0 * 2 ** (k / 4) for k in range(k_end + 1)]


def job(args):
    s, outdir = args
    path = os.path.join(outdir, f"N{N}_s{s}.json")
    if os.path.exists(path):
        return path
    seed = 1000 * N + s + 100000 * list(R.KERNELS).index("gauss4")
    y0 = np.random.default_rng(seed).normal(size=(N, 4)).ravel()
    t0 = time.time()
    y_a0, a0 = S.converge(y0, N, A0, S.OPTS_A0)
    ends = {}
    for a_target in (1.0, 2.0, 4.0):
        y, rungs = y_a0.copy(), []
        for a in ladder(a_target)[1:]:
            y, r = S.converge(y, N, a, S.OPTS_RUNG)
            rungs.append(dict(a=a, **{k: r[k] for k in ("E", "gmax", "nfev", "min_chord")}, msg=r["runs"][-1]["msg"]))
        ends[str(a_target)] = rungs
    rec = dict(N=N, start=s, seed=seed, a0=a0, ladders=ends, t_s=time.time() - t0, y_a0=y_a0.tolist())
    tmp = path + ".tmp"; json.dump(rec, open(tmp, "w")); os.replace(tmp, path)
    print(f"s={s}: a0 E={a0['E']:.9f} chord={a0['min_chord']:.6f} nfev={a0['nfev']} | ends chord " +
          " ".join(f"a{k}:{v[-1]['min_chord']:.4f}" for k, v in ends.items()) + f" ({rec['t_s']:.0f}s)", flush=True)
    return path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default="0:50"); ap.add_argument("--procs", type=int, default=4)
    ap.add_argument("--out", default=os.path.join(HERE, "records"))
    a = ap.parse_args()
    S.check_evaluator(); print("evaluator check passed", flush=True)
    os.makedirs(a.out, exist_ok=True)
    s0, s1 = map(int, a.seeds.split(":"))
    with Pool(a.procs) as p:
        for _ in p.imap_unordered(job, [(s, a.out) for s in range(s0, s1)]):
            pass


if __name__ == "__main__":
    main()
