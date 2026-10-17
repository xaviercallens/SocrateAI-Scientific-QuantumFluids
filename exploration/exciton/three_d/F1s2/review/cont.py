"""Floor-free check at a=0.5: continue a0 states with (a) F1s's own objective (E_sub, ftol=0) and (b) the 600-cell-shifted
long-double objective (floor ~1e-18), L-BFGS-B, and report the descent rate, energy and chord.  Also trust-region Newton."""
import json, os, sys, time
import numpy as np
from scipy.optimize import minimize
ROOT = "/home/xavkal/xdev/SocrateAI-Scientific-QuantumFluids/exploration/exciton/three_d"
for d in ("C", "F1", "F1s", "F1s3/dev"): sys.path.insert(0, ROOT + "/" + d)
import run_C as R, run_F1 as F, run_F1s as S, newton as NW
LD = np.longdouble
a = 0.5; N = 120
C6 = F.normalise(R.cell600().ravel(), N); E0 = NW.energy_ld(C6, a)
mode = sys.argv[1]; s = int(sys.argv[2]); maxit = int(sys.argv[3])
y = np.array(json.load(open(ROOT + f"/F1s2/records/N120_s{s}.json"))["y_a0"]); X = F.normalise(y, N)
print(f"start s={s}: E-E600 {float(NW.energy_ld(X, a) - E0):+.3e} chord {F.min_chord(X):.4f}", flush=True)
t0 = time.time()
if mode == "lbfgs":
    c = S.c_mean(a); fun = lambda yy: S.energy_grad_ld(yy, N, a, c)
    res = minimize(fun, X.ravel(), jac=True, method="L-BFGS-B", options=dict(maxiter=maxit, maxfun=2 * maxit + 100, ftol=0.0, gtol=1e-10, maxcor=30))
    Xe = F.normalise(res.x, N)
    print(f"F1s objective: nit {res.nit} nfev {res.nfev} msg {res.message}; E-E600 {float(NW.energy_ld(Xe, a) - E0):+.3e} chord {F.min_chord(Xe):.4f} gmax {np.abs(F.energy_grad(Xe.ravel(), N, a)[1]).max():.1e} ({time.time()-t0:.0f}s)")
elif mode == "shift":
    hist = []
    def fun(yy):
        Y = yy.reshape(N, 4); Xn = F.normalise(yy, N)
        E = float(NW.energy_ld(Xn, a) - E0); g = F.energy_grad(yy, N, a)[1]; hist.append(E); return E, g
    res = minimize(fun, X.ravel(), jac=True, method="L-BFGS-B", options=dict(maxiter=maxit, maxfun=2 * maxit + 100, ftol=0.0, gtol=1e-10, maxcor=30))
    Xe = F.normalise(res.x, N); h = np.array(hist)
    print(f"shifted objective: nit {res.nit} nfev {res.nfev} msg {res.message}; E-E600 {h[0]:+.3e} -> {float(NW.energy_ld(Xe, a) - E0):+.3e} chord {F.min_chord(Xe):.4f} gmax {np.abs(F.energy_grad(Xe.ravel(), N, a)[1]).max():.1e} ({time.time()-t0:.0f}s)")
    for k in range(0, len(h), max(1, len(h) // 10)): print(f"   nfev {k}: {h[k]:+.3e}")
    g, H, P = NW.grad_hess(Xe, a); w = np.linalg.eigvalsh(H); print(f"   end: neg eigs {(w < -1e-10).sum()} lowest {w.min():+.2e}")
    M = __import__("moments").moments(Xe); print("   M_5..11:", " ".join(f"{m:.1e}" for m in M[5:12]))
elif mode == "newton":
    Xe, E, hist = NW.tr_newton(X, a, E0, maxit=maxit, verbose=True)
    g, H, P = NW.grad_hess(Xe, a); w = np.linalg.eigvalsh(H)
    print(f"newton end: E-E600 {E:+.3e} |g| {np.linalg.norm(g):.2e} chord {F.min_chord(Xe):.4f} neg {(w < -1e-10).sum()} lowest {w.min():+.2e} iters {len(hist)} ({time.time()-t0:.0f}s)")
    M = __import__("moments").moments(Xe); print("   M_5..11:", " ".join(f"{m:.1e}" for m in M[5:12]))
