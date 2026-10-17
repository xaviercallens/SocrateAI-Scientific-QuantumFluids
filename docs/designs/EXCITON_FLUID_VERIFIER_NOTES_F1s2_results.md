# F1s2 verifier notes: gate counts, the a0 = 0.5 "stall", C's premise, diagnostics, claims (hostile referee, 2026-10-18)

Scope: `exploration/exciton/three_d/F1s2/` at 670a3c6 (PREREG.md frozen f28e6fd; run_F1s2.py; analyse_F1s2.py with the
json fix d54b550; DEVIATIONS.md; RESULTS.md; summary.json; analyse_output.txt; moments_output.txt; records/N120_s*.json (50);
logs/run.log, logs/done.txt), the context `F1s/` (PREREG.md, RESULTS.md, DEVIATIONS.md, moments.py, run_F1s.py), `F1/run_F1.py`,
`F1/RESULTS.md`, `C/` (run_C.py, analyse.py, RESULTS.md, records.jsonl, polish_gauss1_coords.json), `../PREREG.md` (round 1,
gate C1), `F1s3/dev/newton.py` and `NOTES.md`, the previous review `docs/designs/EXCITON_FLUID_VERIFIER_NOTES_F1s_results.md`,
`paper/exciton_fluid_gated_V_f1s.tex` (paragraph "Control F1s2"), `paper/exciton_fluid_gated_V.tex` (abstract lines 47–49 and
83–85, Sec. C lines 151–153, bullet lines 336–343), `paper/exciton_fluid_gated_V_round2.tex` (F1 paragraphs), LEDGER.md
CLAIM-134 (line 963). Nothing in the repository was edited except this file. Scratch scripts in the session scratchpad under
`f1s2rev/`: `repro.py` (gate counts from the stored coordinates, own 600-cell, C comparison; `repro_out.txt`), `diag.py`
(Gegenbauer moments by own recurrence, analytic Hessians, SO(4) null-space check; `diag_out.txt`), `cont.py` (continuations
of an a0 state at a = 0.5: F1s objective, 600-cell-shifted objective, trust-region Newton; `cont_*_s0.txt`),
`c_gauss05_rerun.py` (C's own `minimise()` re-run from C's gauss0.5 starts with the coordinates kept; `c05_out*.txt`,
`c05_s*.json`). All with the project venv, OMP_NUM_THREADS=1.

**Verdict: the registered counts (a0 0/50 by energy-and-chord, 50/50 by energy only; ladder ends 0/0/7; gate FAIL;
prediction FAILED) are reproduced exactly from the records with independent code, the seeds are the ones registered, the
frozen code precedes the first record, and the premise correction (C1 is an energy-only gate) is right. Three statements
built on the counts are not supported by what was run and must be changed before anything is deposited: (B-1) "none of
those [C's] states is the 600-cell" — F1s2 never measured C's states; (B-2) "the a = 0.5 stage stalls" — 41 of 50 a0 runs
ended on the registered 100 000-iteration cap while still descending at ~30 ulp per iteration, which a 5 000-iteration
continuation on F1s's own objective shows directly, so at a = 0.5 the non-convergence is the cap, not the floor, and "the
same phenomenon as F1s" is not what the records show; (B-3) the registered reading of a failure ("the degeneracy
explanation is incomplete") is replaced in the paper and ledger by "extended, not refuted" without the registered wording
being stated. Everything else checks, with the should-fix and minor items below.**

## 1. Reproduction of the counts and headline numbers (`repro.py`; does not import analyse_F1s2.py)

600-cell built independently (closure of the binary icosahedral group under quaternion multiplication, 120 unit
quaternions, min chord 0.6180339887498948; inner-product spectrum identical to `run_C.cell600()`). Reference energies
(own long double / `run_C.energy` / `run_F1.energy_grad`, all equal to ≤ 3e-16 relative): E_600(0.5) = 2933.909981037176
(RESULTS: 2933.909981037 ✓), E_600(1) = 1489.938884776862, E_600(2) = 583.504518813887, E_600(4) = 181.711400837132.

Seeds: all 50 records carry seed = 1000·120 + s + 300000 (C's gauss4 index 3), identical to the F1 a = 4 records' seeds
(50/50), so the starts are C's gauss4 / F1's and F1s's a = 4 starts — not C's gauss0.5 starts (seeds 120000 + s; M-4).
Stored `a0.E` and `a0.min_chord` agree with my recomputation from `y_a0` (rows normalised) to 1.5e-16 relative and exactly.

| quantity | my value | RESULTS.md / paper |
|---|---|---|
| a0 hits (E within 1e-8 of E_600(0.5) and chord within 1e-6 of 0.618) | **0/50** | 0/50 ✓ |
| a0 energy-only hits | 50/50 | 50/50 ✓ |
| a0 relative excess (long double from coordinates) | min 3.19e-11, median 4.12e-11, max 5.15e-11 (absolute 9.4e-8 … 1.5e-7) | 3.2–5.2e-11, median 4.1e-11 ✓ |
| a0 min chord | 0.451 … 0.493, median 0.480 | ✓ |
| a0 stop | 41 × "TOTAL NO. OF ITERATIONS REACHED LIMIT" (nit = 100 000), 9 × "RELATIVE REDUCTION OF F" | 41/50 cap, 9/50 ✓ |
| iterations of the 9 non-cap starts | nit 68 883 … 99 578 (nfev 71 796 … 103 795); starts 2, 5, 20, 24, 32, 33, 40, 45, 48 | "68 883–99 999" ✗ (SF-6) |
| a0 gmax | 3.6e-8 … 7.8e-7, median 1.8e-7; gtol reached 0/50 | ✓ |
| restarts (abnormal line search) | 0 (one run per start) | — |
| ladder a = 1: ends | 0 hits (energy-only 0); excess 1.63e-8 … 2.46e-8; chord 0.470 … 0.517; 199/200 rungs on the 8 000 cap | ✓ |
| ladder a = 2: ends | 0 hits (energy-only 0); 6.18e-6 … 8.48e-6; chord 0.495 … 0.526; 254/400 on cap | ✓ |
| ladder a = 4: ends | **7 hits** (energy-only 7): starts 7, 13, 29, 33, 35, 40, 41; hits' excess −3.1e-16 … +3.1e-16; misses **8.90e-4 … 1.12e-3** (18 of 43 below 1.05e-3); miss chord **0.501 … 0.530**; 254/600 on cap | hits ✓; "1.05e-3 … 1.12e-3" ✗, "0.501 … 0.527" ✗ (SF-3); "−3e-16 (7 hits)" (M-1) |
| where the 7 hits jump | chord > 0.6 first at rung 11 (a = 3.36) for starts 7, 33; at rung 12 (a = 4) for 13, 29, 35, 40, 41; chord at a = 2.83 is 0.516–0.525 in all seven | "last one or two rungs, 0.52 → 0.618" ✓ |
| rungs on cap by rung (a = 4 ladder) | 50, 50, 50, 49, 39, 14, 2, 0, 0, 0, 0, 0 of 50 (a = 0.59 … 4) | — |
| wall | 50 starts, t_s 1 090 … 1 615 s (median 1 362 s), Σ t_s = 19.2 h; 18:54 → 23:53 = 4.98 h wall on 4 processes | "4.8 process-hours" ✗ (SF-2) |
| C gauss0.5, N = 120 (records.jsonl) | 50/50 at nit = 8 000 (cap); excess 2.29e-10 … 3.78e-10, median 2.97e-10; gmax 1.8e-6 … 1.1e-5, median 3.8e-6 | "2.3–3.8e-10" ✓; "|grad|max ~1e-5" (M-2) |
| ratio of median excess C / F1s2 | 7.2 | "seven times closer" ✓ |

The three ladders are the same computation up to the target: rungs 1–4 of the a = 1 ladder and rungs 1–8 of the a = 2
ladder are bitwise identical to the first rungs of the a = 4 ladder (50/50), so the a = 1 and a = 2 "ends" are rungs 4 and
8 of the a = 4 ladder and the cap counts 199/200, 254/400, 254/600 count the same rung optimisations up to three times
(M-5). summary.json and analyse_output.txt are identical to each other and to the above.

Paper paragraph (f1s.tex, "Control F1s2"): 0/50, 0/0/7, 3.2–5.2e-11, C 2.3–3.8e-10, chord 0.45–0.49, 41/50 cap, gtol 0/50,
7–11 negative eigenvalues, lowest −2e-7, +1.3e-8 vs +36, 0.52 → 0.618 at a = 2.8 → 4: all reproduced. Abstract (lines
83–85) and bullet (341–343): counts reproduced; wording items B-1, B-3.

## 2. C's premise (task 2)

- `../PREREG.md` (round 1) registers C1 as "≥ 90 % of starts reach the 600-cell **energy** within 1e-8 relative";
  `C/analyse.py` counts `|E − E600|/E600 ≤ 1e-8` and nothing else; `C/records.jsonl` has keys {N, kernel, start, E, gmax,
  nit, msg} — no coordinates, no chord. So C1 was energy-only by registration and by code, and "C reached the 600-cell in
  50/50 starts at a = 0.5" (F1s/PREREG.md line 13, F1s2/PREREG.md line 12) was indeed an energy statement. The correction
  of the premise is right and the gates/counts are unaffected by it.
- "C1 at a = 0.5 cannot tell the 600-cell from states 4e-11 above it": correct as a statement about the criterion (the
  F1s2 states pass it at 3.2–5.2e-11 with chord 0.45–0.49; C's own states passed it at 2.3–3.8e-10).
- **What F1s2 did not do is measure C's states** (B-1): the F1s2 a0 states come from C's *gauss4* starts (seeds 420000 + s),
  F1s's numerics (mean-subtracted long-double E_sub, ftol = 0, 100 000 iterations), not from C's gauss0.5 starts (seeds
  120000 + s), C's energy and C's 8 000-iteration cap. C's states and F1s2's states are different points produced by
  different optimisations; the sentence "none of those [C's] states is the 600-cell" is an inference by analogy, not a
  measurement. To settle it I re-ran C's own `minimise()` (run_C.energy_grad, L-BFGS-B, maxiter 8000, ftol 1e-17, gtol
  1e-10, maxcor 30) from C's gauss0.5 starts with the coordinates kept (`c_gauss05_rerun.py`): all 50 starts, 8 000 iterations each (all on the cap, as in C), energies 2.22e-10 … 3.85e-10 above E_600(0.5) (C's records: 2.29 … 3.78e-10; my energies differ from C's recorded ones by ≤ 4.3e-11 relative, median 1.0e-11, no bitwise match — a different floating-point path on this machine today, as F1/RESULTS.md found for a = 1, 2), gmax 1.7e-6 … 1.5e-5, **min chord 0.393 … 0.459 (median 0.434), chord hits 0/50**, energy-only hits 50/50 (`c05_summary.txt`). C's a = 0.5 energy-hits are therefore not the 600-cell, and are further from it in chord than F1s2's states (0.45–0.49). So the
  conclusion is right, but in the record it has to be either a measurement (this one, or the authors' own) or stated as
  what it is: "F1s2's states, which pass C1 by a 7× wider margin, are not the 600-cell; C1 is non-discriminating at
  a = 0.5; C's states were not measured."
- "C recorded no coordinates and no minimum chord for N = 120" (RESULTS.md line 22; DEVIATIONS item 4 "no coordinates or
  chords at N = 120"; f1s.tex "C recorded no coordinates") is false for gauss1: `C/polish_gauss1_coords.json` records
  min chord 0.497 and 0.504 for N = 120 gauss1 starts 0 and 1 (cited in C/RESULTS.md and paper Sec. C). True for gauss0.5
  (SF-4).
- Earlier record searched for "reach"/"600-cell" tied to a = 0.5, gauss0.5, soft Gaussian: round-1 abstract line 47 already
  says "reaches its *energy* (to 1e-8)" — nothing to correct there, but version 5 appended "(version 5 shows that for the
  soft Gaussian those energy-hits are not the 600-cell)", which is B-1; Sec. C bracket (lines 151–153) is correctly worded
  ("it says nothing about the structure at a = 0.5"); round2.tex F1 paragraphs (lines 3, 51–55) use the chord criterion
  and need no change; F1s/PREREG.md line 13 left frozen with F1s/DEVIATIONS item 5 (fine, but item 5 itself carries B-1);
  F1s/RESULTS.md last paragraph correctly says "the a = 0.5 states [of F1s2] are 6-designs … not the 600-cell either"; the
  external review file (docs/designs/EXTERNAL_PEER_REVIEW_paperV_v3_2026-10-17.md line 126) repeats the premise and is a
  third party's text, not to be edited. No other uncorrected dependence found.

## 3. Post-hoc diagnostics (task 3; `diag.py`, `diag_out.txt`)

- Gegenbauer weights at a = 0.5 by own code: c_k/c_0 = 1, 0.48, 0.12, 1.9e-2, 2.4e-3, 2.4e-4, 2.0e-5, 1.4e-6, 8.8e-8,
  4.9e-9, 2.4e-10, 1.1e-11, 4.6e-13, … ✓. Moments by own Chebyshev-II recurrence in long double agree with `moments.py` to
  < 1e-12 on all 50 states. Per-degree excess, median over 50: k = 8: +2.7e-9, 9: +2.4e-8, 10: +8.8e-8, 11: +9.2e-9, 12:
  −1.1e-9; total +1.21e-7 = 4.1e-11 relative; degrees 9 + 10 carry 91 % (median) ✓.
- "All 50 are spherical 6-designs (M_k < 1e-9, k ≤ 6)": true at that threshold (50/50), but M_6 = 1.5e-10 … 8.6e-10 over the
  50 states against 1.0e-9 … 4.7e-9 for ten F1s a0 = 0.25 states, i.e. a factor ~5, straddling the threshold; at threshold
  1e-10 all 50 are 5-designs. "Moved the resolved degree up by one" is a threshold crossing, not a qualitative change (SF-5).
- Analytic Hessian (F1s3 `grad_hess`, 480 × 480 projected): a0 states 0–4: negative eigenvalues (< −1e-10) 9, 11, 8, 7, 8;
  lowest −1.40e-7, −1.96e-7, −9.80e-8, −1.54e-7, −1.20e-7; |g| 1.8, 2.3, 1.3, 1.9, 1.3e-6; max 36.0; 120 zero modes
  (radial) — identical to moments_output.txt ("7–11", "−1.0e-7 … −2.0e-7" rounds −9.8e-8, M-7).
- 600-cell at a = 0.5: |g| 5.3e-14, 0 negative, 126 modes with |w| < 1e-10 (lowest −1.9e-15), then 1.29e-8 (at least
  10-fold degenerate: w[126..135] all 1.3e-8), max 36.0 ✓. The six SO(4) orbit tangents (A x_i for a basis of so(4)) have
  rank 6, |H T|/|T| = 6e-15 and lie entirely in the 126-dimensional null space (projection norm 1.000000), so 126 = 120
  radial + 6 rotations is verified, and "strict local minimum modulo rotations" is numerically justified: the softest
  non-symmetry curvature 1.29e-8 is five orders above the eigenvalue noise (~36 × 1e-16 × √480 ≈ 1e-13).
- For comparison, not in the authors' text: the 600-cell at a = 0.25 has 0 negative eigenvalues, 126 null modes, then a
  16-fold 1.1e-11, then 2.7e-10 (max 27.9). So the softest curvature at the target rises by a factor ~1 200 from a = 0.25
  to 0.5, while the L-BFGS-B stall/cap height rises by 34 (1.2e-12 → 4.1e-11). This is the quantitative content of
  "character of the stall", and the authors' comparison (design strength ± 1, SF-5) is the weaker one.

## 4. Why the a0 = 0.5 runs ended (B-2; `cont.py`, not registered, reviewer's code)

At a = 0.25 all 150 F1s a0 runs ended on the one-ulp relative-reduction test (the floor). At a = 0.5, 41/50 ended on the
registered 100 000-iteration cap and 9/50 on the ulp test. From the recorded a0 state of start 0 (cap; excess +1.210e-7,
chord 0.4692):

| continuation | iterations | excess over E_600(0.5) | chord | rate | end state |
|---|---|---|---|---|---|
| F1s's own objective (E_sub long double, ftol = 0, gtol 1e-10) | 5 000, ended on the cap, ulp test did not fire | 1.210e-7 → 1.198e-7 | 0.4692 → 0.4681 | 2.4e-13 / iteration = 34 ulp of E_sub (7.1e-15) | gmax 4.4e-7 |
| 600-cell-shifted long-double objective (floor ~1e-18) | 20 000, cap | 1.210e-7 → 1.148e-7 | 0.4692 → 0.4567 | 3.1e-13 / iteration, steady (per 2 090 evaluations: −0.5, −0.7, −0.5, −0.8, −1.1, −0.9, −0.5, −0.5, −0.4, −0.3e-9) | 6 negative eigenvalues, lowest −4.7e-8; M_6 3.0e-10, M_7 3.4e-8 |
| trust-region Newton (F1s3 `tr_newton`, a = 0.5) | 300 | 1.210e-7 → 1.074e-7 | 0.4692 → 0.4779 | ~4.5e-11 / iteration, ρ oscillating | 26 negative eigenvalues, lowest −1.6e-6, |g| 2.0e-5 |

The F1s-objective continuation descends at the same rate as the floor-free one: at a = 0.5 the floor is not binding for a
cap-ended start; the run was cut by the registered cap while descending at ~30 ulp per iteration. (At a = 0.25 the review
found 14 ulp per iteration with 1.2 % sub-ulp iterations, which is why the ulp test fired there.) Consequences for the text:
RESULTS.md "the same phenomenon as F1s at a = 0.25 occurs at a = 0.5, one scale up", "the a = 0.5 energy is still blind to
the geometry at the 1e-10 level, where double-precision L-BFGS-B stalls", "for the same reason (no run converged; the
softest curvature at the target is 1e-8)", and the paper's "the degeneracy reading of F1s is extended to a = 0.5" describe
41 cap-ended runs as floor stalls. What the records support: after 100 000 iterations no a0 = 0.5 state is the 600-cell,
none has converged, and a cap-ended state keeps descending at ~3e-13 per iteration (the chord moving away from 0.618 in
the L-BFGS continuations, towards it under Newton); whether a longer double-precision run reaches the 600-cell at
a = 0.5 is untested. At the observed rate the remaining 1.1e-7 would take of order 4e5 iterations if the rate held, which
it does not have to; the 9 ulp-test starts show the floor is reached in the same excess range (3.2–5.2e-11), so the
likely outcome is a floor stall at ~3e-11 as at 0.25, but that is a prediction, not a result of F1s2. The optional check
of task 5 ("open at a = 0.5 exactly as at a = 0.25"): the Newton probe at a = 0.5 crawls (−1.4e-8 in 300 iterations, 26
negative eigenvalues at the end, chord 0.478) as it did at 0.25; the sentence is supported for Newton and for the shifted
L-BFGS, but the mechanism of the registered stop is different (cap vs floor), so "exactly as" should go.

## 5. The reading and the ladder (task 4)

- B-3, registered reading. PREREG.md: "If it fails: the degeneracy explanation is incomplete." The prediction (a0 ≥ 45/50
  and three gates) failed at the a0 stage. The F1s explanation, as quantified in F1s/RESULTS.md and in F1s2/PREREG.md
  ("the Gegenbauer coefficients … fall below 4e-10 of c_0 for k ≥ 8" at 0.25; "where the kernel still resolves the target"
  at 0.5; weights above degree 7 1e-6 vs 4e-10), predicted that a0 = 0.5 selects the 600-cell; it did not. That is the
  registered outcome "incomplete" in its plain sense, independent of the C premise: the explanation lacked the statement
  that the relevant scale is the double floor / cap against the degree ≥ 9 weights and the 1e-8 softest curvature at the
  target. RESULTS.md and DEVIATIONS item 4 disclose that the registered reading "is replaced"; f1s.tex and CLAIM-134 do not
  mention the registered reading at all and state only "extended to a = 0.5, not refuted". Required: state the registered
  reading, say that it applies (the explanation as quantified in the registration was incomplete), and then give the
  post-hoc completion as such. "Not refuted" is fine; "extended" is the authors' completion and must be labelled post hoc.
- "The ladder carries nothing from a0" (f1s.tex; RESULTS.md "carries no advantage from a0 = 0.5") and "7/50, in line with
  F1's 6/50 and C's gauss4 6/50 from random starts" (SF-1): (i) the same 50 starts were run by F1s with the same numerics
  from a0 = 0.25 and gave 8/50 at seeds {7, 15, 19, 32, 35, 40, 41, 46}; F1s2's seven are {7, 13, 29, 33, 35, 40, 41}: four
  in common, hypergeometric P(≥ 4 | 50, 8, 7) = 0.0085, against 0 in common with F1's six and 0 with C's six. The a = 4
  outcome of the ladder is therefore start-dependent through the ladder (the ladders from 0.25 and 0.5 run the same rungs
  from a = 0.5 up, from different a = 0.5 states), so "carries nothing" is too strong; "carries no advantage" is right.
  (ii) The direct comparator F1s (same starts, same numerics) is omitted from the sentence. (iii) The authors' own F1
  section rates C's 6/50 a low draw (fresh plain starts 38/140 = 27 %, restarts 1 916/5 790 = 33 %, Fisher p = 0.0012);
  7/50 against those: p = 0.08 and p = 0.004. "In line with random starts" compares with the draw the authors have
  themselves disowned; against the representative plain rate the ladder end is below it, as F1b found.
- The a0 criterion (M-6): PREREG registers F1's strict chord criterion (1e-6) at a0 = 0.5, whereas F1s relaxed it at a0 to
  ≥ 0.61 because the floor limits position accuracy. At a = 0.5 the softest curvature at the 600-cell is 1.3e-8 and the
  floor 7e-15, so a run converging to the 600-cell on the floor could sit ~1e-3 away along the softest mode: the strict
  criterion could not have been met by construction. It does not matter here (max chord 0.493; the relaxed criterion also
  gives 0/50), but RESULTS should say so.
- "Not claimed" lines: adequate, with one addition needed after B-2: "that a longer or floor-free run at a = 0.5 would not
  reach the 600-cell" (it was not tested, and the continuation descends).
- Disclosure (DEVIATIONS item 2) vs timestamps: records 1–12 written 19:19:12 … 20:12:07, record 13 at ~20:33, so "12/50 at
  about 20:20" ✓; last record and run.log 23:53:13, done.txt 23:53:13; analyse_F1s2.py 23:55:51 = commit d54b550,
  summary.json/analyse_output.txt 23:55:52 (the fix was committed one second before the evaluator wrote its output —
  consistent with "committed before the rerun"); moments_output.txt 23:57:39; RESULTS.md 23:59:19, commit e2ae01e
  23:59:49. run.log carries no timestamps, so the "first five and last three lines" claim is checked by content: the first
  five lines of run.log are "evaluator check passed" and starts 2, 3, 1, 0; the last three are 47, 48, 49 — seven starts,
  a0 chords 0.4652 … 0.4894 = the quoted "0.465–0.489"; "eight starts" would include start 5 (0.4905) and give 0.465–0.491
  (M-3). RESULTS.md's disclosure paragraph is consistent with DEVIATIONS.
- Timeline of the registration: f28e6fd 12:02:12 (PREREG, run_F1s2.py, analyse_F1s2.py, launch.sh); F1s done.txt 18:53:24;
  first F1s2 record 19:19:12 with t_s = 1 497 s → start ≈ 18:54:15 ✓; `git diff f28e6fd HEAD` on run_F1s2.py and PREREG.md
  is empty, on analyse_F1s2.py it is the one-line `default=` converter ✓.

## Items

### Blocking

- **B-1 — "none of those states is the 600-cell" asserts a measurement that was not made.** F1s2 measured its own 50
  a0 states (C's gauss4 seeds, F1s numerics, 1e5 iterations), not C's 50 gauss0.5 states (seeds 120000 + s, C's energy,
  8 000 iterations, no coordinates kept). Wrong text: `paper/exciton_fluid_gated_V.tex` line 48 "(version~5 shows that for
  the soft Gaussian those energy-hits are not the 600-cell)"; line 84 "and none of those states is the 600-cell either";
  lines 342–343 "and none of those states is the 600-cell"; `paper/exciton_fluid_gated_V_f1s.tex` "F1s2 measures the
  structure and finds none of those energy-hits is the 600-cell"; `F1s2/RESULTS.md` line 25 "whether those states were the
  600-cell was never measured. F1s2 measures it with the F1/F1s criterion"; `F1s2/DEVIATIONS.md` item 4 "F1s2 shows
  (RESULTS.md) that those energy-hits are not the 600-cell"; `F1s/DEVIATIONS.md` item 5 "F1s2 … finds those a = 0.5
  energy-hits are not the 600-cell (0/50 by chord)"; `LEDGER.md` CLAIM-134 "F1s2 shows those energy-hits are not the
  600-cell". Correct text: "F1s2's a = 0.5 states, which pass C1 by a seven times wider margin, are not the 600-cell, so C1
  at a = 0.5 does not test structure; C's own states were never measured" — or cite a measurement: C's optimiser re-run
  from C's gauss0.5 starts with coordinates kept gives min chord 0.393 … 0.459 in 50/50, chord hits 0/50, energy hits 50/50 at 2.2–3.9e-10 (this review,
  `c_gauss05_rerun.py`; reproduces C's recorded energies to ≤ 4.3e-11 relative, not bitwise).
- **B-2 — "stalls" / "the same phenomenon as F1s" at a = 0.5: 41/50 a0 runs ended on the registered 100 000-iteration cap
  while descending; a 5 000-iteration continuation on F1s's own objective descends 1.2e-9 further at 34 ulp per iteration
  without the ulp test firing, and the floor-free continuation descends at the same rate (Sec. 4).** Wrong text:
  `F1s2/RESULTS.md` line 33 "So the same phenomenon as F1s at a = 0.25 occurs at a = 0.5, one scale up: every start ends at
  the 600-cell's energy … in a state that is not the 600-cell and has not converged"; line 73 "the a = 0.5 energy is still
  blind to the geometry at the 1e-10 level, where double-precision L-BFGS-B stalls"; line 75 "for the same reason (no run
  converged; the softest curvature at the target is 1e-8)"; `paper/exciton_fluid_gated_V_f1s.tex` "none converged (41/50
  on the 1e5-iteration cap, gtol reached 0/50)" is correct but "the degeneracy reading of F1s is extended to a = 0.5" and
  the abstract's "fails the same way" are not: at a = 0.25 the runs ended on the floor (150/150), at a = 0.5 on the cap
  (41/50). Correct text: "At a = 0.5 the a0 stage is cap-limited: 41/50 ended on the registered 100 000-iteration cap
  (9/50 on the one-ulp test), 3.2–5.2e-11 above E_600, chord 0.45–0.49, gtol never reached; a continuation of a cap-ended
  state keeps descending at ~3e-13 per iteration (not tested beyond 20 000 further iterations). Whether a longer run at
  a = 0.5 reaches the 600-cell is untested; the registered test shows that 1e5 L-BFGS-B iterations do not." The "Not
  claimed" list must add "that a longer or floor-free run at a = 0.5 would not reach the 600-cell".
- **B-3 — the registered reading of a failure is replaced without being stated in the paper and ledger.** PREREG.md: "If
  it fails: the degeneracy explanation is incomplete." `paper/exciton_fluid_gated_V_f1s.tex` ("So the degeneracy reading of
  F1s is extended to a = 0.5, not refuted") and `LEDGER.md` CLAIM-134 ("Reading: the soft-kernel degeneracy explanation
  is extended to a=0.5, not refuted") give only the replacement; `F1s2/RESULTS.md` line 73 ("is therefore not refuted by
  F1s2; it is extended") states the registered reading above it but then argues it away through the C premise. The
  registered reading applies on its own terms: the explanation as quantified in F1s/RESULTS.md and F1s2/PREREG.md (weights
  above degree 7, 4e-10 at 0.25 vs 1e-6 at 0.5, "where the kernel still resolves the target") predicted that a0 = 0.5
  selects the 600-cell, and it does not. Required text (paper, ledger, RESULTS): "Registered reading for a failure: the
  degeneracy explanation is incomplete. It applies: the explanation as quantified at registration predicted that a = 0.5
  resolves the target; it does not. Post hoc, the missing element is the floor/cap against the degree ≥ 9 weights and the
  1e-8 softest curvature at the target, which extends the picture to a = 0.5 rather than refuting it." The DEVIATIONS item
  4 wording ("replaced … by the reading the records support") must also be changed to "completed post hoc".

### Should fix

- **SF-1 — "7/50, in line with F1's 6/50 and C's gauss4 6/50 from random starts" and "the ladder carries nothing from a0"**
  (`f1s.tex`; `RESULTS.md` lines 49–50). Add F1s's 8/50 on the same starts and numerics; state the overlap (4 of 7 hits at
  F1s's hitting seeds 7, 35, 40, 41; P = 0.0085) and drop "carries nothing" for "carries no advantage"; replace the
  comparison with C's 6/50 (a low draw by the authors' own F1 section) with the representative plain rates 38/140 and
  1 916/5 790 (7/50 against them: Fisher p = 0.08 and 0.004), i.e. the ladder end at a = 4 is at or below plain restarts, as
  F1b found.
- **SF-2 — "4.8 process-hours"** (`RESULTS.md` line 4). It is 4.98 h wall on 4 processes; Σ t_s = 19.2 process-hours.
- **SF-3 — a = 4 ladder table** (`RESULTS.md` line 45): misses "1.05e-3 … 1.12e-3" → 8.90e-4 … 1.12e-3 (18 of 43 below
  1.05e-3); miss chord "0.501 … 0.527" → 0.501 … 0.530 (start 14: 0.5301).
- **SF-4 — "C recorded no coordinates and no minimum chord for N = 120"** (`RESULTS.md` line 22; DEVIATIONS item 4; f1s.tex
  "C recorded no coordinates"): false for gauss1 (`C/polish_gauss1_coords.json`: min chord 0.497, 0.504, starts 0, 1,
  cited in C/RESULTS.md and paper Sec. C). Write "for gauss0.5 at N = 120".
- **SF-5 — "6-designs … moved the resolved degree up by one"** (`RESULTS.md` lines 57–60; f1s.tex "6-designs (5-designs at
  0.25)"): M_6 is 1.5e-10 … 8.6e-10 at a = 0.5 against 1.0e-9 … 4.7e-9 at 0.25, a factor ~5 across the 1e-9 threshold; at
  1e-10 all 50 are 5-designs. State the M_6 values instead of the design label, and give the curvature comparison that
  does carry the point: the 600-cell's softest non-symmetry curvature is 1.1e-11 (16-fold) at a = 0.25 and 1.29e-8 at
  a = 0.5 (Sec. 3), a factor 1 200, against a cap/stall height that rose by 34.
- **SF-6 — "68 883–99 999 iterations"** (`RESULTS.md` line 31) → 68 883–99 578 iterations (nfev 71 796–103 795); 99 999
  occurs nowhere.

### Minor

- **M-1** `RESULTS.md` line 45 "−3e-16 (7 hits)" → −3.1e-16 … +3.1e-16 (three negative, two zero, two positive).
- **M-2** `RESULTS.md` line 22 C's "|grad|max ~1e-5" → 1.8e-6 … 1.1e-5, median 3.8e-6 (C/RESULTS.md says ~3e-6).
- **M-3** `DEVIATIONS.md` item 2 "eight starts … 0.465–0.489": the first five lines of run.log include "evaluator check
  passed", so seven starts (2, 3, 1, 0, 47, 48, 49) give 0.465–0.489; eight would give 0.465–0.491. Make the count and the
  range agree.
- **M-4** "50 starts (C's seeds)" (f1s.tex; RESULTS table "C: 50/50"): the seeds are C's gauss4 seeds (= F1's and F1s's
  a = 4 starts), not C's gauss0.5 starts; the a0 comparison with C's 50/50 is unpaired. Say "C's gauss4 seeds, as F1 and F1s
  at a = 4".
- **M-5** The three ladders share their first rungs bitwise (rungs 1–4 and 1–8 of the a = 4 ladder); the cap counts
  199/200, 254/400, 254/600 count the same optimisations up to three times, and the a = 1 and a = 2 ends are rungs 4 and 8
  of the a = 4 ladder. One sentence in RESULTS.
- **M-6** The registered strict a0 chord criterion (1e-6) is unattainable at a = 0.5 in double precision even for a run
  converging to the 600-cell on the floor (softest curvature 1.3e-8, floor 7e-15 → ~1e-3 along the softest mode); F1s's
  relaxed criterion (≥ 0.61) also gives 0/50 (max chord 0.493). Say so next to the 0/50.
- **M-7** "lowest −1.0e-7 … −2.0e-7" is −9.8e-8 … −1.96e-7 (rounding; fine as is, or write −1e-7 … −2e-7).
- **M-8** `RESULTS.md` line 73 "the a = 0.5 energy is still blind to the geometry at the 1e-10 level": the per-degree table
  three lines above says the excess is 4e-11 relative and the energy resolves it at 1.2e-7 absolute; "blind at the 1e-10
  level" is a relative/absolute mix. Write "4e-11 relative (1.2e-7 absolute, degrees 9–10)".
