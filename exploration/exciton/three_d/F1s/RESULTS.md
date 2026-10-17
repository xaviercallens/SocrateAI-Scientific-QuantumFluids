# F1s results (PREREG.md, code frozen d4740dd; analyser fixes bd21574, 3a79638 before the analyser's output was read, DEVIATIONS.md; `analyse_F1s.py`, output `analyse_output.txt`, `summary.json`)

Rewritten after the hostile review of the results (`docs/designs/EXCITON_FLUID_VERIFIER_NOTES_F1s_results.md`, 2026-10-17):
the gate verdicts below were reproduced exactly by the reviewer; the first version of this file read them as "landscape
degeneracy, not floating point; the reviewer's hypothesis refuted; the stop-rule explanation withdrawn", and the review
showed by a direct experiment that this reading was wrong. The corrected reading is given here; the first version is in
git (d7b4b2e).

Runs: `launch.sh` 2026-10-17 11:20:36 (15 ms after the commit object of the freeze d4740dd; the first record, an a0 stage of
~10 min, at 11:30:24) to 18:53:24 (`logs/done.txt` ALLDONE), uninterrupted, 4 processes (machine shared with the H1d2 scan,
2 processes, until 14:43). 150 of 150 registered starts recorded (seeds 0–49 for each target a = 1, 2, 4; C's seed formula,
the same starts as F1, verified by the review). Median wall time per start 693 s; 30.0 CPU-hours in all. Every a0 stage
ended on L-BFGS-B's "CONVERGENCE: RELATIVE REDUCTION OF F" after a median of 46 770 iterations (gradient evaluations:
median 49 812, range 33 257–68 196); no abnormal line-search termination (0 restarts in 150 starts); no start hit the
100 000-iteration cap; **gtol = 1e-10 was reached in 0 of 150 starts** (largest gradient component 1.5e-8 to 1.4e-7). On the
rungs, 1 292 of the 1 800 rung optimisations (7–10 per ladder) ended on the registered 8 000-iteration cap (F1's cap;
F1/RESULTS.md disclosed the same), so F1s-b is a verdict on the capped ladder, as F1a was.

## Gates (registered; reproduced by the review from the records with independent code)

| gate | result | threshold | verdict |
|---|---|---|---|
| F1s-a (a0 state in the 600-cell basin: E within 1e-8 relative of E_600(0.25) **and** min chord ≥ 0.61) | **0 / 150** | ≥ 135 | **FAIL** |
| F1s-a, F1's strict chord criterion (within 1e-6 of 2 sin(π/10)) | 0 / 150 | reported | — |
| F1s-b (ladder end = 600-cell, F1a criterion) at a = 1 / 2 / 4 | 0 / 0 / 8 of 50 | ≥ 45 each | **FAIL** |
| F1's homotopy hits on the same starts (paired) | 0 / 0 / 6 | — | — |

The registered reading for "F1s-a fails" was (iii): "F1 stands in full and the reviewer's hypothesis is refuted". The gate
verdict stands as registered; the second half of the registered inference does not survive the review and is withdrawn
(below). The prediction (reading (i): both gates pass, a0 stage ends on the double floor of E_sub with min chord within
1e-4 of 0.618) **failed** in its first part; its second part (ends on the floor) is what happened.

## What the a0 states are

- **Energy:** every a0 state is within 0.8e-12 to 1.8e-12 (relative) of E_600(0.25) = 4444.919131724 (absolute excess
  4–8e-9) — 25× closer than F1's stall state (3.2e-11). The better-conditioned energy lowered the stall by that factor.
- **Geometry:** none is the 600-cell. Minimum chord 0.33–0.43 (median 0.40) against 0.618 for the 600-cell and 0.237 for
  F1's stall state. The chord gate (≥ 0.61) fails for all 150; the energy gate passes for all 150.
- **Not converged, not minima:** gtol never reached (above); the tangent Hessian of start 0 (central differences) has at
  least 22 / 40 / 23 eigenvalues below −1e-8 for the three targets at both h = 1e-4 and 1e-5 (the count at −1e-8 is
  h-dependent, 27 / 40 / 26 at h = 1e-4 as printed by `analyse_F1s.py`; the threshold sits inside a band of ~40 near-zero
  eigenvalues), the lowest −3.7e-8 / −1.3e-7 / −3.9e-8. Spectrum (review): −1.3e-7 to +27.9, median 3.5e-6; the 600-cell's
  at a = 0.25 has 6 zero modes, then median +1.0e-6, maximum +27.9.

## Why the optimiser stopped (review experiment; unregistered, reviewer's own code, `scratchpad/f1srev/exp3*.py`, numbers in the review file)

- With `ftol = 0`, scipy's L-BFGS-B does not disable the relative-reduction test; it sets its threshold to one ulp of f
  (the test fires at the first accepted iteration whose decrease is below 1 ulp of E_sub ≈ −22.459, i.e. 3.6e-15). PREREG.md
  said the optimiser "then still stops when E_sub no longer changes in double": that is the same floor, 256× (not ~200×)
  below F1's ulp of E ≈ 4445, and it is a single-iteration event, not a test that the descent is exhausted.
- Restarted from a recorded a0 state on the F1s objective, L-BFGS-B stops after 2–4 iterations with the same message; the
  steepest-descent line from that state holds 0.25–5 ulp of descent. Over the first 3 000 iterations of the crawl regime,
  the median decrease per iteration is 4.8e-14 (= 14 ulp of E_sub) and 1.2% of iterations are sub-ulp; the first sub-ulp
  iteration ends the run. On F1's energy every iteration in this regime is sub-ulp (ulp 9.1e-13), which is why F1 stalled
  at 3e-11 and F1s at 1.2e-12.
- **Removing the floor without changing the energy** (f = E_sub − E_sub(600-cell) in long double, cast to double; same
  gradient, same minimisers; floor ~1e-18): the same optimiser from the a0 state of N120_a1_s0 lowers the excess from
  6.1e-9 to 4.1e-9 in 40 000 iterations and to 5.8e-10 (1.3e-13 relative) in 300 000, still descending (−5.8e-11 over the
  last 10 000); the minimum chord rises from 0.41 to 0.47; the Gegenbauer moments move towards the 600-cell's (M_6 4.7e-9 →
  2.1e-10, M_7 9.6e-7 → 5.3e-8, M_8 6.8e-4 → 1.4e-5, M_9 0.10 → 8.0e-3: the state has become a 7-design); it is still a
  saddle (32 eigenvalues below −1e-8, gradient 7.5e-8) and not the 600-cell. Starts a2_s0 and a4_s0 behave the same over
  40 000 iterations.

**Reading.** The a0 stage ended on the floating-point floor of E_sub, 256× below F1's, at a stall 25× lower; below it the
descent continues at ~5e-14 per iteration because the landscape above degree 7 is nearly flat. Floor and degeneracy are the
same stall seen from two sides, not alternatives. Whether a converged a0 state (gradient < gtol) is the 600-cell — the
reviewer's actual hypothesis — **was not tested** by F1s, since no start converged; the remedy the review proposed (mean
subtraction, no relative-energy stop) is shown to be insufficient in double precision, and the question is **open**. A
second-order or extended-precision method, or the shifted objective above run to gtol, would be needed to answer it.

- **Mechanism (post-hoc, not registered; `moments.py`, `moments_output.txt`; curvature from the review).** On S^3 the
  chordal Gaussian is e^{-a d²} = e^{-2a}(2/z) Σ_k (k+1) I_{k+1}(z) U_k(cos θ), z = 2a (verified to 1e-31 by the review), so
  the energy is Σ_k c_k M_k with Gegenbauer moments M_k ≥ 0 that vanish for 1 ≤ k ≤ t iff the configuration is a spherical
  t-design (Cohn–Kumar 2007, Thm 5.5 of Delsarte–Goethals–Seidel as cited there). The 600-cell is an 11-design (M_1..M_11
  < 5e-16, M_12 = 1, M_13..M_19 = 0, as Cohn–Kumar §7 state). At a = 0.25 the weights fall as c_k/c_0 = 0.25, 0.031, 2.6e-3,
  1.6e-4, 8.0e-6, 3.3e-7, 1.2e-8, 3.7e-10, 1.0e-11, … Every a0 state examined is a 4-design to 1e-13 and a 5-design to
  1e-11, with M_6 ≈ 1–5e-9, M_7 ≈ 1e-6, M_8 ≈ 4–7e-4, M_9 ≈ 0.1; its energy excess over the 600-cell (5–7e-9) comes from
  k = 9 (weight 1e-11, 4–6e-9) and k = 8 (3.7e-10, 0.6–1.1e-9). That is a statement about the energy difference; the
  flatness that stalls the optimiser is the curvature statement above (soft eigenvalues −1.3e-7 to +4e-6 against a stiff
  27.9). The clean form of the mechanism is in Cohn–Kumar 2007, p. 107 (read by the reviewer, quoted in the review file):
  for low-degree polynomial kernels "spherical k-designs automatically minimize energy … and … exist in positive-dimensional
  families once the number of points is large enough"; the Gaussian at a = 0.25 is, to 1e-12 of its energy scale, a
  polynomial of degree ≤ 9 in the inner product, so the a0 problem inherits that degeneracy to that precision.
- **Ladder.** From these states the ladder a_k = 0.25·2^{k/4} ends at the 600-cell in 0 / 0 / 8 starts (a = 1 / 2 / 4),
  as F1's 0 / 0 / 6 (F1s hits at seeds 7, 15, 19, 32, 35, 40, 41, 46; F1 at 9, 10, 17, 20, 46, 49: seed 46 hits in both,
  7 of the 8 F1s hits are at seeds where F1 missed). The misses end 2e-8, 7e-6 and 1e-3 (relative) above E_600 at
  a = 1, 2, 4 with median minimum chord 0.50–0.52.

## Consequences

- The explanation given in paper V versions 1–4 (F1's a0 stall is a floating-point floor of E ≈ 4445 reached on the
  relative-reduction test) is **confirmed** as the explanation of the stall height: lowering the floor 256× lowered the
  stall 25×. What is withdrawn is the expectation, ours and the external reviewer's, that lowering the floor reaches the
  600-cell: in double precision it does not, because the landscape at a = 0.25 is degenerate above degree 7.
- The F1 verdict (F1a fails) and the round-2 stop rule stand as the registered record. What F1s adds is that the a0 = 0.25
  stage is ill-posed in double precision; it says nothing new about a = 1, 2, 4, about R^3, or about the plain searches
  of B, T1, T2, whose reliability is measured in C.
- The reviewer's hypothesis (a converged a0 state is the 600-cell) is neither confirmed nor refuted; the remedy proposed
  is insufficient. Answering it needs a floor-free objective run to gtol or a second-order / extended-precision method
  (not run; a candidate for a further registration).
- The control F1s2 (`../F1s2/`, registered f28e6fd before any analyser output existed, on the basis of the per-start log
  lines read at ~12:00 — DEVIATIONS.md item 3) runs the same numerics from a0 = 0.5, where C's plain optimiser reached the
  600-cell's energy in 50/50 starts (C1 is energy-only; the structure was never measured — DEVIATIONS.md item 5) and the
  weight of degree 8 is 9e-8 rather than 4e-10 (degree 7: 1.4e-6 against 1.2e-8; an earlier version of this line compared
  degree 7 at a = 0.5 with degree 8 at 0.25). The CK07 p. 107 and §7 quotations were checked against arXiv math/0607446v2 by
  the version-5 whole-draft reviewer (docs/designs/EXCITON_FLUID_VERIFIER_NOTES_V5_whole_draft.md). Outcome (2026-10-17, `../F1s2/RESULTS.md`): a0 0/50, ends 0/0/7 —
  the a = 0.5 states are 6-designs 4e-11 above E_600 and not the 600-cell either.

Not claimed: anything about N ≠ 120 or other kernels; that no method reaches the 600-cell from a = 0.25; that the
landscape's degeneracy rather than the floor "caused" the stall (they are not separable in what was run); the F1s2 outcome.
