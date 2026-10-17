"""Post-hoc diagnostics re-check: Gegenbauer moments at a=0.5 (own recurrence), analytic Hessian (F1s3 grad_hess) on five
a0 states and the 600-cell at a=0.5 and a=0.25; rotation null-space check; design-threshold sensitivity."""
import glob, json, os, sys
import numpy as np
from scipy.special import iv
ROOT = "/home/xavkal/xdev/SocrateAI-Scientific-QuantumFluids/exploration/exciton/three_d"
for d in ("C", "F1", "F1s", "F1s3/dev"): sys.path.insert(0, ROOT + "/" + d)
import run_C as R, run_F1 as F, moments as MO, newton as NW
LD = np.longdouble

def own_moments(X, kmax=16):
    """U_k(cos t) by the Chebyshev-II recurrence in long double."""
    X = X.astype(LD); X = X / np.sqrt((X * X).sum(1, keepdims=True)); G = np.clip(X @ X.T, -1, 1)
    U0 = np.ones_like(G); U1 = 2 * G; out = [U0.sum() / len(X) ** 2, U1.sum() / len(X) ** 2]
    for k in range(2, kmax + 1):
        U2 = 2 * G * U1 - U0; out.append(U2.sum() / len(X) ** 2); U0, U1 = U1, U2
    return np.array(out, dtype=np.float64)

def own_coeffs(a, kmax=16):
    z = 2 * a; return np.array([np.exp(-2 * a) * (2 / z) * (k + 1) * iv(k + 1, z) for k in range(kmax + 1)])

C6 = F.normalise(R.cell600().ravel(), 120)
for a in (0.25, 0.5):
    c = own_coeffs(a); print(f"c_k/c_0 at a={a}: " + " ".join(f"{x:.1e}" for x in c / c[0]))
M600 = own_moments(C6)
print("600-cell M_1..16:", " ".join(f"{m:.1e}" for m in M600[1:]))
recs = sorted(glob.glob(ROOT + "/F1s2/records/N120_s*.json"), key=lambda p: int(p.split("_s")[1].split(".")[0]))
a = 0.5; c = own_coeffs(a); N = 120
designs = {}; perk = []
for p in recs:
    X = F.normalise(np.array(json.load(open(p))["y_a0"]), N); M = own_moments(X)
    Mm = MO.moments(X)  # authors' function
    assert np.abs(M - Mm).max() < 1e-12, np.abs(M - Mm).max()
    dEk = N ** 2 / 2 * c * (M - M600); perk.append(dEk)
    for thr in (1e-9, 1e-10, 1e-8):
        t = max([t for t in range(1, 17) if all(M[1:t + 1] < thr)] + [0]); designs.setdefault(thr, []).append(t)
    if int(p.split("_s")[1].split(".")[0]) < 5:
        print(os.path.basename(p), "M_5..11:", " ".join(f"{m:.1e}" for m in M[5:12]), "| dE_k k=8..11:", " ".join(f"{d:+.1e}" for d in dEk[8:12]), f"| total {dEk.sum():+.2e}")
perk = np.array(perk)
import collections
for thr in designs: print(f"design strength at threshold {thr}: {collections.Counter(designs[thr])}")
M6 = []; M7 = []
for p in recs:
    X = F.normalise(np.array(json.load(open(p))["y_a0"]), N); M = own_moments(X); M6.append(M[6]); M7.append(M[7])
print(f"M_6 over 50: min {min(M6):.1e} median {np.median(M6):.1e} max {max(M6):.1e};  M_7: min {min(M7):.1e} max {max(M7):.1e}")
print("median per-k dE k=6..12:", " ".join(f"{k}:{np.median(perk[:, k]):+.1e}" for k in range(6, 13)), f"| median total {np.median(perk.sum(1)):+.2e}; k=9+10 share of total (median) {np.median((perk[:,9]+perk[:,10])/perk.sum(1)):.2f}")
# F1s a=0.25 states for comparison: M_6 values
f1s = sorted(glob.glob(ROOT + "/F1s/records/N120_a1_s*.json"))[:10]
m6s = [own_moments(F.normalise(np.array(json.load(open(p))["y_a0"]), N))[6] for p in f1s]
print(f"F1s a0=0.25 states (10 of a=1): M_6 min {min(m6s):.1e} max {max(m6s):.1e}")

print("\n=== Hessians ===")
def so4_tangent(X):
    """6 tangent vectors of the SO(4) orbit at X, projected: v = (A x_i)_i for A in a basis of so(4)."""
    vs = []
    for i in range(4):
        for j in range(i + 1, 4):
            A = np.zeros((4, 4)); A[i, j] = 1; A[j, i] = -1
            vs.append((X @ A.T).ravel())
    return np.array(vs)
for name, X, aa in [("600-cell a=0.5", C6, 0.5), ("600-cell a=0.25", C6, 0.25)] + \
        [(os.path.basename(p) + " a=0.5", F.normalise(np.array(json.load(open(p))["y_a0"]), N), 0.5) for p in recs[:5]]:
    g, H, P = NW.grad_hess(X, aa); w, V = np.linalg.eigh(H)
    nneg = (w < -1e-10).sum(); nzero = (np.abs(w) < 1e-10).sum(); pos = w[w > 1e-10]
    line = f"{name:22s} |g| {np.linalg.norm(g):.1e} neg(<-1e-10) {nneg} zero(|w|<1e-10) {nzero} lowest {w.min():+.2e} smallest>1e-10 {pos.min():.2e} max {w.max():.1f}"
    if "600" in name:
        T = so4_tangent(X); T = (P @ T.T).T  # project (already tangent)
        # residual of H on the rotation tangent space, and rank of rotation space
        res = np.linalg.norm(H @ T.T) / np.linalg.norm(T); rk = np.linalg.matrix_rank(T, tol=1e-10)
        # the 126 zero modes: 120 radial (P-kernel) + ? ; check the null space restricted to tangent space
        Z = V[:, np.abs(w) < 1e-10]; Zt = Z - (P @ Z - Z)  # all tangent-null vectors
        # project the rotation tangents onto the zero-eigenspace
        proj = np.linalg.norm(Z @ (Z.T @ T.T)) / np.linalg.norm(T)
        # tangent zero modes: those null vectors orthogonal to radial directions (P z = z)
        tz = (np.linalg.norm(P @ Z - Z, axis=0) < 1e-8).sum()
        # 10 eigenvalues after the zero block
        line += f" | rot rank {rk} |H T|/|T| {res:.1e} rot-in-null {proj:.6f} tangent null modes {tz} | w[126:136] " + " ".join(f"{x:.1e}" for x in np.sort(w)[126:136])
    print(line)
