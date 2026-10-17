# F1s results (PREREG.md, code frozen d4740dd; analyser fixes bd21574, 3a79638 before any result was read, DEVIATIONS.md; `analyse_F1s.py`, output `analyse_output.txt`, `summary.json`)

Runs: `launch.sh` 2026-10-17 11:20:36 (same second as the freeze commit d4740dd; the first record, an a0 stage of ~10 min,
at 11:30:24) to 18:53:24 (`logs/done.txt` ALLDONE), uninterrupted, 4 processes (machine shared with the H1d2 scan, 2
processes, until 14:43). 150 of 150 registered starts recorded (seeds 0–49 for each target a = 1, 2, 4; C's seed formula,
the same starts as F1). Median wall time per start 693 s; 30.0 CPU-hours in all. Every a0 stage ended on L-BFGS-B's
"CONVERGENCE: RELATIVE REDUCTION OF F" with ftol = 0, i.e. E_sub stopped changing in double, after a median of 46 770
iterations (49 812 gradient evaluations; range 33 257–68 196); no abnormal line-search termination occurred (0 restarts in
150 starts); no start hit the 100 000-iteration cap.

## Gates

| gate | result | threshold | verdict |
|---|---|---|---|
| F1s-a (a0 state in the 600-cell basin: E within 1e-8 relative of E_600(0.25) **and** min chord ≥ 0.61) | **0 / 150** | ≥ 135 | **FAIL** |
| F1s-a, F1's strict chord criterion (within 1e-6 of 2 sin(π/10)) | 0 / 150 | reported | — |
| F1s-b (ladder end = 600-cell, F1a criterion) at a = 1 / 2 / 4 | 0 / 0 / 8 of 50 | ≥ 45 each | **FAIL** |
| F1's homotopy hits on the same starts (paired) | 0 / 0 / 6 | — | — |

**Registered reading: (iii) F1s-a fails — F1 stands in full and the reviewer's hypothesis is refuted.** The prediction
(reading (i): both gates pass, a0 stage ends on the double floor of E_sub with min chord within 1e-4 of 0.618) **failed**.

## What the a0 states are

- **Energy:** every a0 state is within 0.8e-12 to 1.8e-12 (relative) of E_600(0.25) = 4444.919131724 (absolute excess
  4–8e-9) — 25× closer than F1's stall state (3.2e-11), so the better-conditioned energy did what it was meant to do.
- **Geometry:** none is the 600-cell. Minimum chord 0.33–0.43 (median 0.40) against 0.618 for the 600-cell and 0.237 for
  F1's stall state. The chord gate (≥ 0.61) fails for all 150; the energy gate passes for all 150.
- **Not minima:** the tangent Hessian of start 0 (central differences, as `F1/supp_hessian.py`) has 27 / 40 / 26
  eigenvalues below −1e-8 for the three targets, the most negative −4e-8 to −1.3e-7, with maximal gradient component
  2e-8 to 9e-8 (gtol = 1e-10 was never reached). The optimiser is stalled on a nearly flat region, not at a minimum.
- **Mechanism (post-hoc diagnostic, not registered; `moments.py`, `moments_output.txt`).** On S^3 the chordal Gaussian
  e^{-a d²} = e^{-2a}(2/z) Σ_k (k+1) I_{k+1}(z) U_k(cos θ), z = 2a, so the energy of a configuration is Σ_k c_k M_k with
  Gegenbauer moments M_k ≥ 0 (M_k = 0 for 1 ≤ k ≤ t iff the configuration is a spherical t-design). The 600-cell is an
  11-design (reproduced: M_1..M_11 < 5e-16, M_12 = 1). At a = 0.25 the weights fall as c_k/c_0 = 0.25, 0.031, 2.6e-3,
  1.6e-4, 8.0e-6, 3.3e-7, 1.2e-8, 3.7e-10, 1.0e-11, … Every a0 state examined (starts 0 of each target and start 7 of
  a = 1) is a 5-design to 1e-14 with M_6 ≈ 2–5e-9, M_7 ≈ 1e-6, M_8 ≈ 4–7e-4 and M_9.. ≈ 0.1; its energy excess over the
  600-cell, 5–7e-9, comes from k = 8 and 9 (contributions 0.6–1.1e-9 and 4–6e-9). So at a = 0.25 the landscape
  distinguishes the 600-cell from an approximate 5-design only through harmonics whose weight is ≤ 4e-10 of the leading
  one: the soft kernel is *degenerate*, not easy. A gradient optimiser in double precision reaches this family of
  near-designs at 1e-12 relative energy and then faces curvatures of order 1e-7 and a remaining descent of 1e-9 — the
  stall seen here and in F1. This is a property of the a = 0.25 landscape, not of the stop rule, the floating-point floor
  of E, or the accumulation precision (all three were changed here, and the outcome did not).
- **Ladder.** From these states the ladder a_k = 0.25·2^{k/4} ends at the 600-cell in 0 / 0 / 8 starts (a = 1 / 2 / 4),
  as F1's 0 / 0 / 6 (different hitting seeds: F1s 7, 15, 19, 32, 35, 40, 41, 46; F1 9, 10, 17, 20, 46, 49). The misses end
  2e-8, 7e-6 and 1e-3 (relative) above E_600 at a = 1, 2, 4 with median minimum chord 0.50–0.52.

## Consequences

- The F1a failure is **not** a numerical artifact of L-BFGS-B's relative-reduction stop, as our own supplementary check in
  paper V (versions 1–4) and the external review of version 3 (recommendation 2) suggested; that explanation is withdrawn.
  The failure is a property of the soft-kernel landscape (degeneracy above degree 7 at a = 0.25). The registered F1 verdict
  and the round-2 stop rule it triggered stand as written.
- Whether the degeneracy is the whole story is the subject of the control F1s2 (`../F1s2/`, registered f28e6fd before any
  F1s result was read): the same numerics from a0 = 0.5, where C's plain optimiser reached the 600-cell in 50/50 starts
  and the weights c_k/c_0 above degree 7 are 1e-6 rather than 4e-10.

Not claimed: anything about N ≠ 120 or other kernels; that no optimiser can reach the 600-cell from a = 0.25 (a
second-order or extended-precision method was not tried); the F1s2 outcome.
