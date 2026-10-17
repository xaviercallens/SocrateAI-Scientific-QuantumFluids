# F1s2 results — the homotopy from a0 = 0.5 (evaluated 2026-10-17 23:55:52, `analyse_F1s2.py` after the fix of DEVIATIONS.md item 1; rewritten after the results review of 2026-10-18, `docs/designs/EXCITON_FLUID_VERIFIER_NOTES_F1s2_results.md`)

Registration: `PREREG.md` (f28e6fd). Run: `launch.sh` after F1s finished, 2026-10-17 18:54 → 23:53, 4 processes, 50 starts,
4.98 h wall, 19.2 process-hours (Σ t_s); 50 records in `records/`, `logs/run.log`. Evaluator: `summary.json`,
`analyse_output.txt`. Review scripts and outputs (not registered): `review/`.

## Registered outcome: gate F1s2 FAILS; prediction FAILED; the registered failure reading applies

| quantity | registered threshold | result |
|---|---|---|
| a0 basin count at a = 0.5 (F1/F1s hit criterion: E within 1e-8 relative of E_600(0.5) **and** min chord within 1e-6 of 0.618) | reported; prediction ≥ 45/50 | **0/50** |
| ladder ends at the 600-cell, a = 1 / 2 / 4 | ≥ 45/50 at each | **0 / 0 / 7** of 50 |

`{"n": 50, "a0_hits": 0, "end_hits_a1.0": 0, "end_hits_a2.0": 0, "end_hits_a4.0": 7, "gate_pass": false}`

PREREG's reading for this outcome: "the degeneracy explanation is incomplete". It applies on its own terms: the explanation
as quantified at registration (weights above degree 7 of 1e-6 at a = 0.5 against 4e-10 at a = 0.25, "where the kernel still
resolves the target") predicted that the a0 = 0.5 stage selects the 600-cell, and it does not. The sections below say what
the records show about *how* it is incomplete; that is a post-hoc completion, not a replacement of the registered reading.

## The a0 = 0.5 stage: cap-limited, at the 600-cell's energy, not its geometry

| a0 = 0.5 state (50 starts) | value |
|---|---|
| relative energy excess over E_600(0.5) = 2933.909981037176 | 3.19e-11 … 5.15e-11 (median 4.12e-11); energy-only criterion: **50/50** |
| minimum chord (600-cell: 0.618) | 0.451 … 0.493 (median 0.480); chord criterion: **0/50** (also 0/50 for the relaxed F1s-a criterion chord ≥ 0.61) |
| stop | **41/50 on the registered 100 000-iteration cap**; 9/50 on the one-ulp relative-reduction test (68 883–99 578 iterations, nfev 71 796–103 795); gtol = 1e-10 reached 0/50 (|grad|max 3.6e-8 … 7.8e-7) |

The stop mechanism differs from F1s: at a = 0.25 all 150 runs ended on the one-ulp floor; here most end on the iteration
cap while still descending. The reviewer continued the cap-ended start 0 (`review/cont.py`, `cont_*_s0.txt`): with F1s's
own objective, 5 000 more iterations, the ulp test never fires and the excess falls 1.210e-7 → 1.198e-7 (2.4e-13 per
iteration = 34 ulp of E_sub); with the 600-cell-shifted floor-free objective, 20 000 more iterations, 1.210e-7 → 1.148e-7
at a steady 3.1e-13 per iteration, chord 0.469 → 0.457, 6 negative Hessian eigenvalues at the end; with trust-region
Newton (`F1s3/dev`), 300 iterations, 1.210e-7 → 1.074e-7, chord 0.469 → 0.478, still a saddle. Same rate with and without
the floor: at a = 0.5 the floor is not binding, the registered cap is. What the registered test shows is that 1e5 L-BFGS-B
iterations from a0 = 0.5 do not reach the 600-cell; whether a much longer run would is untested.

## The registration's premise was wrong, and C's own a = 0.5 states have now been measured

PREREG.md says "C reached the 600-cell in 50/50 starts at a = 0.5" and reasons from "once the a0 state is the 600-cell".
C's gate C1 (`C/analyse.py`, `C/RESULTS.md`) is an **energy** criterion only (within 1e-8 relative of E_600); C kept no
coordinates for its gauss0.5 starts (it did for two gauss1 starts, `C/polish_gauss1_coords.json`), and its 50 gauss0.5
starts all ended on the 8 000-iteration cap 2.29–3.78e-10 above E_600(0.5) with |grad|max 1.8e-6 … 1.1e-5 (C/RESULTS.md:
"also not fully converged"). So "50/50 at a = 0.5" meant 50/50 at the 600-cell's *energy*.

Two measurements now exist, neither of them C's registered one:

- F1s2's own 50 states (C's **gauss4** seeds, i.e. the F1/F1s starts, F1s numerics, 1e5 iterations) pass C1 by a seven-times
  wider margin (4e-11 against 3e-10) and are not the 600-cell (chord 0.45–0.49, table above). So C1 at a = 0.5 cannot tell
  the 600-cell from states 4e-11 relative above it; it never tested structure.
- The results reviewer re-ran C's own 50 gauss0.5 starts (C's seeds 120000+s, `run_C.minimise` settings, 8 000 iterations)
  with coordinates kept (`review/c_gauss05_rerun.py`, `review/c05_records/`, `review/c05_summary.txt`): all on the cap,
  2.22–3.85e-10 above E_600 (energies within 4.3e-11 relative of C's records, not bitwise), minimum chord 0.393–0.459
  (median 0.434), **0/50 at the 600-cell**. This is a re-run, not C's records; it is the measurement that C did not make.

So the registered contrast "a = 0.5 resolves the target, a = 0.25 does not" was a misreading of an energy count; by the
F1/F1s criterion neither a0 stage selects the 600-cell in the runs made. (C1's Coulomb 46/50 and log 48/50 are also
energy-only counts; those kernels weight high harmonics far more strongly, and their structure was not measured; nothing is
claimed about them.)

## Ladders

| target a | rungs | end relative excess over E_600(a) | end min chord | rungs on the 8 000-iteration cap | hits |
|---|---|---|---|---|---|
| 1 | 4 | 1.6e-8 … 2.5e-8 | 0.470 … 0.517 | 199/200 | 0 (energy-only 0) |
| 2 | 8 | 6.2e-6 … 8.5e-6 | 0.495 … 0.526 | 254/400 | 0 (energy-only 0) |
| 4 | 12 | within ±3.1e-16 (7 hits) / 8.9e-4 … 1.12e-3 (43) | 0.618 (7) / 0.501 … 0.530 (43) | 254/600 | 7 (starts 7, 13, 29, 33, 35, 40, 41) |

(The three ladders share their first rungs bitwise, so the cap counts overlap.) The a = 1 ends reproduce C's gauss1 picture
(C: 2.0–3.1e-8 above on the cap; polished states at chord 0.50) and the a = 2 ends C's gauss2 family (7e-6 above). The seven
a = 4 hits occur at the last rung (five) or the last two (starts 7, 33), where the chord jumps from 0.52 to 0.618: the stiff
kernel finds the 600-cell from the ladder state in 7/50. Comparators: F1s, the same 50 starts and numerics from a0 = 0.25,
8/50 (starts 7, 15, 19, 32, 35, 40, 41, 46; four in common with F1s2, hypergeometric P(≥ 4) = 0.009, so the a = 4 outcome
depends on the start through the ladder); F1 6/50 and C's gauss4 6/50 from random starts (none in common); the F1 section's
fresh plain starts at a = 4, 38/140, and restarts 1 916/5 790. The ladder from a0 = 0.5 gives no advantage over plain
restarts at a = 4 (Fisher p = 0.08 against 38/140, 0.004 against the restarts), as F1b found for a0 = 0.25.

## Post-hoc diagnostics (not registered; `moments_output.txt`, `review/diag_out.txt`; `F1s/moments.py`, `F1s3/dev/newton.py` at a = 0.5)

- Gegenbauer weights at a = 0.5: c_k/c_0 = 1, 0.48, 0.12, 1.9e-2, 2.4e-3, 2.4e-4, 2.0e-5, 1.4e-6, 8.8e-8, 4.9e-9, 2.4e-10,
  1.1e-11, … (k = 0, 1, 2, …); at a = 0.25 the degree-7 and degree-8 weights are 1.2e-8 and 3.7e-10.
- All 50 a0 states are spherical 5-designs (M_k < 1e-10 for k ≤ 5); M_6 = 1.5e-10 … 8.6e-10 (at a = 0.25: 1.0e-9 … 4.7e-9),
  so they are 6-designs only at the 1e-9 threshold. The 600-cell is an 11-design. Their energy excess comes from degrees 9 and
  10 (median per-degree contribution: k = 8: 2.7e-9, k = 9: 2.4e-8, k = 10: 8.8e-8, k = 11: 9e-9; degrees 9–10 carry 91 % of
  the total 1.2e-7 absolute = 4e-11 relative).
- Tangent Hessian (analytic, first five states): 7–11 negative eigenvalues (lowest −9.8e-8 … −1.96e-7), gradient norm
  1.3–2.3e-6, stiffest +36.0: saddles, as at a = 0.25. The 600-cell at a = 0.5 is a strict local minimum modulo rotations
  (0 negative, exactly 126 null modes = 120 radial + 6 rotations, verified), with softest curvature +1.29e-8 against +36.0.
  At a = 0.25 its softest non-rotational curvatures are 16 modes of order 1e-11 (stiffest +27.9): going from a = 0.25 to 0.5
  stiffens the softest direction at the target by a factor ~1000 while the a0 stage's end height rose by 34 (1.2e-12 → 4e-11
  relative). That, not "one more resolved degree", is what carries the point: the energy around the target is flat to eight
  digits even at a = 0.5, and the registered strict chord criterion (1e-6) is unattainable there for a floor-limited
  convergence along the soft mode (floor 7e-15 relative, curvature 1.3e-8 → ~1e-3 displacement); the relaxed criterion
  (chord ≥ 0.61) is also met by 0/50.

## Reading

- As registered: F1s2 fails; the prediction fails; the registered failure reading ("the degeneracy explanation is
  incomplete") applies. The sentence "the α-homotopy is a working method whose only content is the basin selection at a0"
  cannot be said.
- Post-hoc completion: the failure is at the a0 stage, which is cap-limited at 1e-10 relative, where the a = 0.5 energy is
  still blind to the geometry (5-design saddles 4e-11 above the target; softest curvature at the target 1.3e-8). The degeneracy
  explanation was incomplete in its quantification (the weights "above degree 7" are not what matters; the curvature at the
  target and the cap are), not in its direction.
- The open question (is a converged soft-kernel state the 600-cell?) is open at a = 0.5 as at a = 0.25, by different stop
  mechanisms (floor at 0.25, iteration cap at 0.5); the reviewer's continuations and Newton at a = 0.5 crawl as they do at 0.25.
- What this changes in earlier text: every statement that C "reached the 600-cell in 50/50 starts at a = 0.5" (F1s/PREREG.md
  line 13, F1s/RESULTS.md, paper V) is an energy statement; the re-run above measures C's own a = 0.5 energy-hits and finds
  none is the 600-cell. C1's verdict (not met) is unchanged.
- Not claimed: that a longer or floor-free run at a = 0.5 would not reach the 600-cell; anything about Coulomb or log at
  N = 120 (structure not measured); anything about R^3; that F1s2's 0/50 is paired with C's 50/50 (different seeds).

## Disclosure

Log lines of seven starts were read before the evaluator ran (DEVIATIONS.md item 2); the analyser crashed once before
printing and was fixed and committed before the rerun (item 1); PREREG.md's "~1e-14 relative" for the F1s log is 1.5e-12
(item 3); the registration's premise is corrected in item 4. The moments and Hessian diagnostics were run after the
registered evaluation; the C re-run and the continuations are the reviewer's, after the first version of this file. The
results review reproduced all registered counts with independent code and rejected three statements of the first version
of this file ("F1s2 measures [C's states]", "stalls … the same phenomenon as F1s", the registered reading replaced), which
are corrected above.
