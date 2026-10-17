"""Development (NOT registered): can a second-order method converge the a = 0.25 Gaussian energy on (S^3)^N to gtol, and is
the converged state the 600-cell?  Prompted by the F1s results review (docs/designs/EXCITON_FLUID_VERIFIER_NOTES_F1s_results.md,
B-2: the question is open; a floor-free objective to gtol or a second-order method is needed).

Objective: E(X) = sum_{i<j} g(s_ij), g(s) = exp(-a(2 - 2s)), s_ij = x_i . x_j, X on (S^3)^N.  Reported energy is the
long-double E_sub shifted by the 600-cell's value (floor ~1e-18 absolute).  Riemannian gradient and Hessian on the product
of spheres (analytic, double):
  grad_i = P_i sum_{j != i} g'(s_ij) x_j,          P_i = I - x_i x_i^T
  Hess[i, j] = P_i (g'(s_ij) I + g''(s_ij) x_j x_i^T) P_j   (i != j)
  Hess[i, i] = P_i (sum_{j != i} g''(s_ij) x_j x_j^T) P_i - (x_i . sum_{j != i} g'(s_ij) x_j) P_i
Trust-region Newton in the 4N-dimensional ambient space restricted to the tangent space (exact subproblem by
eigendecomposition of the projected Hessian), retraction by row normalisation.
Usage: python newton.py --N 120 --seed 60 --a 0.25 [--maxit 500] [--from-record path]
"""
import argparse, json, os, sys, time
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "C")); sys.path.insert(0, os.path.join(HERE, "..", "..", "F1")); sys.path.insert(0, os.path.join(HERE, "..", "..", "F1s"))
import run_C as R      # noqa: E402
import run_F1 as F     # noqa: E402
import run_F1s as S    # noqa: E402
LD = np.longdouble


def energy_ld(X, a):
    Xl = X.astype(LD); Xl = Xl / np.sqrt((Xl * Xl).sum(1, keepdims=True)); G = Xl @ Xl.T; d2 = LD(2) - LD(2) * G; np.fill_diagonal(d2, LD(1))
    f = np.exp(-LD(a) * d2); np.fill_diagonal(f, LD(0)); return LD(0.5) * f.sum()


def grad_hess(X, a):
    N = len(X); G = X @ X.T; s = G
    g1 = 2 * a * np.exp(-a * (2 - 2 * s)); g2 = 2 * a * g1          # g'(s), g''(s)
    np.fill_diagonal(g1, 0.0); np.fill_diagonal(g2, 0.0)
    E_grad = g1 @ X                                                   # ambient gradient, (N,4)
    rad = (E_grad * X).sum(1)                                         # x_i . grad_i
    grad = E_grad - rad[:, None] * X
    H = np.zeros((N, 4, N, 4))
    I4 = np.eye(4)
    for i in range(N):
        H[i, :, :, :] = (g1[i][:, None, None] * I4[None] + g2[i][:, None, None] * X[:, :, None] * X[i][None, None, :]).transpose(1, 0, 2)
        # block (i, j): g1 I + g2 x_j x_i^T  -> indices [i, :, j, :] = g1_ij I + g2_ij x_j (col) x_i (row)
        H[i, :, i, :] = (g2[i][:, None, None] * X[:, :, None] * X[:, None, :]).sum(0) - rad[i] * I4
    H = H.reshape(4 * N, 4 * N)
    # project: P H P with P = blockdiag(I - x_i x_i^T)
    P = np.eye(4 * N)
    for i in range(N):
        P[4 * i:4 * i + 4, 4 * i:4 * i + 4] -= np.outer(X[i], X[i])
    return grad.ravel(), P @ H @ P, P


def check_hessian(N=24, a=0.25, h=1e-5):
    X = F.normalise(np.random.default_rng(3).normal(size=(N, 4)).ravel(), N)
    g, H, P = grad_hess(X, a)
    rng = np.random.default_rng(4); v = P @ rng.normal(size=4 * N); v /= np.linalg.norm(v)
    def gr(Y):
        return grad_hess(F.normalise(Y.ravel(), N), a)[0]
    fd = (gr(X.ravel() + h * v) - gr(X.ravel() - h * v)) / (2 * h)
    # the FD of the Riemannian gradient along a tangent direction equals P (H v) up to a connection term of order |v|^2;
    # compare projected
    err = np.linalg.norm(P @ fd - H @ v) / np.linalg.norm(H @ v)
    # gradient check against F1's gradient (ambient, then projected): F.energy_grad returns the tangent gradient of y -> E(y/|y|)
    g2 = F.energy_grad(X.ravel(), N, a)[1]
    return err, np.abs(g - g2).max()


def tr_newton(X, a, E0, maxit=500, gtol=1e-11, delta=0.1, verbose=True):
    N = len(X); E = float(energy_ld(X, a) - E0); hist = []
    for it in range(maxit):
        g, H, P = grad_hess(X, a)
        gn = np.linalg.norm(g)
        if gn < gtol:
            break
        w, V = np.linalg.eigh(H)
        tang = np.abs(V.T @ g) > 0  # all; radial directions have w ~ 0 and g-component 0
        gv = V.T @ g
        # exact trust-region step: s = -sum gv_k/(w_k + lam) v_k with lam >= max(0, -w_min) s.t. |s| <= delta
        def step(lam):
            return -V @ (gv / (w + lam))
        lam_lo = max(0.0, -w.min()) + 1e-18
        s = step(lam_lo)
        if np.linalg.norm(s) > delta:
            lo, hi = lam_lo, lam_lo + 1.0
            while np.linalg.norm(step(hi)) > delta:
                hi *= 10
            for _ in range(100):
                mid = 0.5 * (lo + hi)
                if np.linalg.norm(step(mid)) > delta: lo = mid
                else: hi = mid
            s = step(hi)
        Xn = F.normalise((X.ravel() + s), N)
        En = float(energy_ld(Xn, a) - E0)
        pred = float(g @ s + 0.5 * s @ (H @ s))
        rho = (En - E) / pred if pred != 0 else 0.0
        if rho > 0.75 and np.linalg.norm(s) > 0.9 * delta:
            delta = min(2 * delta, 1.0)
        elif rho < 0.25:
            delta *= 0.25
        if En < E:
            X, E = Xn, En
        hist.append((it, E, gn, w.min(), delta, rho))
        if verbose and (it % 10 == 0 or it < 5):
            print(f"it {it:4d} E-E600 {E:+.3e} |g| {gn:.2e} wmin {w.min():+.2e} delta {delta:.2e} rho {rho:+.2f} chord {F.min_chord(X):.4f}", flush=True)
    return X, E, hist


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--N", type=int, default=120); ap.add_argument("--seed", type=int, default=60)
    ap.add_argument("--a", type=float, default=0.25); ap.add_argument("--maxit", type=int, default=500); ap.add_argument("--from-record", default=None)
    ap.add_argument("--lbfgs-first", action="store_true", help="run F1s's L-BFGS-B a0 stage first (10 min at N=120)")
    args = ap.parse_args()
    err, gerr = check_hessian(); print(f"Hessian-vector FD check (N=24): rel err {err:.2e}; gradient vs F1: {gerr:.1e}", flush=True)
    N, a = args.N, args.a
    ref = R.cell600() if N == 120 else R.cell24()
    E0 = energy_ld(F.normalise(ref.ravel(), N), a)
    if args.from_record:
        y = np.array(json.load(open(args.from_record))["y_a0"])
    else:
        y = np.random.default_rng(args.seed).normal(size=(N, 4)).ravel()
        if args.lbfgs_first:
            t0 = time.time(); y, info = S.converge(y, N, a, S.OPTS_A0); print(f"L-BFGS-B a0 stage: E-E600 {info['E'] - float(E0):+.3e} chord {info['min_chord']:.4f} nfev {info['nfev']} ({time.time() - t0:.0f}s)", flush=True)
    X = F.normalise(y, N)
    print(f"start: E-E600 {float(energy_ld(X, a) - E0):+.3e} chord {F.min_chord(X):.4f}", flush=True)
    t0 = time.time(); X, E, hist = tr_newton(X, a, E0, maxit=args.maxit)
    g, H, P = grad_hess(X, a); w = np.linalg.eigvalsh(H)
    print(f"end: E-E600 {E:+.3e} |g| {np.linalg.norm(g):.2e} chord {F.min_chord(X):.4f} neg eigs(<-1e-10) {(w < -1e-10).sum()} "
          f"zero(|w|<1e-10) {(np.abs(w) < 1e-10).sum()} iters {len(hist)} ({time.time() - t0:.0f}s)", flush=True)
    json.dump(dict(N=N, seed=args.seed, a=a, from_record=args.from_record, E_minus_E600=E, gnorm=float(np.linalg.norm(g)),
                   chord=F.min_chord(X), hist=hist, X=X.tolist()), open(os.path.join(HERE, f"newton_N{N}_s{args.seed}_a{a:g}.json"), "w"))


if __name__ == "__main__":
    main()
