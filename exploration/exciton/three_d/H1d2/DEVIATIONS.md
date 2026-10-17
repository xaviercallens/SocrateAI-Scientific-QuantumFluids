# H1d2 deviations and disclosures

1. **Gate-tolerance design error, seen before the registered evaluation (2026-10-17 ~12:05; V1 records existed, D3 records
   partly; the evaluator had not been run).** The float LP enforces μ ≥ ε = 1e-8 on every x ≠ 0, so UB ≥ Γ(0) + ε·Σ_{x≠0}Γ(x)
   even when the LP bound is sharp. In d = 1 at α = 8 that term is 4.04e-6 × E_Z (E_Z = 6.7e-4 is tiny while the grid sum is
   O(0.3)); the V1 records show UB/E_Z − 1 = 4.0e-6, 2.2e-5, 5.9e-5 at (2,8), (4,32), (8,128), equal to ε·ΣΓ/E_Z to three
   digits (`DEVIATIONS` calc, author session). The registered tolerance 1e-6 therefore cannot be met at α = 8 by this code
   whatever the LP does; at α = 0.5 the excess is 1e-12–1e-13. **The registered outcome is "V1 gate failed at α = 8 → all D3
   rows gated"**, and RESULTS.md will say so. The error is in the gate design (a tolerance that ignores a known, a-priori
   computable cost of the ε buffer), not in the bound (every UB remains a valid upper bound; in d = 3 the ε cost is
   ≤ 2e-5 relative, far below the gaps). A corrected gate, UB ≤ E_Z(1 + 1e-6) + 2ε·Σ_{x≠0}Γ(x), will be registered as H1d3
   on the same records, with this history disclosed.

2. **Run completeness (after the run).** 52 of 53 registered grids produced a certified record; D3 α = 0.7 grid (6, 36)
   raised HiGHS "model_status Unknown" (`logs/D3_a0.7.log`), as two H1d grids did. Not rerun with other solver settings
   (unregistered); α = 0.7 keeps four certified grids.
