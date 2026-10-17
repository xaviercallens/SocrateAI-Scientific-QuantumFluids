# H1d3 — H1d2 re-read with an ε-aware d = 1 gate (pre-registration, 2026-10-17 ~12:10, before any D3 record of H1d2 was evaluated)

Directory `three_d/H1d3/`. No new computation: `evaluate.py` reads `../H1d2/records` and `../H1d/records` (frozen `dual.py`,
4e596f0). Registered while H1d2's scan was still running (its D3 records partly written, none evaluated; its V1 records had
been looked at — `../H1d2/DEVIATIONS.md` item 1).

## Why

H1d2's V1 gate, UB* ≤ E_Z(1 + 1e-6) in d = 1, ignores a cost that is part of the method: the float LP enforces μ(x) ≥ ε = 1e-8
for every x ≠ 0, so UB = Γ(0) + Σ_{x≠0} μ(x)Γ(x) ≥ Γ(0) + ε Σ_{x≠0} Γ(x) whatever λ does. Where the LP bound is sharp (d = 1)
and the grid resolves it, UB − E_Z ≈ ε Σ_{x≠0}Γ(x) (plus the λ-rounding and grid terms). At α = 8, E_Z = 6.7e-4 while
Σ_{x≠0}Γ(x) = O(0.3), so ε ΣΓ / E_Z = 4e-6 at (2, 8) and larger on finer grids; the H1d2 gate cannot pass there by
construction. The H1d2 registered outcome therefore is "gated" and stands as such; this re-registration fixes the gate with
the a-priori bound on the ε cost and reads the same records.

## Gate (d = 1, α ∈ {0.5, 8})

Per grid: UB ≤ E_Z(α)(1 + 1e-6) + 2ε Σ_{x≠0}Γ(x), ε = 1e-8 (factor 2: margin for λ rounding; Γ in d = 1 is the theta sum of
the folded class, computed in `evaluate.py` with mpmath). Pass if some grid satisfies it; VOID if any grid gives UB <
E_Z(1 − 1e-12). If the gate fails at either α, all D3 rows are gated (as H1d2).

## Reporting, prediction

As H1d2/PREREG.md (per-α UB*, gap absolute/relative/Siegel-normalised, verdict with 1e-12 margin; the Siegel-normalised
certified gap is a lower bound on the true gap). Prediction: V1 passes at both α with the corrected gate (at α = 8 with
excess ≈ ε ΣΓ, i.e. the LP is tight up to the buffer); UB* < E_min at all 13 α; largest Siegel-normalised certified gap at
α ∈ [2, 4]. Not claimed: as H1d2.
