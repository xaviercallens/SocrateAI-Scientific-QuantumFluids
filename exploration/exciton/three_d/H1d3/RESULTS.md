# H1d3 results (PREREG.md, frozen 8711cd1 with disclosure 48ce9ca; `evaluate.py` unchanged; `evaluate_output.txt`, `summary.json`)

No new computation: the records are H1d2's (`../H1d2/records`, 52 certified of 53 registered grids, run 2026-10-17
11:51–14:43; one HiGHS "model_status Unknown" at α = 0.7 (6, 36), not rerun) and H1d's (`../H1d/records`, α = π, 2, 4, 8,
CLAIM-130), all from the frozen `../H1d/dual.py` (4e596f0). Evaluated 2026-10-17 after H1d2's registered evaluation (gated,
`../H1d2/RESULTS.md`).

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
| 0.7 | BCC | 8.50775209686447 | 8.50775134710940 | (6, 48) | 7.50e-7 | 8.8e-8 | 7.50e-7 | UB* < min(FCC, BCC) |
| 1 | BCC | 4.56859375631088 | 4.56853042126676 | (6, 48) | 6.33e-5 | 1.39e-5 | 6.34e-5 | UB* < min(FCC, BCC) |
| 1.2 | BCC | 3.23757680099619 | 3.23726763898574 | (6, 48) | 3.09e-4 | 9.55e-5 | 3.10e-4 | UB* < min(FCC, BCC) |
| 1.5 | BCC | 2.04014540686238 | 2.03884132771633 | (6, 48) | 1.30e-3 | 6.39e-4 | 1.32e-3 | UB* < min(FCC, BCC) |
| 2 | BCC | 1.01586281603472 | 1.01164856406580 | (6, 48) | 4.21e-3 | 4.15e-3 | 4.42e-3 | UB* < min(FCC, BCC) |
| 2.5 | BCC | 0.526007233294881 | 0.519376374233842 | (6, 48) | 6.63e-3 | 1.26e-2 | 7.51e-3 | UB* < min(FCC, BCC) |
| π | FCC = BCC | 0.231536266184148 | 0.224286664107556 | (6, 48) | 7.25e-3 | 3.13e-2 | **9.43e-3** | UB* < min(FCC, BCC) |
| 3.5 | FCC | 0.146832837332475 | 0.140714870489466 | (6, 48) | 6.12e-3 | 4.17e-2 | 8.70e-3 | UB* < min(FCC, BCC) |
| 4 | FCC | 0.0779676710307026 | 0.0734293569075920 | (8, 48) | 4.54e-3 | 5.82e-2 | 7.34e-3 | UB* < min(FCC, BCC) |
| 5 | FCC | 0.0220647546221427 | 0.0200471156244650 | (8, 48) | 2.02e-3 | 9.14e-2 | 4.24e-3 | UB* < min(FCC, BCC) |
| 6 | FCC | 0.00625509730165337 | 0.00547895558161300 | (8, 48) | 7.76e-4 | 1.24e-1 | 2.08e-3 | UB* < min(FCC, BCC) |
| 8 | FCC | 0.000503241301559279 | 0.000410902080227000 | (8, 48) | 9.23e-5 | 1.83e-1 | 3.76e-4 | UB* < min(FCC, BCC) |

E_Siegel = (π/α)^{3/2} (expected Gaussian energy of a random unit-density lattice, CdCI §1). Gaps are rounded to three
digits (down for the gap columns); `summary.json` has 6–15 digits. All UB* are the upper ends of certified arb balls.

**Verdict: UB* < min(E_FCC, E_BCC) at all 13 α ∈ [0.5, 8]** (margin 1e-12 relative; the smallest certified margin is
8.6e-11 relative at α = 0.5, 70× the margin and 30× the certified ball radius 4.2e-11 there). Hence, rigorously, the
two-point (LP) bound in the form of CdCI Prop. 2.2 lies strictly below the better of FCC and BCC at every α on the grid, i.e.
it is nowhere sharp for FCC/BCC on [0.5, 8] (and at α = π, below the CKS coexistence record, CLAIM-130).

**Profile.** Each certified gap is a rigorous lower bound on the true two-point gap E_min − LP(α). The Siegel-normalised
certified gap is unimodal on the grid: it rises steeply from 1.3e-9 at α = 0.5 (six decades between α = 0.5 and 1.5),
peaks at **α = π** (0.94%: the two-point bound then captures ≥ 99.06% of the lattice's gain over a random lattice), and
falls to 0.04% at α = 8. The maximum sits at the Gaussian's self-dual point α = π, where E_FCC = E_BCC exactly (Poisson
summation at unit density) and where the putative ground state is the FCC/BCC coexistence; the grid (2.5, π, 3.5) does not
locate the maximum more finely than that. Where H1''' lower bounds exist, the true Siegel-normalised gap is pinned:
α = 2: [0.44%, 0.51%]; π: [0.94%, 1.08%]; 4: [0.73%, 0.84%]; 8: [0.038%, 0.044%]; so the lower-bound profile is within
15% of the truth at those four α, and the peak at π among the pinned points is genuine (its interval lies above the
others').

**Resolution.** At α ≤ 0.7 the UB is converged in the grid to 1e-11 (α = 0.5; five grids agree to 1.1e-9) and 5e-8
(0.7); the certified gaps there (1.3e-9, 7.5e-7) are limited by the ε buffer of the LP (μ ≥ 1e-8) rather than by the grid,
so the true gaps at small α are likely larger than certified; nothing beyond "strictly positive" is claimed there. For
α ≥ 1 the UB still decreases with the grid (e.g. α = 1.5: 2.03952 → 2.03884 from (4, 24) to (6, 48)), so the true gaps
are larger than certified by an unknown amount; the H1''' sandwiches bound that amount at π, 2, 4, 8 only.

Prediction (PREREG): V1 passes at both α with excess ≈ ε ΣΓ at α = 8 — **holds**; UB* < E_min at all 13 α — **holds**;
largest Siegel-normalised certified gap at α ∈ [2, 4] — **holds** (α = π).

## Scope

As H1d (`../H1d/RESULTS.md`): the statement is about the two-point bound as CdCI Prop. 2.2 define it (registered class
with decay; post-registration damping lemma for the full Prop. 2.2 class; Cohn–Kumar's wider Prop. 9.3 form not claimed).
Not shown: the location of LP(α) inside [B, UB*] off π, 2, 4, 8; anything about α > 8 or α < 0.5 (at α = 12 the available
grids gave UB above the lattice in development); three-point or semidefinite bounds; the true minimal energy; d = 2.
