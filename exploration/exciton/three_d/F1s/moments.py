"""Post-hoc diagnostic (not registered): Gegenbauer-moment decomposition of the a0 = 0.25 states.
On S^3 the chordal Gaussian is e^{-a d^2} = e^{-2a} e^{2a cos t} = e^{-2a} (2/z) sum_k (k+1) I_{k+1}(z) U_k(cos t), z = 2a,
U_k = Chebyshev of the second kind = Gegenbauer C_k^{(1)}.  For N points, M_k = (1/N^2) sum_{i,j} U_k(cos t_ij) >= 0, and
M_k = 0 for 1 <= k <= t iff the configuration is a spherical t-design.  Energy (ordered pairs, i != j, /2):
E = (N^2/2) sum_k c_k M_k - (N/2) e^{0} ... = (N^2/2) sum_k c_k M_k - N/2  (the i = j terms contribute U_k(1) = k+1 each),
with c_k = e^{-2a} (2/z) (k+1) I_{k+1}(z).  So two configurations that are both t-designs differ in energy only through
k > t, where c_k ~ I_{k+1}(2a) decays super-exponentially: at a = 0.25, c_12/c_0 ~ 1e-16.
Usage: python moments.py [records/*.json]  (no args: 600-cell, 24-cell and a random set only)."""
import json
import sys
import os

import numpy as np
from scipy.special import iv, eval_chebyu

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "C"))
sys.path.insert(0, os.path.join(HERE, "..", "F1"))
import run_C as R  # noqa: E402
import run_F1 as F  # noqa: E402

KMAX = 16


def moments(X, kmax=KMAX):
    X = X / np.linalg.norm(X, axis=1, keepdims=True)
    G = np.clip(X @ X.T, -1, 1)
    return np.array([eval_chebyu(k, G).sum() / len(X) ** 2 for k in range(kmax + 1)])


def coeffs(a, kmax=KMAX):
    z = 2 * a
    return np.array([np.exp(-2 * a) * (2 / z) * (k + 1) * iv(k + 1, z) for k in range(kmax + 1)])


def energy_from_moments(M, a, N):
    return N ** 2 / 2 * (coeffs(a, len(M) - 1) * M).sum() - N / 2 * np.exp(0)   # i = j terms: sum_k c_k (k+1) = e^0 = 1 each


def report(name, X, a=0.25):
    N = len(X)
    M = moments(X)
    E_direct = F.energy_grad(X.ravel(), N, a)[0]
    E_mom = energy_from_moments(M, a, N)
    design = max([t for t in range(1, KMAX + 1) if all(M[1:t + 1] < 1e-9)] + [0])
    print(f"{name:28s} N={N} design strength (M_k<1e-9)={design:2d}  E={E_direct:.9f} (moment sum {E_mom:.9f})  "
          f"M_1..{KMAX}: " + " ".join(f"{m:.1e}" for m in M[1:]))
    return M


if __name__ == "__main__":
    c = coeffs(0.25)
    print("c_k/c_0 at a=0.25:", " ".join(f"{x:.1e}" for x in c / c[0]))
    M600 = report("600-cell", R.cell600())
    report("24-cell", R.cell24())
    report("random 120", np.random.default_rng(0).normal(size=(120, 4)))
    for p in sys.argv[1:]:
        r = json.load(open(p))
        X = np.array(r["y_a0"]).reshape(-1, 4)
        M = report(os.path.basename(p) + " a0", X)
        N = len(X)
        dE = N ** 2 / 2 * (c * (M - M600)).sum()
        print(f"    E(a0) - E(600) by moments: {dE:+.3e}; per-k contributions k>=8: " +
              " ".join(f"{N**2/2*c[k]*(M[k]-M600[k]):+.1e}" for k in range(8, KMAX + 1)))
