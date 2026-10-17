# F1s2 results — the homotopy from a0 = 0.5 (evaluated 2026-10-17 23:57, `analyse_F1s2.py` after the fix of DEVIATIONS.md item 1)

Registration: `PREREG.md` (f28e6fd). Run: `launch.sh` after F1s finished, 2026-10-17 18:54 → 23:53, 4 processes, 50 starts,
4.8 process-hours; 50 records in `records/`, `logs/run.log`. Evaluator: `summary.json`, `analyse_output.txt`.

## Registered outcome: gate F1s2 FAILS; prediction FAILED

| quantity | registered threshold | result |
|---|---|---|
| a0 basin count at a = 0.5 (F1/F1s hit criterion: E within 1e-8 relative of E_600(0.5) **and** min chord within 1e-6 of 0.618) | reported; prediction ≥ 45/50 | **0/50** |
| ladder ends at the 600-cell, a = 1 / 2 / 4 | ≥ 45/50 at each | **0 / 0 / 7** of 50 |

`{"n": 50, "a0_hits": 0, "end_hits_a1.0": 0, "end_hits_a2.0": 0, "end_hits_a4.0": 7, "gate_pass": false}`

Registered reading for this outcome (PREREG): "the degeneracy explanation is incomplete". What the records show is more
specific, and it corrects a premise of the registration (next section).

## The registration's premise was wrong: C never established the 600-cell at a = 0.5

PREREG.md says "C reached the 600-cell in 50/50 starts at a = 0.5" and "once the a0 state is the 600-cell, every rung starts
at a critical point". C's gate C1 (`C/analyse.py`, `C/RESULTS.md`) is an **energy** criterion only: a start counts if its
energy is within 1e-8 relative of E_600; C recorded no coordinates and no minimum chord for N = 120, and its 50 gauss0.5
starts all ended on the 8 000-iteration cap 2.3–3.8e-10 above E_600(0.5) with |grad|max ~1e-5 (C/RESULTS.md: "also not fully
converged"). So "50/50 at a = 0.5" meant 50/50 at the 600-cell's *energy*; whether those states were the 600-cell was never
measured. F1s2 measures it with the F1/F1s criterion (energy **and** chord):

| a0 = 0.5 state (50 starts) | value |
|---|---|
| relative energy excess over E_600(0.5) = 2933.909981037 | 3.2e-11 … 5.2e-11 (median 4.1e-11); energy-only criterion: **50/50** (C: 50/50 at 2.3–3.8e-10) |
| minimum chord (600-cell: 0.618) | 0.451 … 0.493 (median 0.480); chord criterion: **0/50** |
| iterations | 41/50 on the 100 000 cap; 9/50 stopped on the one-ulp relative-reduction test (68 883–99 999 iterations); gtol = 1e-10 reached: 0/50 (|grad|max 3.6e-8 … 7.8e-7) |

So the same phenomenon as F1s at a = 0.25 occurs at a = 0.5, one scale up: every start ends at the 600-cell's energy to
better than 1e-10, seven times closer than C's starts, in a state that is not the 600-cell and has not converged. The
energy-only gate C1 at a = 0.5 is structurally blind at its 1e-8 threshold: it cannot tell the 600-cell from these states,
which sit 4e-11 above it. (C1's Coulomb 46/50 and log 48/50 are also energy-only counts; those kernels weight high
harmonics far more strongly, and their structure was not measured either; nothing is claimed about them here.)

## Ladders

| target a | rungs | end relative excess over E_600(a) | end min chord | rungs on the 8 000-iteration cap | hits |
|---|---|---|---|---|---|
| 1 | 4 | 1.6e-8 … 2.5e-8 | 0.470 … 0.517 | 199/200 | 0 (energy-only 0) |
| 2 | 8 | 6.2e-6 … 8.5e-6 | 0.495 … 0.526 | 254/400 | 0 (energy-only 0) |
| 4 | 12 | −3e-16 (7 hits) / 1.05e-3 … 1.12e-3 (43) | 0.618 (7) / 0.501 … 0.527 (43) | 254/600 | 7 (starts 7, 13, 29, 33, 35, 40, 41) |

The a = 1 ends reproduce C's gauss1 picture (C: 2.0–3.1e-8 above on the cap; polished states at chord 0.50) and the a = 2
ends C's gauss2 family (7e-6 above). The seven a = 4 hits all occur at the last one or two rungs (a = 2.83 → 4): the chord
jumps from 0.52 to 0.618 there, i.e. the stiff kernel finds the 600-cell from the ladder state in 7/50, in line with F1's
6/50 and C's gauss4 6/50 from random starts. The ladder carries no advantage from a0 = 0.5, because the a0 state is not
the 600-cell.

## Post-hoc diagnostics (not registered; `moments_output.txt`, `F1s/moments.py` and `F1s3/dev/newton.py` at a = 0.5)

- Gegenbauer weights at a = 0.5: c_k/c_0 = 1, 0.48, 0.12, 1.9e-2, 2.4e-3, 2.4e-4, 2.0e-5, 1.4e-6, 8.8e-8, 4.9e-9, 2.4e-10,
  1.1e-11, … (k = 0, 1, 2, …).
- All 50 a0 states are spherical 6-designs (M_k < 1e-9 for k ≤ 6; the 600-cell is an 11-design). Their energy excess comes
  from degrees 9 and 10 (median per-degree contribution: k = 8: 2.7e-9, k = 9: 2.4e-8, k = 10: 8.8e-8, k = 11: 9e-9, total
  1.2e-7 absolute = 4e-11 relative). At a = 0.25 (F1s) the states were 5-designs and the excess came from degrees 8–9. So
  going from a0 = 0.25 to 0.5 moved the resolved degree up by one and the stall up by a factor 30 in relative energy; it
  did not change the character of the stall.
- Tangent Hessian (analytic, first five states): 7–11 negative eigenvalues (lowest −1.0e-7 … −2.0e-7), gradient norm
  1.3–2.3e-6, stiffest +36.0: saddles, as at a = 0.25. The 600-cell at a = 0.5 is a strict local minimum, but its softest
  tangent curvature is +1.3e-8 against a stiffest +36: the landscape around the target is flat to nine digits even at a = 0.5.

## Reading

- As registered: F1s2 fails; the prediction (a0 ≥ 45/50 and all three ladder gates pass) fails. The sentence "the
  α-homotopy is a working method whose only content is the basin selection at a0" cannot be said.
- The failure is at the a0 stage, not in the ladder: the a0 = 0.5 stage does not select the 600-cell either (0/50 by chord),
  and it had never been shown to (C1 is energy-only). The registered contrast "a = 0.5 resolves the target, a = 0.25 does
  not" was a misreading of C's energy count; at the 1e-8 energy threshold, neither does.
- The "degeneracy explanation" (F1s) is therefore not refuted by F1s2; it is extended: the a = 0.5 energy is still blind to
  the geometry at the 1e-10 level, where double-precision L-BFGS-B stalls. The question whether a converged soft-kernel
  state is the 600-cell remains open at a = 0.5 exactly as at a = 0.25, and for the same reason (no run converged; the
  softest curvature at the target is 1e-8).
- What this changes in earlier text: every statement that C "reached the 600-cell in 50/50 starts at a = 0.5" (F1s/PREREG.md
  line 13, F1s/RESULTS.md, paper V) must read "reached the 600-cell's energy"; the round-1 statement that a local optimiser
  "reaches" the 600-cell for the soft Gaussian is an energy statement, now known not to be a structural one at a = 0.5. C1's
  verdict (not met) is unchanged.
- Not claimed: anything about Coulomb or log at N = 120 (structure not measured); that no method reaches the 600-cell from
  a = 0.5; anything about R^3.

## Disclosure

Log lines of 8 starts were read before the evaluator ran (DEVIATIONS.md item 2); the analyser crashed once before printing
and was fixed and committed before the rerun (item 1); PREREG.md's "~1e-14 relative" for the F1s log is 1.5e-12 (item 3).
The moments and Hessian diagnostics were run after the registered evaluation.
