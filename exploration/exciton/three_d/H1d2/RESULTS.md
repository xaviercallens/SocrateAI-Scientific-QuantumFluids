# H1d2 results (PREREG.md, frozen 94a036b; `evaluate.py` unchanged; output `evaluate_output.txt`, `summary.json`)

Runs: `launch.sh` 2026-10-17 11:51:43 (0.05 s after the commit object of the freeze 94a036b; first record 11:51:45) to 14:43:29, uninterrupted, 2
processes (machine shared with F1s, 4 processes). 53 (case, α, s, m) runs registered: **52 certified, 1 no record** — D3 α = 0.7
grid (6, 36), where HiGHS returned "model_status Unknown" (RuntimeError in `solve()`, `logs/D3_a0.7.log`), the same failure
as two H1d grids; not rerun (unregistered); α = 0.7 keeps 4 certified grids. Every certified grid has min μ ≈ 1e-8 (the ε
buffer), provably > 0 as an arb ball.

## Registered outcome: GATED

| gate | UB* (certified, best grid) | reference | verdict |
|---|---|---|---|
| V1 d=1, α=0.5 | 1.50662828804312 (8, 128) | E_Z 1.50662828804291; excess 1.4e-13 | pass (tol 1e-6) |
| V1 d=1, α=8 | 0.0006709279396402 (2, 8) | E_Z 0.000670925255830; excess 4.0e-6 | **FAIL** (tol 1e-6) |

The α = 8 gate fails by the ε-buffer cost ε·Σ_{x≠0}Γ(x)/E_Z = 4.04e-6 computed a priori and disclosed before the
evaluation (DEVIATIONS.md item 1; excess 4.0002e-6, i.e. agreement to two digits, the excess slightly below the cost): the registered tolerance could not be met by this code at α = 8 whatever the LP does.
Per PREREG, **all 13 D3 rows are reported as gated and are not a registered result of H1d2.** They are listed in
`summary.json` (`note: gated`) for the record; the ε-aware re-read of the same records is H1d3 (`../H1d3/`, registered
8711cd1 while this scan ran, with the d = 3 criteria unchanged from this freeze; see `../H1d3/DEVIATIONS.md` item 2 for the
corrected account of what had been evaluated at that time), whose RESULTS.md carries the per-α statements.

Prediction (PREREG): "V1 passes at both α" — **failed** (α = 8), for the design reason above; the remaining parts of the
prediction are evaluated under H1d3, not here.

Not claimed: anything from the D3 rows of this directory. Post-evaluation corrections of wording (evaluator run times,
development overlapping registered α): DEVIATIONS.md items 1 and 3; hostile review
`docs/designs/EXCITON_FLUID_VERIFIER_NOTES_H1d3_results.md`.
