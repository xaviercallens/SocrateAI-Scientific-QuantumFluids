# H1d3 results (PREREG.md, frozen 8711cd1 with disclosure 48ce9ca; `evaluate.py` unchanged; `evaluate_output.txt`, `summary.json`)

No new computation: the records are H1d2's (`../H1d2/records`, 52 certified of 53 registered grids, run 2026-10-17
11:51–14:43; one HiGHS "model_status Unknown" at α = 0.7 (6, 36), not rerun) and H1d's (`../H1d/records`, α = π, 2, 4, 8,
CLAIM-130), all from the frozen `../H1d/dual.py` (4e596f0). Evaluated 2026-10-17 14:47:19, 4 s after H1d2's registered
evaluation (gated, `../H1d2/RESULTS.md`). Registration wording corrected after review: DEVIATIONS.md item 2 (the evaluator
had been smoke-tested in full before the freeze; the d = 3 criteria are unchanged from H1d2's freeze). Hostile review of
these results: `docs/designs/EXCITON_FLUID_VERIFIER_NOTES_H1d3_results.md` (all 52 certificates reproduced independently;
no blocking item; 5 should-fix and 8 minor, applied here).

## Validation gate (d = 1, where the two-point bound is sharp at every α)

Per grid: UB ≤ E_Z(α)(1 + 1e-6) + 2ε·Σ_{x≠0}Γ(x), ε = 1e-8.

| α | deciding grid | UB | E_Z | UB/E_Z − 1 | 2ε ΣΓ / E_Z | verdict |
|---|---|---|---|---|---|---|
| 0.5 | (8, 128) | 1.50662828804312 | 1.50662828804291 | 1.4e-13 | 2.5e-7 | **pass** |
| 8 | (8, 128) | 0.000670964984119 | 0.000670925255830 | 5.9e-5 | 1.2e-4 | **pass** |

No VOID (no grid below E_Z(1 − 1e-12)). At α = 8 the excess is within the a-priori ε-buffer cost, i.e. the LP is tight on
that grid up to the buffer, as predicted.

## Registered results (d = 3, density 1; UB* = min over certified grids of the upper end of the certified ball)

| α | lattice min | E_min | UB* (upper bound on LP(α)) | best grid | gap E_min − UB* | relative | Siegel-normalised, (E_min − UB*)/(E_Siegel − E_min) | verdict |
|---|---|---|---|---|---|---|---|---|
| 0.5 | BCC | 14.7496099487120 | 14.7496099474416 | (6, 48) | 1.27e-9 | 8.6e-11 | 1.27e-9 | UB* < min(FCC, BCC) |
| 0.7 | BCC | 8.50775209686447 | 8.50775134710940 | (6, 48) | 7.49e-7 | 8.8e-8 | 7.49e-7 | UB* < min(FCC, BCC) |
| 1 | BCC | 4.56859375631088 | 4.56853042126676 | (6, 48) | 6.33e-5 | 1.38e-5 | 6.33e-5 | UB* < min(FCC, BCC) |
| 1.2 | BCC | 3.23757680099619 | 3.23726763898574 | (6, 48) | 3.09e-4 | 9.54e-5 | 3.09e-4 | UB* < min(FCC, BCC) |
| 1.5 | BCC | 2.04014540686238 | 2.03884132771633 | (6, 48) | 1.30e-3 | 6.39e-4 | 1.32e-3 | UB* < min(FCC, BCC) |
| 2 | BCC | 1.01586281603472 | 1.01164856406580 | (6, 48) | 4.21e-3 | 4.14e-3 | 4.42e-3 | UB* < min(FCC, BCC) |
| 2.5 | BCC | 0.526007233294881 | 0.519376374233842 | (6, 48) | 6.63e-3 | 1.26e-2 | 7.51e-3 | UB* < min(FCC, BCC) |
| π | FCC = BCC | 0.231536266184148 | 0.224286664107556 | (6, 48) | 7.24e-3 | 3.13e-2 | **9.43e-3** | UB* < min(FCC, BCC) |
| 3.5 | FCC | 0.146832837332475 | 0.140714870489466 | (6, 48) | 6.11e-3 | 4.16e-2 | 8.69e-3 | UB* < min(FCC, BCC) |
| 4 | FCC | 0.0779676710307026 | 0.0734293569075920 | (8, 48) | 4.53e-3 | 5.82e-2 | 7.34e-3 | UB* < min(FCC, BCC) |
| 5 | FCC | 0.0220647546221427 | 0.0200471156244650 | (8, 48) | 2.01e-3 | 9.14e-2 | 4.23e-3 | UB* < min(FCC, BCC) |
| 6 | FCC | 0.00625509730165337 | 0.00547895558161300 | (8, 48) | 7.76e-4 | 1.24e-1 | 2.08e-3 | UB* < min(FCC, BCC) |
| 8 | FCC | 0.000503241301559279 | 0.000410902080227000 | (8, 48) | 9.23e-5 | 1.83e-1 | 3.76e-4 | UB* < min(FCC, BCC) |

E_Siegel = (π/α)^{3/2} (expected Gaussian energy of a random unit-density lattice, CdCI §1). Gaps are rounded to three
digits (down for the gap columns); `summary.json` has 6–15 digits. All UB* are the upper ends of the printed certified
balls (≥ the arb upper ends; 6e-11 above it at α = 0.5, (6, 48)).

**Verdict: UB* < min(E_FCC, E_BCC) at all 13 α ∈ [0.5, 8]** (margin 1e-12 relative; the smallest certified margin is
8.6e-11 relative at α = 0.5, 86× the margin and 30× the printed ball radius 4.2e-11 there). Hence, rigorously, the
two-point (LP) bound in the form of CdCI Prop. 2.2 lies strictly below the better of FCC and BCC at every α on the grid, i.e.
it is nowhere sharp for FCC/BCC at the 13 grid points in [0.5, 8] (no statement between grid points; and at α = π, below
the CKS coexistence record, CLAIM-130).

**Profile.** Each certified gap is a rigorous lower bound on the true two-point gap E_min − LP(α). The Siegel-normalised
certified gap is unimodal on the grid: it rises steeply from 1.3e-9 at α = 0.5 (six decades between α = 0.5 and 1.5),
is largest at **α = π** (0.94%: the two-point bound captures at most 99.06% of the lattice's gain over a random lattice
there; between 98.92% and 99.06% from the pinned interval below), and falls to 0.038% at α = 8. α = π is the Gaussian's
self-dual point, where E_FCC = E_BCC exactly (Poisson summation at unit density) and the putative ground state is the
FCC/BCC coexistence. What is established about the *true* profile: where H1''' lower bounds exist it is pinned,
α = 2: [0.44%, 0.51%]; π: [0.94%, 1.09%]; 4: [0.73%, 0.85%]; 8: [0.037%, 0.045%] (lower ends rounded down, upper ends up);
the lower-bound profile is within 15% of the truth at those four α, and among them the maximum at π is rigorous (its
interval lies above the others'). At α = 2.5 and 3.5 there is no lower bound on LP(α), so the true gap there is known only
to be ≥ 0.75% and ≥ 0.87% and could exceed π's ≤ 1.09%; "the true profile peaks at π" is therefore not shown. The grid
ladders also differ across α — (8, 48) was run at 2, 4, 5, 6, 8, not at 2.5 and 3.5, and failed at π — so the lower-bound
profile compares different depths (with (6, 48) only, α = 4 gives 0.715% and α = 5 0.401%; the ordering around π is
unchanged).

**Resolution.** At α ≤ 0.7 the UB is converged in the grid to 1e-11 (α = 0.5; five grids agree to 1.1e-9) and 5e-8
(0.7); the certified gaps there (1.3e-9, 7.5e-7) are what the discrete bound gives, and nothing beyond "strictly
positive" is claimed there (whether the true LP gap at small α is larger is unknown: no lower bound B exists there). [An
earlier draft of this paragraph attributed the smallness of those gaps to the ε buffer; the results review refuted that
with an unregistered ε = 0 solve of the same LP, which moves the bound by only 1e-13 at α = 0.5 and 2.3e-11 at 0.7.] For
α ≥ 1 the UB still decreases with the grid (e.g. α = 1.5: 2.03952 → 2.03884 from (4, 24) to (6, 48)), so the true gaps
are larger than certified by an unknown amount; the H1''' sandwiches bound that amount at π, 2, 4, 8 only.

Prediction (PREREG): V1 passes at both α with excess ≈ ε ΣΓ at α = 8 — **holds**; UB* < E_min at all 13 α — **holds**;
largest Siegel-normalised certified gap at α ∈ [2, 4] — **holds** (α = π), with little risk: the values at 2, π, 4 and 8
were known from H1d at registration (PREREG.md), so this part could only fail through α = 1.5, 5, 6 or the small-α cases.

## Scope

As H1d (`../H1d/RESULTS.md`): the statement is about the two-point bound as CdCI Prop. 2.2 define it (registered class
with decay; post-registration damping lemma for the full Prop. 2.2 class; Cohn–Kumar's wider Prop. 9.3 form not claimed).
Not shown: the location of LP(α) inside [B, UB*] off π, 2, 4, 8; anything about α > 8 or α < 0.5 (at α = 12 the available
grids gave UB above the lattice in development); three-point or semidefinite bounds; the true minimal energy; d = 2.
