"""Re-run C's gauss0.5 N=120 minimisation (run_C.minimise, same seed formula, same settings) for a few starts and record
the coordinates: were C's energy-hits the 600-cell? (C stored no coordinates.)"""
import json, sys, time, os
import numpy as np
from scipy.optimize import minimize
from multiprocessing import Pool
ROOT = "/home/xavkal/xdev/SocrateAI-Scientific-QuantumFluids/exploration/exciton/three_d"
sys.path.insert(0, ROOT + "/C"); sys.path.insert(0, ROOT + "/F1")
import run_C as R
import run_F1 as F
OUT = os.path.dirname(os.path.abspath(__file__))

def job(s):
    N = 120; kernel = "gauss0.5"; kind, p = R.KERNELS[kernel]
    seed = 1000 * N + s + 100000 * list(R.KERNELS).index(kernel)
    rng = np.random.default_rng(seed); y0 = rng.normal(size=(N, 4)).ravel()
    t0 = time.time()
    res = minimize(R.energy_grad, y0, args=(N, kind, p), jac=True, method="L-BFGS-B",
                   options=dict(maxiter=8000, maxfun=16000, ftol=1e-17, gtol=1e-10, maxcor=30))
    E, g = R.energy_grad(res.x, N, kind, p)
    X = F.normalise(res.x, N)
    out = dict(start=s, seed=seed, E=float(E), gmax=float(np.abs(g).max()), nit=int(res.nit), msg=str(res.message),
               min_chord=F.min_chord(X), t=time.time() - t0, X=X.tolist())
    json.dump(out, open(os.path.join(OUT, f"c05_s{s}.json"), "w"))
    print(json.dumps({k: v for k, v in out.items() if k != "X"}), flush=True)
    return s

if __name__ == "__main__":
    seeds = [int(x) for x in sys.argv[1].split(",")]
    with Pool(min(4, len(seeds))) as pool:
        list(pool.imap_unordered(job, seeds))
