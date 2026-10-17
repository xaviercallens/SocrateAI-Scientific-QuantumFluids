# H1d3 disclosures

1. `evaluate.py` was smoke-tested on the two V1 cases (output: pass at α = 0.5 with excess 1.4e-13 and at α = 8 with excess
   5.9e-5 against an ε term of 1.2e-4) immediately before the freeze commit 8711cd1; no D3 row was evaluated before the
   freeze. For V1 rows, `UB_star` is the UB of the gate-deciding grid (smallest excess over its own ε-aware tolerance),
   not the minimum UB over grids.
