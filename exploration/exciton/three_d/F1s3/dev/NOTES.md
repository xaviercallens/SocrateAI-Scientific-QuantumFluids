# F1s3 development notes (NOT registered; 2026-10-17 evening, after the F1s results review)

Question left open by the F1s review (`docs/designs/EXCITON_FLUID_VERIFIER_NOTES_F1s_results.md`, B-2): is an accurately
converged a = 0.25 state the 600-cell? F1s (L-BFGS-B, floor 256× below F1's) and the reviewer's floor-free L-BFGS-B
continuation (300 000 iterations) both crawl at 1e-9 … 1e-10 above E_600 without converging. Here: a second-order method.

`newton.py`: analytic Riemannian gradient and Hessian of E = Σ_{i<j} e^{-a d_ij²} on (S^3)^N (per-point tangent
projection, radial correction −(x_i·∇_iE)P_i), trust-region Newton with the exact subproblem (eigendecomposition of the
480×480 projected Hessian), retraction by normalisation, energy reported as the long-double value shifted by the 600-cell's
(rows normalised in long double; floor ~1e-18). Checks: Hessian–vector product against central differences of the
gradient, relative error 4.7e-11 (N = 24); gradient equals F1's to 2e-15. N = 24, a = 0.25, random start (seed 60): converges
to the 24-cell in 70 iterations, |g| = 4.6e-13, E − E_24 = −1.4e-17, 0 negative and exactly 30 zero modes (24 radial + 6
rotations). ~0.25 s per iteration at N = 120 (single core).

## N = 120, a = 0.25 (`newton_*.log`, `newton_N120_*.json`, 2000 iterations each)

| start | E − E_600 start → end | min chord start → end | end gradient norm | negative eigenvalues (< −1e-10) at end |
|---|---|---|---|---|
| F1s stall state of N120_a1_s0 (chord 0.412, 6.1e-9) | 6.1e-9 → **3.0e-10** | 0.412 → 0.463 | 5.6e-7 | 48 (lowest ≈ −5e-8) |
| fresh random start, seed 60 (not a registered seed) | 2.2e+2 → **5.0e-10** | 0.03 → 0.452 | 2.2e-7 | 37 |

Descent at the end: ~1e-11 per 100 iterations; the trust region oscillates between 8e-4 and 3e-3 with frequent model
failures (ρ < 0), i.e. the quadratic model is poor at that scale along the soft directions (curvatures −1e-7 … 1e-6 against
a stiff 28): the valley is flat to second order and governed by higher-order terms there, as expected of a landscape that
is, to 1e-12 of its scale, a degree-≤ 9 polynomial kernel's (Cohn–Kumar 2007 p. 107: positive-dimensional families of
designs minimise such kernels). Newton gets 20× (stall state) below F1s's floor in 2000 iterations and does not converge.

## Basin of the 600-cell under this Newton (`basin.py`, `basin.log`, 500 iterations from the 600-cell perturbed by Gaussian noise of rms σ per coordinate)

| σ | start E − E_600, chord | end E − E_600 | end chord | end gradient |
|---|---|---|---|---|
| 0.01 | 8.0e-3, 0.580 | 1.6e-14 | 0.6150 | 7e-10 |
| 0.03 | 2.4e-2, 0.459 | 9.3e-14 | 0.6092 | 4e-8 |
| 0.1 | 0.68, 0.248 | 2.6e-10 | 0.5162 | 2e-6 |
| 0.2 | 2.9, 0.125 | 4.1e-9 | 0.3859 | 2e-6 |
| 0.3 | 11.4, 0.111 | 3.7e-9 | 0.4202 | 1e-5 |

From σ ≤ 0.03 the method returns to within 1e-13 of the 600-cell's energy and 0.01 of its chord (not to gtol in 500
iterations); from σ ≥ 0.1 it ends in the same 1e-10 … 1e-9 family as the a0 states (chord 0.39–0.52). So at a = 0.25 the
600-cell's basin under double-precision Newton is small, and the a0 states (chord 0.40–0.43, structured near-5-designs,
not random perturbations) end outside it.

## Reading (development; nothing registered or claimed)

Three local methods in double precision — L-BFGS-B on E (F1), on E_sub (F1s), on a floor-free shift (review), and
trust-region Newton (here) — all stall in the same near-flat valley 1e-10 … 1e-9 above the 600-cell, moving towards it
(chord 0.41 → 0.46, moments towards an 11-design) without reaching it. The question "is the converged state the 600-cell"
is therefore not answerable by double-precision local optimisation at reasonable cost; what is established is that the
a = 0.25 stage of the homotopy is ill-posed in double precision for any of these optimisers. A registered F1s3 would need
extended precision (the Hessian's soft spectrum is 1e-7 of its stiff one, so ~1e-14 relative noise already matters) or a
different formulation (optimise the degree ≥ 6 harmonic content within the design family). Not pursued now; recorded here
as the state of the question. F1s2 (a0 = 0.5) will show whether the problem is specific to a = 0.25.
