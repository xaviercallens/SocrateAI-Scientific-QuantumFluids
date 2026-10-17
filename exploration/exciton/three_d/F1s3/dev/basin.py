"""Development (NOT registered): basin of the 600-cell at a = 0.25 under trust-region Newton (newton.py). Perturb the 600-cell
by Gaussian noise of rms sigma per coordinate, normalise, run 500 Newton iterations; report E - E600, chord, gradient."""
import sys, json, numpy as np
sys.path.insert(0, ".")
import newton as NW
from newton import F, R, energy_ld, tr_newton, grad_hess
N, a = 120, 0.25
C6 = F.normalise(R.cell600().ravel(), N); E0 = energy_ld(C6, a)
out = []
for sigma in (0.01, 0.03, 0.1, 0.2, 0.3):
    rng = np.random.default_rng(int(sigma * 1000))
    X = F.normalise((C6 + sigma * rng.normal(size=C6.shape)).ravel(), N)
    e_start, c_start = float(energy_ld(X, a) - E0), F.min_chord(X)
    X, E, hist = tr_newton(X, a, E0, maxit=500, verbose=False)
    g = grad_hess(X, a)[0]
    print(f"sigma {sigma}: start E-E600 {e_start:+.3e} chord {c_start:.3f} -> end E-E600 {E:+.3e} |g| {np.linalg.norm(g):.1e} chord {F.min_chord(X):.4f} iters {len(hist)}", flush=True)
    out.append(dict(sigma=sigma, e_start=e_start, c_start=c_start, e_end=E, chord=F.min_chord(X), iters=len(hist)))
json.dump(out, open("basin.json", "w"), indent=1)
