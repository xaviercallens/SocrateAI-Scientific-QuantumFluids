# F1s — does a properly converged soft-kernel state lie at the 600-cell? (pre-registration, 2026-10-17)

Directory `three_d/F1s/`. Prompted by recommendation 2 of the external peer review of paper V v3
(`docs/designs/EXTERNAL_PEER_REVIEW_paperV_v3_2026-10-17.md`). Code frozen at this commit: `run_F1s.py`, `analyse_F1s.py`,
`launch.sh`.

## Question

F1 (`../F1/`, PREREG_round2.md) failed gate F1a at every target: the ladder from a0 = 0.25 reached the 600-cell in 0/0/6 of 50
starts at a = 1/2/4. Our supplementary check found that the a0 = 0.25 state where L-BFGS-B stops is a saddle (83 negative
Hessian eigenvalues, tangent gradient 1.2e-5 ≫ gtol = 1e-10): the optimiser stopped on its relative-reduction test because
E ≈ 4445 has a double-precision floor of ~1e-12 and the remaining descent per step was below it. Whether an accurately
converged a0 state is the 600-cell was never tested. C reached the 600-cell in 50/50 starts at a = 0.5 with the same
optimiser, so it is plausible. If it is, the F1a failure rests on a numerical artifact, and so does the registered stop rule
it triggered (which downgraded the B, T1 and T2 negatives to "unreliable search").

## What changes, and what does not

Same N = 120, same starts (C's seed formula, seeds 0–49 for each target kernel gauss1/gauss2/gauss4 — the 150 F1 starts), same
ladder a_k = 0.25·2^{k/4} to the target, same L-BFGS-B, same gtol = 1e-10, same per-rung iteration cap 8 000 as F1 ran it,
same hit criteria as F1 (`analyse_F1.py`: E within 1e-8 relative of E_600(a), min chord within 1e-6 of 2 sin(π/10)).
Changed, numerics only: the energy is mean-subtracted, E_sub = Σ_{i<j} (e^{-a d_ij²} − c_a) with c_a = e^{-2a} I_1(2a)/a (the
mean of the kernel over independent uniform pairs on S^3; checked by Monte Carlo), accumulated in long double; the gradient is
unchanged (same minimisers); the relative-reduction test is disabled (ftol = 0; L-BFGS-B then still stops when E_sub no
longer changes in double, a floor ~200× lower than F1's); the a0 stage is capped at 100 000 iterations; an abnormal
line-search termination is followed by up to 3 memory-reset restarts from the current point. Development at non-gate N = 24
(`dev/`): evaluator agrees with F1's to 1e-11 (energy, after adding back N(N−1)c_a/2; gradient), three starts converge at a0
to the 24-cell energy to 1e-15 and stay there along the ladder, 30 s per start. No N = 120 run was made before this commit.

## Gates and reading (`analyse_F1s.py`)

- **F1s-a (a0 basin):** a0 state with E within 1e-8 relative of E_600(0.25) and min chord ≥ 0.61 (the stall state has 0.237;
  the 600-cell 0.618; F1's strict 1e-6 chord criterion is reported alongside but not gated, since at a = 0.25 the curvature
  is small and the double floor of E_sub limits the position accuracy). Gate: ≥ 135 of 150 starts (90%, as F1a's 45/50).
- **F1s-b (ladder end):** F1a's criterion at the target; gate ≥ 45/50 at each a ∈ {1, 2, 4}.
- Hessian of the a0 state of start 0 for each target (central differences as `F1/supp_hessian.py`): count of eigenvalues
  < −1e-8 (reported; a converged minimum has none beyond noise).
- Also reported: a0 stop messages and iteration counts; F1's homotopy hit on the same start, for a paired comparison.

Reading. (i) F1s-a and F1s-b pass: F1a's failure was a numerical artifact of the relative-energy stop. The registered F1
verdict stands as the record of what was run, but the inference drawn from the stop rule ("structure searches unreliable")
loses its basis; version 5 of paper V says so and re-reads B, T1, T2 as "no counterexample found, with a search whose
reliability is that measured in C". (ii) F1s-a passes, F1s-b fails: the soft-kernel minimum is the 600-cell but the ladder
loses it; F1's conclusion (homotopy does not help) stands, with the artifact removed from the explanation. (iii) F1s-a fails:
F1 stands in full and the reviewer's hypothesis is refuted. Prediction: (i); the a0 stage ends on the double floor of E_sub
(not on gtol) in most starts, with min chord within 1e-4 of 0.618.

Cost: 5.6 ms per evaluation; ~3 h predicted (4 processes), ~13 h worst case; one record per start, relaunch resumes.
