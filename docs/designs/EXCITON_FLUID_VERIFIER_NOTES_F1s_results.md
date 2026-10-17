# F1s verifier notes: gate counts, the stall mechanism, Hessian, moments, timeline, claims (hostile referee, 2026-10-17)

Scope: `exploration/exciton/three_d/F1s/` at d7b4b2e (PREREG.md frozen d4740dd, run_F1s.py, analyse_F1s.py with the two
post-run fixes bd21574 and 3a79638, launch.sh, DEVIATIONS.md, RESULTS.md, summary.json, analyse_output.txt, moments.py,
moments_output.txt, records/*.json (150), logs/), the F1 context (`F1/records_N120.jsonl`, `F1/RESULTS.md`,
`F1/supp_hessian.{py,log}`, `../PREREG_round2.md` section F1), `C/run_C.py`, the external review
`docs/designs/EXTERNAL_PEER_REVIEW_paperV_v3_2026-10-17.md` (recommendation 2, Weakness B), LEDGER.md CLAIM-133 (line 962),
`paper/exciton_fluid_gated_V_f1s.tex`, the version-5 sentences of `paper/exciton_fluid_gated_V.tex` (abstract 77–80, bullet
329–333) and the bracketed version-5 insertion in `paper/exciton_fluid_gated_V_round2.tex` (43–46), and `F1s2/PREREG.md`
(read only; nothing under F1s2/ was run or touched). Nothing in the repository was edited except this file. Scratch scripts in
the session scratchpad under `f1srev/`: `repro.py` (gate counts, own 600-cell, energies from the stored coordinates;
`repro_out.txt`), `exp3.py`/`exp3b.py`/`exp3c.py`/`exp3d.py` (stall mechanism; `exp3_*.txt`, `exp3b_out.txt`,
`exp3c_*.txt`, `exp3d_a1_s0.txt`), `hess.py` (own Hessian, two methods, three step sizes; `hess_out.txt`), `mom.py`
(Gegenbauer moments, own recurrence; `mom_out.txt`). All single-process, none under F1s2/.

**Verdict: the registered gate verdicts (F1s-a 0/150, F1s-b 0/0/8) are reproduced exactly and the frozen code precedes the
first record, but the scientific reading built on them is not supported by what was run and must not be deposited as
written.** Two statements are wrong, not merely overstated: (B-1) "E_sub stopped changing in double", "this is a property of the
a = 0.25 landscape, not of ... the floating-point floor of E", "not a floating-point effect" (RESULTS.md:7, :42–43;
f1s.tex:22; round2.tex:45–46; bullet 331–332): the a0 stage stopped because L-BFGS-B's relative-reduction test with
factr = 0 fires at the *first* iteration whose decrease is below one ulp of E_sub (3.55e-15); from the recorded a0 state the
same optimiser on the same energy, with the float64 floor removed by subtracting the 600-cell value (f = E_sub − E_sub,600 in
long double, cast to double), continues to descend at a median 4.8e-14 per iteration (14 ulp of E_sub) and lowers the excess
over E_600 from 6.1e-9 to 4.1e-9 in 40 000 iterations without converging (gmax 6e-8, min chord 0.412 → 0.427; the start-0
records of the other two targets: 7.0 → 4.4e-9 with chord 0.376 → 0.400, and 4.9 → 2.8e-9 with chord 0.388 → 0.446). The stall is a
floating-point floor; the landscape degeneracy is why the per-iteration decrease is so small that the floor is reached 1e-12
above the minimum. Both are true at once; the document presents them as alternatives and picks the wrong one. (B-2)
"the reviewer's hypothesis is refuted" (RESULTS.md:20, f1s.tex:20, CLAIM-133, PREREG.md:45): the reviewer's hypothesis is
that an *accurately converged* a0 state (his criterion: gradient norm < 1e-12) lies at the 600-cell; F1s produced no
converged state (gradient 1e-8 to 1e-7, 20–40 negative Hessian eigenvalues, by the authors' own numbers and mine), so the
hypothesis was not tested. What F1s shows is that the reviewer's proposed *remedy* (mean subtraction, no relative-energy
termination) does not produce a converged state in double precision; that is a real and useful negative, and the registered
gate failed, but "refuted" is not available. Consequently (B-3) the withdrawal of the versions 1–4 explanation is the wrong
way round: F1s *confirms* that the stall height is set by the floating-point floor of the energy (floor lowered 256×, stall
lowered 25×, from 3.0e-11 to 1.2e-12 relative), and what is new is that lowering the floor does not reach the 600-cell
because the landscape above degree 7 is nearly flat. Everything else — counts, energies, chords, seeds, Hessian signs,
moments, timeline — checks out, with the should-fix and minor items below.

## 1. Reproduction of the gates and headline numbers (`repro.py`, does not import analyse_F1s.py)

600-cell built independently as the closure of the binary icosahedral group under quaternion multiplication from three
generators (120 unit quaternions; min chord 0.6180339887498947 = 2 sin(π/10); inner-product spectrum identical to
`C/run_C.py:cell600()`). Energy convention Σ_{i<j} exp(−a |x_i − x_j|²) with chordal distance on normalised rows.

| a | E_600(a), own (double) | own, long double | `R.energy(cell600)` | rel. diff |
|---|---|---|---|---|
| 0.25 | 4444.919131724306 | 4444.919131724306 | 4444.919131724306 | 0 |
| 1 | 1489.938884776862 | same | same | 0 |
| 2 | 583.504518813887 | same | same | 0 |
| 4 | 181.711400837132 | same | same | 3e-16 |

Gate counts from the stored coordinates (`y_a0`, `y_end`, rows normalised, energies and min chords recomputed by me; the
stored `a0.E`, `a0.min_chord`, `rungs[-1].E`, `rungs[-1].min_chord` agree with my recomputation to 4.1e-16 relative in
energy and exactly in chord, all 150 records):

| a | n | F1s-a basin (E 1e-8 and chord ≥ 0.61) | a0 strict (chord 1e-6) | F1s-b end (F1a criterion) | end, E-only | F1 paired hits | F1 E-only |
|---|---|---|---|---|---|---|---|
| 1 | 50 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 50 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 50 | 0 | 0 | 8 | 8 | 6 | 6 |

Identical to summary.json / analyse_output.txt. Seeds: all 150 records carry `seed = 1000·120 + s + 100000·index(kernel)`
with index(gauss1/2/4) = 1/2/3 (seeds 220000+s, 320000+s, 420000+s), and the F1 record of the same (a, start) carries the same
seed (150/150); the start is `default_rng(seed).normal(size=(120,4))` in both scripts (`run_F1s.py:101–102`,
`run_F1.py:118–120`), so the starts are F1's. Hitting seeds at a = 4: F1s {7, 15, 19, 32, 35, 40, 41, 46}, F1 {9, 10, 17, 20,
46, 49} — seed 46 is common to both (RESULTS.md:45 says "different hitting seeds"; MINOR-2).

Headline numbers (task 2), recomputed from the coordinates in long double:

| quantity | my value | RESULTS.md |
|---|---|---|
| a0 excess over E_600(0.25), relative, 150 starts | min 8.23e-13, median 1.19e-12, max 1.83e-12 (absolute 3.7e-9 .. 8.1e-9) | 0.8–1.8e-12, 4–8e-9 ✓ |
| F1 a0 rung excess (`homotopy.rungs[0].E`, 150 ladders) | min 1.94e-11, median 2.99e-11, max 5.22e-11 | — |
| F1 seed-0 stall (`supp_hessian.log` E = 4444.919131868293) | 3.24e-11 | 3.2e-11 ✓ |
| ratio of medians F1 / F1s | 25.2 (worst-case ratio min F1 / max F1s: 10.6) | "25×" ✓ |
| a0 min chord | min 0.329, median 0.399, max 0.434 | 0.33–0.43, median 0.40 ✓ |
| a0 iterations / gradient evaluations | nit median 46 770 (31 216–64 097); nfev median 49 812 (33 257–68 196) | ✓ |
| stop messages | 150 × "CONVERGENCE: RELATIVE REDUCTION OF F <= FACTR*EPSMCH"; one run per start (no restart) | ✓ |
| a0 gmax, 150 starts | min 6.5e-9, median 5.3e-8, max 1.4e-7 (start 0: 1.7e-8 / 9.3e-8 / 2.6e-8) | start-0 values ✓ |
| wall per start / total | median 693 s; 30.0 h | ✓ |
| misses at the ladder end: rel. excess median, chord median | a=1: 2.1e-8, 0.496; a=2: 7.5e-6, 0.514; a=4: 1.0e-3, 0.520 | 2e-8/7e-6/1e-3, 0.50–0.52 ✓ |
| ulp of E_sub (−22.459) / of E (4445) | 3.55e-15 / 9.09e-13; relative to E_600: 8.0e-19 / 2.0e-16 | PREREG "~200× lower" (actual 256×) |
| rungs stopped by the 8000-iteration cap | 1292 of 1800 rungs; 7–10 per ladder (ladders of 8/12/16 rungs) | not mentioned (SF-3) |

## 2. The stall mechanism (task 3; `exp3.py`, `exp3b.py`, `exp3c.py`, `exp3d.py`, record N120_a1_s0 unless stated)

**What scipy does with ftol = 0.** `minimize(..., method="L-BFGS-B", options={"ftol": 0})` passes `factr = ftol/eps = 0`
(`scipy/optimize/_lbfgsb_py.py:336`, scipy 1.18.1). The test in the L-BFGS-B driver is `(f_old − f) ≤ epsmch·factr·max(|f_old|,
|f|, 1)`, so with factr = 0 it fires at the first iteration with `f_old − f ≤ 0`, i.e. at the first accepted step whose energy
decrease is below one ulp of f (the line search cannot accept an increase, so in practice `f == f_old` in double). It is a
single-iteration event, not a test that the descent is exhausted. Empirically: L-BFGS-B restarted from the recorded `y_a0`
on the F1s objective (E_sub in long double cast to float64, ftol = 0, gtol = 1e-10) stops after **2 iterations** with the same
message; the f sequence is −22.459007229514508, then −22.459007229514512 (one ulp lower), then equal → stop.

**Line scan along −g (long double energies; ulp of E_sub = 3.55e-15).** E(y_a0 − s·g) − E(y_a0): −6.9e-18 (s = 1e-6),
−5.2e-18 (1e-5), −3.5e-18 (1e-4), −5.2e-18 (1e-3), −5.2e-17 (1e-2), −1.4e-16 (3e-2), −4.1e-16 (0.1), −8.7e-16 (0.3, the
best), +1.2e-15 (1), +3.8e-14 (3). The whole descent available on the steepest-descent line is 0.25 ulp of E_sub: in float64 it
is invisible (0 ulp at every step except a rounding flip of −1 ulp at s = 0.3). This is the floor interacting with the
landscape: |g|₂ = 6.8e-8 and the largest tangent-Hessian eigenvalue is 27.9 (section 3), so the steepest-descent decrease
|g|²/(2λ_max) ≈ 8e-17 is below the ulp. (A quasi-Newton step in a soft direction can do better, which is why the F1s run went
47 000 iterations before a sub-ulp iteration occurred.)

**Removing the floor without changing the energy.** f = (E_sub,ld − E_sub,600,ld) cast to float64, where E_sub,600 is the
600-cell value; same gradient, same minimisers; the float64 floor on f is now ~1e-24 absolute and the effective floor is the
long-double accumulation error (~1e-18). L-BFGS-B with ftol = 0, gtol = 1e-10 from `y_a0`:

| record | start: excess, gmax, chord | restart on the F1s objective, ftol = 0: iterations to stop, total decrease | best descent on the −g line (ld) | after 40 000 iterations on the shifted objective: excess, gmax, chord | per-point displacement max / rms |
|---|---|---|---|---|---|
| N120_a1_s0 | 6.116e-9, 1.5e-8, 0.4120 | 2, 1 ulp (3.6e-15) | 8.7e-16 = 0.25 ulp | 4.111e-9, 5.8e-8, 0.4267 | 8.9e-2 / 4.0e-2 |
| N120_a2_s0 | 7.004e-9, 1.2e-7, 0.3759 | 4, 10 ulp (3.6e-14) | 1.7e-14 = 5 ulp (s = 0.1) | 4.424e-9, 2.6e-8, 0.4000 | 1.5e-1 / 5.7e-2 |
| N120_a4_s0 | 4.851e-9, 1.8e-8, 0.3883 | 2, 1 ulp (3.6e-15) | 1.1e-15 = 0.3 ulp | 2.755e-9, 3.1e-8, 0.4462 | 1.4e-1 / 6.3e-2 |

(gmax here is at the raw, unnormalised `y_a0`, as `a0.gmax` in the records; analyse_F1s.py's Hessian gmax is at the
normalised point, hence 1.7e-8 / 9.3e-8 / 2.6e-8 — the two differ by the per-point factor 1/|y_i|. The double-precision
gradient is accurate: against a 40-digit mpmath evaluation of the four components of the largest-gradient point it agrees to
6e-15, and against the long-double gradient to 1.4e-14 over all 480 components; `gradcheck.py`. So gtol = 1e-10 was
reachable in principle and simply never reached.)

End states after the 40 000 floor-free iterations (`exp3c.py`, own 360-basis Hessian at h = 1e-5): a1_s0 — 42 eigenvalues
below −1e-8 (lowest −8.5e-8), M_6 6.0e-9, M_7 3.6e-7, M_8 1.4e-4, M_9 0.080; a2_s0 — 25 below −1e-8 (lowest −4.3e-8), M_8
1.2e-4, M_9 0.088; a4_s0 — 28 below −1e-8 (lowest −4.8e-8), M_8 1.4e-4, M_9 0.050. In all three the excess fell by 37–43%,
M_8 fell by a factor 3–5 and M_9 by 20–40%, the minimum chord rose (+0.015, +0.024, +0.058) towards 0.618, and the state is
still a saddle with gradient 3–6e-8: the descent is heading in the 600-cell's direction in the moment sense and is nowhere
near done.

Per-iteration decreases on this objective over the first 3 000 iterations from `y_a0` (exp3b): median 4.8e-14, mean 7.3e-14,
percentiles 1/5/25/75/95/99 = 3.5e-15/6.6e-15/2.2e-14/9.6e-14/2.2e-13/3.8e-13; 35 of 2 999 iterations (1.2%) decrease by less
than one ulp of E_sub, the first being iteration 0; **all 2 999** decrease by less than one ulp of E = 4445 (9.1e-13). So:
on F1's energy every iteration in this regime is a sub-ulp iteration (F1 stalled at 3e-11); on F1s's energy about one
iteration in a hundred is, and with factr = 0 the first one ends the run (F1s stalled at 1.2e-12); with the floor removed the
run continues. The optimiser was stopped by the floor, at a height set by the floor.

**Is the a0 state "converged"?** No, by every measure: gmax 1.5e-8 to 1.4e-7 against gtol = 1e-10 (never reached in any of
the 150 starts) and the reviewer's 1e-12; 20–40 negative tangent-Hessian eigenvalues (section 3); descent continues when the
floor is removed. **Is the landscape degenerate?** Yes: tangent-Hessian spectrum from −1.3e-7 to +27.9 with median 3.5e-6
(600-cell at a = 0.25: 6 zero modes, then +1.0e-6 median, +27.9 max); the energy excess of 5e-9 is spread over a geometric
distance of order 0.2–0.3 (chord 0.40 vs 0.618); on the floor-free objective the descent rate is ~5e-14 per iteration, so
even in exact arithmetic this optimiser would need ≳ 1e5 iterations to remove the excess, if the 600-cell is where the descent
ends — which this review did not settle either (the 300 000-iteration continuation below removes 90% of the excess, reaches
1.3e-13 relative, turns the state into a 7-design with M_8, M_9 falling by factors 50 and 12, and is still a saddle with
chord 0.47). **Conclusion for the deposit:** "landscape degeneracy, not floating point" is not established; what is established is
"floating-point stop whose height is set by the floor, in a landscape so flat (degenerate above degree 7) that a
double-precision quasi-Newton descent cannot resolve its minimum". The reviewer's question (is the converged state the
600-cell?) remains open; the reviewer's remedy is shown insufficient; a second-order or extended-precision method, or the
shifted objective above run to convergence, would be needed to answer it. RESULTS.md:58–59 ("Not claimed ...") already
concedes this, which contradicts "refuted" seven lines earlier.

Long continuation (`exp3d.py`, N120_a1_s0, 300 000 iterations, same shifted objective, 36 min single-core, `exp3d_a1_s0.txt`,
end state analysed in `exp3c_a1_s0_long.txt`): the excess over E_600 falls monotonically from 6.12e-9 to 5.79e-10 (at
100k: 2.55e-9; 200k: 9.6e-10), i.e. the same optimiser on the same energy descends to 1.3e-13 relative — ten times below the
F1s stall and 250 times below F1's — and is still descending (last 10k: −5.8e-11). The minimum chord rises from 0.412 to
0.47 (0.4694 at the end, plateau since 200k); points moved rms 0.16, max 0.31. The Gegenbauer moments move towards the
600-cell's: M_6 4.7e-9 → 2.1e-10, M_7 9.6e-7 → 5.3e-8, M_8 6.8e-4 → 1.4e-5, M_9 0.10 → 8.0e-3 (the 600-cell has all four
zero): the state has become a 7-design to 5e-8 and its k = 8, 9 content has dropped by 50 and 12. It is still a saddle
(32 eigenvalues below −1e-8 at h = 1e-5, lowest −6.2e-8; gmax 7.5e-8) and not the 600-cell. So, with the floating-point
floor removed and nothing else changed, double-precision L-BFGS-B removes 90% of the "degenerate" excess in 3e5 iterations
and moves the configuration towards an 11-design; whether it ends at the 600-cell is not decided by this run, but the
claim that the stall is "not a floating-point effect" is.

## 3. Hessian (task 4; `hess.py`, own central differences of the double-precision gradient)

Two methods: (A) 360-dimensional tangent basis (3 orthonormal tangent vectors per point, as `F1/supp_hessian.py`), h = 1e-3,
1e-4, 1e-5; (B) the 480-dimensional projected Hessian of `analyse_F1s.py:hessian_neg` at h = 1e-4 (reproduces its numbers
exactly: 27 / 40 / 26 negatives below −1e-8, min −3.852e-8 / −1.337e-7 / −4.110e-8, 120 zero modes from the radial
directions).

| state | h | neg < −1e-8 | neg < −1e-9 | lowest | 7th | 30th | 50th | median | max |
|---|---|---|---|---|---|---|---|---|---|
| 600-cell, a = 0.25 | 1e-4 | 0 | — | −2.54e-9 (×6, rotations) | — | — | — | 1.04e-6 | 27.87 |
| a1_s0 a0 | 1e-3 | 145 | 146 | −2.87e-7 | −2.72e-7 | −2.56e-7 | −2.48e-7 | 3.31e-6 | 27.87 |
| a1_s0 a0 | 1e-4 | 28 | 48 | −3.91e-8 | −2.45e-8 | −8.5e-9 | −1.0e-10 | 3.56e-6 | 27.87 |
| a1_s0 a0 | 1e-5 | 22 | 41 | −3.65e-8 | −2.20e-8 | −6.1e-9 | +2.4e-9 | 3.56e-6 | 27.87 |
| a2_s0 a0 | 1e-4 | 40 | 48 | −1.34e-7 | −8.57e-8 | −2.79e-8 | −2.3e-10 | 3.55e-6 | 27.87 |
| a2_s0 a0 | 1e-5 | 40 | 47 | −1.32e-7 | −8.32e-8 | −2.55e-8 | +2.3e-9 | 3.56e-6 | 27.87 |
| a4_s0 a0 | 1e-4 | 27 | 46 | −4.16e-8 | −2.61e-8 | −8.3e-9 | +1.0e-9 | 3.35e-6 | 27.87 |
| a4_s0 a0 | 1e-5 | 23 | 41 | −3.91e-8 | −2.36e-8 | −6.0e-9 | +3.6e-9 | 3.36e-6 | 27.87 |

Noise and bias. The six rotation modes of the 600-cell, exactly zero, come out at −2.54e-9 at h = 1e-4: the central-difference
truncation bias is ≈ −2.5e-9 at h = 1e-4 and ≈ −2.5e-7 at h = 1e-3 (the 145-negative count at h = 1e-3 is pure bias), hence
≈ −2.5e-11 at h = 1e-5; the eigenvalue shift between h = 1e-4 and 1e-5 on the 50 lowest is ≤ 2.6e-9, between 1e-3 and 1e-4
≤ 2.5e-7. Roundoff on the gradient (~1e-14) over 2h gives ~5e-11 at h = 1e-4. So the threshold −1e-8 is above the noise but
sits inside a band of ~40 near-zero eigenvalues (|w| ≤ 1e-8), and the *count* below −1e-8 is h-dependent (28 → 22, 40 → 40,
27 → 23 going from h = 1e-4 to 1e-5). The robust statements are: at least 22 / 40 / 23 eigenvalues below −1e-8 at both step
sizes, lowest −3.7e-8 / −1.3e-7 / −3.9e-8, each more than 1 000 times the h = 1e-5 bias. The conclusion "not minima" holds.
Report it that way (SF-4); and report what the authors' own numbers already show but the text does not say: the gradient was
never within 100× of gtol, so "converged" is not a word that applies to these states (B-2).

## 4. Gegenbauer moments (task 5; `mom.py`, Chebyshev U by recurrence, mpmath for the expansion)

- Expansion e^{z cos t} = (2/z) Σ_{k≥0} (k+1) I_{k+1}(z) U_k(cos t): verified in 30-digit mpmath at z = 0.5, 2, 8 on 13
  angles, truncation K = 40, max error 2e-31, 8e-31, 1e-23. (It is the standard Gegenbauer generating-function identity for
  λ = 1, e^{z cos t} = Γ(λ)(z/2)^{−λ} Σ (k+λ) I_{k+λ}(z) C_k^{(λ)}(cos t); the U_k = C_k^{(1)} are the zonal spherical
  harmonics of S³ ⊂ R⁴, where λ = (d−2)/2 = 1.) Σ_k c_k (k+1) = 1.000000000000000 (the d = 0 value), as it must.
- c_k/c_0 at a = 0.25: 1, 0.25, 3.1e-2, 2.6e-3, 1.6e-4, 8.0e-6, 3.3e-7, 1.2e-8, 3.7e-10, 1.0e-11, 2.6e-13, 5.8e-15, ... ✓.
- M_k ≥ 0: over 200 random 120-point sets min_k M_k = 6.3e-4 > 0; positivity follows from the addition theorem
  (Σ_{i,j} C_k^{(1)}(x_i·x_j) = const·Σ_m |Σ_i Y_{km}(x_i)|²), and M_k = 0 for 1 ≤ k ≤ t iff t-design is Delsarte–
  Goethals–Seidel (Geom. Dedicata 6, 1977), Theorem 5.5 as cited in Cohn–Kumar 2007 (section 6 below). ✓ as used.
- 600-cell: |M_1..M_11| < 5e-16, M_12 = 1.000000000000, M_13..M_19 ≈ 0 (< 4e-15), M_20 = 1: an 11-design, not a
  12-design, with degrees 13–19 also vanishing — exactly Cohn–Kumar's statement (section 6). 24-cell: M_1..M_5 ≈ 0, M_6 = 1
  (a 5-design) ✓. Energy identity E = (N²/2) Σ c_k M_k − N/2 holds to 1e-12 absolute on all configurations tested.
- a0 states (a1_s0, a2_s0, a4_s0, a1_s7): the largest of |M_1..M_5| is 7.4e-12, 1.4e-11, 1.0e-11, 9.1e-12 (M_4 ≈ 3–5e-14,
  M_5 ≈ 0.7–1.4e-11); M_6 = 4.7e-9, 2.5e-9, 2.2e-9, 1.2e-9; M_7 ≈ 1e-6; M_8 = 6.8e-4, 3.8e-4, 3.6e-4, 5.4e-4; M_9..M_12 ≈
  0.09–0.17. So "5-design to 1e-14" (RESULTS.md:37, f1s.tex:30, CLAIM-133) is wrong by three orders: **5-design to 1e-11**
  (4-design to 1e-13); and "M_6 ≈ 2–5e-9" should be 1–5e-9 (MINOR-3).
- Per-k energy contributions (N²/2)c_k(M_k − M_k,600): a1_s0: k8 +1.1e-9, k9 +4.8e-9, k10 +1.4e-10, k11 +4e-12, k12 −5e-13
  (sum +6.117e-9 = direct excess +6.116e-9) ✓; the other three likewise (k9 dominant: +6.2e-9, +4.0e-9, +5.3e-9). Note that the
  dominant harmonic is k = 9 with weight c_9/c_0 = 1.0e-11, not k = 8; "≤ 4e-10" is a true upper bound but the text should say
  "k = 8 and 9, weights 3.7e-10 and 1e-11".
- Does "small weight" imply "flat landscape"? Not by itself, and the document's wording conflates them (RESULTS.md:39–42,
  f1s.tex:32–34). The gradient of E is Σ_k c_k ∇M_k and the low-k pieces are *not* negligible at the a0 state: the largest
  directional derivative of the k-th energy piece over 20 random unit tangent directions is k1 7e-9, k2 1e-8, k3 4e-9, k4
  6e-9, k5 5e-9, k6 6e-9, k7 2e-9, k8 3e-9, k9 9e-10, k10 2e-11 (a1_s0) — all of the same order 1e-9–1e-8, because the
  M_k for k ≤ 5 are small but not zero and their gradients scale as √M_k times large c_k. The a0 state is where these pieces
  balance to a total gradient of 1e-8–1e-7; the *energy* separation from the 600-cell is small because only k ≥ 8 pieces
  differ. What makes the landscape flat is the Hessian (section 3): curvatures between −1e-7 and +4e-6 in the directions
  that matter, against +28 in the stiff ones. The right chain is: low-k pieces → stiff, nearly-design-constrained subspace;
  high-k pieces with weight ≤ 4e-10 → the only terms that distinguish a near-5-design from the 600-cell → curvatures of
  order c_8..9 × O(N²) ≈ 1e-7–1e-6 → descent per quasi-Newton step ≈ g²/λ_stiff ≈ 1e-16–1e-13 → below or near the ulp of the
  energy in double. The document should state the chain through the Hessian numbers rather than through the weights alone.

## 5. Timeline (task 6)

| event | time (2026-10-17, local) | source |
|---|---|---|
| run_F1s.py, launch.sh written | 11:20:23.98 / 11:20:24.00 | mtime |
| PREREG.md written | 11:20:25.58 | mtime |
| freeze commit d4740dd object written | 11:20:36.320 | `.git/objects/d4/740dd…` mtime; commit time 11:20:36 |
| launch.out created (launch.sh started) | 11:20:36.335 | birth/mtime (15 ms after the commit object) |
| first record (N120_a1_s2) | 11:30:24.68 | mtime |
| moments.py written | 11:59:14.98 | mtime; committed e1c5b99 12:00:00 |
| F1s2/PREREG.md committed f28e6fd, quoting F1s's log ("12 of 150 records written") | 12:02:12 | commit |
| last record (N120_a4_s49); logs/run.log last line; done.txt ALLDONE | 18:53:24.73 / 18:53:24.73 / 18:53:24.97 | mtime |
| analyser fix 1 committed bd21574 | 18:56:45 | commit; analyse_F1s.py mtime 18:57:10 (fix 2 edit) |
| analyser fix 2 committed 3a79638 | 18:57:26 | commit |
| moments_output.txt written | 18:57:20.45 | mtime |
| summary.json / analyse_output.txt written | 18:57:39.83 / 18:57:39.85 | mtime |
| RESULTS.md written; results commit d7b4b2e | 19:00:14 / 19:01:06 | mtime / commit |

Checks. (i) The frozen code precedes every record by ≥ 10 min; the launch is 15 ms after the commit object, i.e. the commit
was made first, as RESULTS.md:3 says ("same second"). (ii) Code paths of the two crashes, read in the d4740dd and bd21574
versions of `analyse_F1s.py`: in the frozen version `hessian_neg` is called inside the per-target loop at a = 1.0 (line 58,
`s0 = [...]; if s0: neg, wmin, gmax = hessian_neg(...)`) *before* any `print` and before `json.dump` — the broadcast error
(`F.normalise` returns (N,4), `y + e` with e of shape (480,)) is raised at the first `H[:, i] = ...` line; the gate counters
for a = 1 existed only in memory. In bd21574 the crash is `json.dump(out, open(..., "w"), indent=1)` at line 74, before the
`print("\n".join(lines))` at line 76; `open(..., "w")` creates the file first, so an empty or partial summary.json existed and
DEVIATIONS.md says it was deleted. Both DEVIATIONS statements are consistent with the code. (iii) **But "before any result
was read" (RESULTS.md:1, CLAIM-133, commit messages, f1s.tex:3) is not true of the result.** `run_F1s.py:120–122` prints, for
every start as it finishes, `a0 E=… chord=… msg=… nfev=… | end E=… chord=…` — exactly the four quantities the two gates are
computed from — to `logs/run.log`; and `F1s2/PREREG.md:8–10` (committed 12:02, with 12 records written) says "F1s's first a = 1
starts (seen in its log, not evaluated) converge at a0 = 0.25 to states with the 600-cell's energy to ~1e-14 relative but min
chord 0.39–0.42 (600-cell: 0.618)", and designs F1s2 and the moments diagnostic (`moments.py`, 11:59) around that
observation. So the outcome of F1s-a (chord 0.39–0.42 < 0.61 → fail for those starts) was known from the log at 12:00, seven
hours before the analyser ran, and the "post-hoc diagnostic" was written then. This is disclosed in F1s2/PREREG.md but not in
F1s/RESULTS.md or DEVIATIONS.md, whose wording ("no number was seen before the fix") is true only of the analyser's output.
The analyser fixes are genuine (the diffs are the two one-line changes described; gates use neither function), and they could
not have changed a count; the point is the wording (SF-1). Also, "~1e-14 relative" in F1s2/PREREG.md:9 is a misreading of the
log: the printed `4444.919131730` against 4444.919131724 is 1.5e-12 relative (MINOR-5).

## 6. Literature (read in this session via alphaXiv full-text extraction)

- **Cohn, Kumar, "Universally optimal distribution of points on spheres", JAMS 20 (2007) 99–148, arXiv:math/0607446v2.**
  Theorem 1.2 (p. 104): "Let f : (0, 4] → R be completely monotonic, and let C ⊂ S^{n−1} be a sharp arrangement or the
  vertices of a regular 600-cell. If C′ ⊂ S^{n−1} is any subset satisfying |C′| = |C|, then Σ_{x,y∈C′, x≠y} f(|x−y|²) ≥
  Σ_{x,y∈C, x≠y} f(|x−y|²). If f is strictly completely monotonic, then equality in (1.1) implies that C′ is also a sharp
  configuration or the vertices of a 600-cell". p. 101: "Other examples include f(r) = e^{−cr} with c > 0" (so the Gaussian
  e^{−a d²} is covered at every a, including a = 0.25). Section 7 (p. 126): "The fundamental problem is that it is only a
  spherical 11-design, but the polynomial h constructed as in the previous section would have degree 15 ... although the
  600-cell is not a spherical 12-design, all spherical harmonics of degrees from 13 to 19 do indeed sum to 0 over the
  600-cell. Degree 12 is the only problem" — exactly what `mom.py` reproduces (M_12 = 1, M_13..M_19 = 0). The design
  characterisation: p. 121, "if h is strictly positive definite, then C must be a spherical deg(h)-design, by Theorem 5.5 in
  [DGS]" (sharpness condition Σ_{x,y∈C} C_i^{n/2−1}(⟨x,y⟩) = 0 for the positive ultraspherical coefficients).
- **The degeneracy of soft kernels is stated there too, and is citable (p. 107):** "In certain special cases the existence of
  other minima is trivial; for example, for f(r) = 4 − r, a configuration minimizes potential energy if and only if its
  centroid is the origin, so there is a positive-dimensional space of global minima (when N > 3). In general, that is true for
  f(r) = (4 − r)^k if k is small relative to the number of points in the configuration. ... Spherical k-designs automatically
  minimize energy for f(r) = (4 − r)^k, and because the set of such designs is closed under rotation and taking unions they
  exist in positive-dimensional families once the number of points is large enough." And, for the hard side of the same
  landscape: "experiments suggest that for 120 points on S³ under the harmonic power law potential, there are more than five
  thousand distinct local minima". The Gaussian at a = 0.25 is, to 1e-12 of its energy scale, a polynomial of degree ≤ 9 in
  the inner product (c_k/c_0 ≤ 1e-11 for k ≥ 9), so the a0 problem inherits, to that precision, the positive-dimensional
  degeneracy of the low-degree polynomial kernels — this is the clean statement of the mechanism and the paper should cite it
  instead of arguing from the weights alone.
- Cohn, Kumar, "Counterintuitive ground states in soft-core models", PRE 78 (2008), arXiv:0811.1236: read; it concerns
  Euclidean Gaussian-core ground states in dimensions 5–7 and says nothing about spherical landscapes or optimiser
  degeneracy; not useful here.
- Delsarte, Goethals, Seidel 1977 is not on arXiv and was not read; cite it through Cohn–Kumar's Theorem 5.5 reference or
  read the original before citing it directly.

## 7. Claims audit (task 7)

**F1s/RESULTS.md**
- :1 and :3–8 run facts: reproduced (section 1, 5). :7 "i.e. E_sub stopped changing in double" → wrong characterisation
  (B-1); should read "i.e. the first iteration whose decrease was below one ulp of E_sub (3.6e-15) ended the run; the
  descent is not exhausted there (section 2 above / own check)".
- :13–18 gate table: reproduced exactly.
- :20 "the reviewer's hypothesis is refuted" (B-2). The registered sentence in PREREG.md:45 is the same, so the registration
  itself carries the invalid inference; the honest record is "reading (iii) as registered: F1s-a fails; the inference
  'refuted' attached to it in the registration is withdrawn because the a0 states are not converged (gradient 1e-8 ≫ gtol,
  negative curvature), so the hypothesis of a converged 600-cell state was not reached by this design".
- :25–26 energies: ✓. "25× closer ... so the better-conditioned energy did what it was meant to do": ✓ as a fact, but it is
  the evidence that the stall height is set by the floor, the opposite of :42–43.
- :29–31 Hessian: the numbers are the h = 1e-4 projected-Hessian values and reproduce; the count is h-dependent and the
  threshold sits in the near-zero band (SF-4). "The optimiser is stalled on a nearly flat region, not at a minimum" ✓.
- :32–43 mechanism: expansion ✓, 11-design ✓, weights ✓, "5-design to 1e-14" ✗ (1e-11), "M_6 ≈ 2–5e-9" ✗ (1.2–4.7e-9),
  "comes from k = 8 and 9 (contributions 0.6–1.1e-9 and 4–6e-9)" ✓ (k = 9 dominant). :39–40 "only through harmonics whose
  weight is ≤ 4e-10": true as an upper bound; the energy-dominant harmonic has weight 1e-11. :41 "faces curvatures of order
  1e-7 and a remaining descent of 1e-9": curvatures of the soft directions are −1e-7 .. +4e-6 (median 3.5e-6), stiff
  27.9; descent 4–8e-9 ✓. :42–43 "not of the stop rule, the floating-point floor of E, or the accumulation precision (all
  three were changed here, and the outcome did not)" ✗ (B-1): the outcome *did* change — the stall moved from 3.0e-11 to
  1.2e-12, in proportion to the floor — and the stop is still the floor stop.
- :44–46 ladder: ✓ except "different hitting seeds" (seed 46 common; MINOR-2). Not stated: 1292 of 1800 rungs ended on the
  8000-iteration cap (SF-3).
- :50–53 "that explanation is withdrawn" ✗ (B-3): the floor explanation of the stall height is confirmed; what is withdrawn
  is only the expectation that a lower floor reaches the 600-cell.
- :55–56 "Not claimed: ... that no optimiser can reach the 600-cell from a = 0.25 (a second-order or extended-precision method
  was not tried)": correct, and incompatible with "refuted" at :20.

**LEDGER.md CLAIM-133 (line 962):** counts, energies, chords, "26-40 negative Hessian eigenvalues of size 1e-8..1e-7,
gradient 1e-8" ✓ (count h-dependent, SF-4); "5-designs to 1e-14" ✗; "reviewer hypothesis refuted" ✗ (B-2); "the a=0.25
landscape is degenerate at 1e-12 relative, which is where double-precision gradient descent stalls" — acceptable if the
floor is named as the cause of the stall; "'stop-rule artifact' explanation ... is withdrawn" ✗ (B-3); "analyser fixes ...
before any result was read" (SF-1).

**paper/exciton_fluid_gated_V_f1s.tex:** :3 "analyser fixes before any result was read" (SF-1); :20 "the artifact hypothesis
is refuted" (B-2); :22 "every run ending because E_sub no longer changed in double" (B-1); :23–24 Hessian (SF-4); :30
"5-design to 1e-14" ✗; :32–34 "does not make the landscape easy; it makes it degenerate ... at 1e-12 of the energy, where
double-precision gradient descent stalls" — keep, but add that it stalls because the per-step decrease falls below the
double floor of the energy; :35 "The explanation given in versions 1–4 (a stop-rule artifact) is withdrawn" (B-3); :36 "Not
shown: that no method reaches the 600-cell" ✓ and contradicts :20. :17 "Prediction: both pass" ✓ (PREREG:45). :22 "a median of
47 000 iterations" ✓.

**paper/exciton_fluid_gated_V.tex:** abstract :77–80 — "reach the 600-cell energy to 1e-12 but its geometry in 0 of 150
starts" ✓; "because at a = 0.25 the harmonics that separate the 600-cell from a near-5-design carry 4e-10 of the kernel's
weight" — acceptable as a bound, but "the stop-rule-artifact explanation is withdrawn" (B-3). Bullet :329–333 — "with the
stop-rule artifact removed" (the artifact was not removed; the floor was lowered 256×), "The cause is landscape degeneracy ...,
not floating point" ✗ (B-1), "our earlier artifact explanation is withdrawn" ✗ (B-3). Round-2 section
`exciton_fluid_gated_V_round2.tex:43–46` — "[Version 5: this explanation is withdrawn. F1s removed the floor ... the stall
is a degeneracy of the a = 0.25 landscape, not a floating-point effect.]" ✗ (B-1, B-3): F1s did not remove the floor, it
lowered it; the original sentence at :41–43 ("The remaining descent is near the floating-point resolution of E ... L-BFGS
stops on its relative-reduction test at a stall point") is confirmed by F1s and by section 2 above and should stand, with
the addition that the same happens 25× lower with E_sub, and that the descent below it is a crawl through a degenerate
landscape.

**Is "refuted" the right word, and is the gate fair?** The gate (energy within 1e-8 *and* chord ≥ 0.61) is the right gate
for "is the a0 state the 600-cell": at a = 0.25 the energy cannot distinguish a near-5-design from the 600-cell at any
precision available in double (the separation is 1e-12 relative, the energy gate 1e-8), so the chord is the only
informative criterion, and it failed by a wide margin (0.33–0.43 vs 0.618) in all 150 starts. A critic who says "the energy is
at the 600-cell value, so the state is the 600-cell up to a degenerate deformation" is answered by the moments: a
deformation of the 600-cell small enough to keep the energy within 1e-12 would keep M_12 ≈ 1 and M_9..M_11 ≈ 0; the a0
states have M_12 ≈ 0.14 and M_9..M_11 ≈ 0.1 — they share with the 600-cell only the 5-design property (to 1e-11) and are
different arrangements. So "not the 600-cell" is established; what is not established is "a converged state is not the
600-cell", because no converged state was produced. The fair wording is: *the reviewer's remedy fails; his question stays
open; the reason the remedy fails is identified (near-degeneracy above degree 7, so the double floor is reached 1e-12 above
the minimum).* The registered reading (iii) can be reported as registered, with its inference corrected, as the H1d3 notes
did for its registration-wording error.

**Does F1 "stand in full"?** The F1a verdict (0/0/6) is a record of the implemented method and stands; the round-2 stop
rule was registered on F1a and stands procedurally. But the paper's *reading* of the stop rule, "our 3D structure searches
are unreliable", was already qualified in version 4 by the saddle/floor finding, and F1s does not restore it: it shows that
the a0 = 0.25 stage of this homotopy is ill-posed in double precision (no resolvable minimum), which says nothing about the
reliability of searches at a = 1, 2, 4 or in R³. The bullet at :329–333 should say so instead of "the F1 verdict and the
round-2 stop rule stand" as if F1s had re-established the inference.

## BLOCKING

- **B-1. "E_sub stopped changing in double" / "not the floating-point floor" / "not a floating-point effect"**
  (RESULTS.md:7, :42–43, :51–52; f1s.tex:22, :34–35; V.tex:331–332; round2.tex:45–46; CLAIM-133 "which is where
  double-precision gradient descent stalls"). What is wrong: with factr = 0 the relative-reduction test fires at the first
  iteration whose decrease is below one ulp of E_sub; restarted from the a0 state the optimiser stops after 2 iterations,
  the steepest-descent line holds 0.25 ulp of descent, and with the floor removed (shifted objective, same energy and
  gradient) the same optimiser lowers the excess from 6.1e-9 to 4.1e-9 in 40 000 iterations (a1_s0; a2_s0 and a4_s0 in
  section 2) at a median 14 ulp per iteration, 1.2% of iterations sub-ulp, and to 5.8e-10 (1.3e-13 relative, a 7-design,
  M_9 down from 0.10 to 8e-3, chord 0.47) in 300 000. What it should say: the a0 stage ended on the
  floating-point floor of E_sub, 256× lower than F1's floor of E, at a stall 25× lower; the descent below it continues but at
  ~5e-14 per iteration, because the landscape above degree 7 is nearly flat; floor and degeneracy are the same stall seen
  from two sides, not alternatives.
- **B-2. "the reviewer's hypothesis is refuted"** (RESULTS.md:20; f1s.tex:20; CLAIM-133; PREREG.md:45 registered the
  inference). The hypothesis concerns an accurately converged state (reviewer: gradient norm < 1e-12); F1s's a0 states have
  gradient 1.5e-8–1.4e-7 (gtol = 1e-10 reached in 0 of 150), 20–40 negative Hessian eigenvalues, and keep descending when
  the floor is removed. Not tested, hence not refuted. Should say: F1s-a fails as registered; the remedy proposed (mean
  subtraction, no relative-energy stop) is insufficient in double precision; whether a converged state is the 600-cell is
  open (as RESULTS.md:58–59 and f1s.tex:36 already concede).
- **B-3. "the stop-rule-artifact explanation (versions 1–4) is withdrawn"** (RESULTS.md:50–52; f1s.tex:35; V.tex:79–80,
  :332; round2.tex:43–46; CLAIM-133). The floor explanation of the stall height is *confirmed* by F1s (floor ÷256 → stall
  ÷25) and by section 2; what is withdrawn is only the expectation that lowering the floor reaches the 600-cell. The
  round-2 sentence at round2.tex:41–43 should stand, with the bracketed version-5 text rewritten accordingly.

## SHOULD-FIX

- **SF-1. "before any result was read"** (RESULTS.md:1, DEVIATIONS.md:1–2 "no number was seen", CLAIM-133, f1s.tex:3,
  commit messages bd21574/3a79638/d7b4b2e). True of the analyser's output only. `logs/run.log` prints the gate quantities
  per start, and F1s2/PREREG.md (12:02) quotes them ("seen in its log, not evaluated ... min chord 0.39–0.42") and builds
  F1s2 and `moments.py` on them. Say: "the per-start log lines (a0 energy and chord) were read during the run, from ~12:00
  with 12 records, as disclosed in F1s2/PREREG.md; the moments diagnostic was written at that point; the analyser's gate
  counts and Hessian were not seen before the two fixes". Add this to DEVIATIONS.md as item 3.
- **SF-2. The ftol = 0 design premise** (PREREG.md:24–26 "the relative-reduction test is disabled (ftol = 0; L-BFGS-B then
  still stops when E_sub no longer changes in double ...)"; f1s.tex:15 "the relative-reduction test is disabled"). The test
  was not disabled, its threshold was set to one ulp; in the crawl regime ~1% of iterations are sub-ulp, so the design was
  bound to stop on the floor wherever the per-iteration decrease fell to ~1e-14, i.e. at 1e-12 relative. State this, and
  state that gtol was never reached. If the question is to be answered, run the shifted objective (or any floor-free
  objective) to gtol, or a second-order method; the `exp3d.py` continuation is the cheapest first step.
- **SF-3. Iteration cap on the rungs not disclosed** (RESULTS.md, "Ladder" paragraph :44–46; f1s.tex:12). 1292 of 1800
  rungs (7–10 per ladder) ended on "STOP: TOTAL NO. OF ITERATIONS REACHED LIMIT" (8000, F1's cap, registered in
  PREREG.md:21); F1/RESULTS.md deviation 4 disclosed the same for F1. F1s-b is a verdict on the capped ladder; say so, with
  the count.
- **SF-4. Hessian count presented as h-independent** (RESULTS.md:29–30 "27 / 40 / 26"; f1s.tex:23 "26–40"; CLAIM-133
  "26-40"). At h = 1e-5 the counts are 22 / 40 / 23 (own 360-basis code; 28 / 40 / 27 at h = 1e-4); the −1e-8 threshold sits
  inside a band of ~40 near-zero eigenvalues and the h = 1e-4 truncation bias is −2.5e-9 (visible on the 600-cell's six
  rotation modes). Report "at least 22 / 40 / 23 below −1e-8 at h = 1e-4 and 1e-5, lowest −3.7e-8 / −1.3e-7 / −3.9e-8", or
  run h = 1e-5 as `F1/supp_hessian.py` did. The conclusion "not minima" is robust.
- **SF-5. The degeneracy argument should go through the Hessian, not the weights** (RESULTS.md:39–42; f1s.tex:32–34;
  abstract :79). "Preferred only through harmonics weighted ≤ 4e-10" is true of the *energy* difference; the gradient at
  the a0 state has comparable contributions from k = 1..8 (section 4) and the flatness is a curvature statement
  (−1.3e-7 .. +4e-6 soft, 27.9 stiff). Cite Cohn–Kumar 2007 p. 107 (positive-dimensional families of minima for low-degree
  kernels) for the mechanism, and give the curvature numbers.
- **SF-6. "F1 stands in full" and "the round-2 stop rule stands"** (RESULTS.md:20, :53; V.tex:332; f1s.tex:35–36). The
  verdicts stand as records; the inference "structure searches unreliable" is not re-established by F1s, which shows the
  a0 = 0.25 stage to be ill-posed in double precision and says nothing about a = 1, 2, 4 or R³. Say which of the two is
  meant.

## MINOR

- **MINOR-1.** RESULTS.md:3 "same second as the freeze commit": commit object 11:20:36.320, launch 11:20:36.335; fine, but
  "15 ms after the commit" is the checkable statement.
- **MINOR-2.** RESULTS.md:45 "different hitting seeds": seed 46 hits in both F1s and F1; "7 of the 8 F1s hits are at seeds
  where F1 missed".
- **MINOR-3.** "5-design to 1e-14" (RESULTS.md:37, f1s.tex:30, CLAIM-133) → "5-design to 1e-11 (4-design to 1e-13)";
  "M_6 ≈ 2–5e-9" (RESULTS.md:37) → "1–5e-9" (1.2e-9 at a1_s7); "comes from k = 8 and 9" — add that k = 9 (weight 1e-11)
  dominates, k = 8 (3.7e-10) is second.
- **MINOR-4.** PREREG.md:26 "a floor ~200× lower": 256× (ulp 9.09e-13 vs 3.55e-15).
- **MINOR-5.** F1s2/PREREG.md:9 "the 600-cell's energy to ~1e-14 relative": the log value 4444.919131730 is 1.5e-12
  relative above E_600 (the records: 0.8–1.8e-12). Outside F1s but a frozen registration; correct it in F1s2/RESULTS.md or
  DEVIATIONS.md when F1s2 is evaluated.
- **MINOR-6.** f1s.tex:5 "with the tangent gradient 1e5 times above gtol" (F1: 1.2e-5 vs 1e-10): fine; add the F1s figure
  (1e-8–1e-7, 100–1000× gtol) beside it so the reader sees that neither run converged.
- **MINOR-7.** RESULTS.md:8 "(49 812 gradient evaluations; range 33 257–68 196)": the range is of nfev, the median 46 770 of
  nit; label both.
- **MINOR-8.** f1s.tex:36 "second-order or extended-precision optimisation was not tried": add "or an objective shifted by a
  reference energy, which removes the floor at no cost (own check, this file)".

## What was checked and found correct

600-cell coordinates and E_600 at four a (independent construction); all 150 seeds equal C's formula and F1's; stored a0 and
ladder-end energies and chords equal those recomputed from the stored coordinates (4e-16 relative / exact); all four gate
counts and the paired F1 counts; a0 excess 0.8–1.8e-12 and the 25× ratio to F1's stall; chords 0.33–0.43; iteration,
evaluation, wall-time and stop-message statistics; zero restarts, zero runs at the 1e5 cap; the miss statistics at the
ladder end; the projected-Hessian numbers of analyse_F1s.py (exact reproduction) and the sign of the lowest eigenvalues at
two step sizes; the Gegenbauer expansion, the coefficient table, the 600-cell as an 11-design with degrees 13–19 vanishing,
the 24-cell as a 5-design, the energy identity, the per-k contributions and the design strength 5 of the a0 states; the
two analyser diffs (one-line fixes, gates untouched) and their crash points; the freeze-before-launch ordering; the
Cohn–Kumar statements quoted in the paper (universal optimality of the 600-cell for completely monotonic f, 11-design).
