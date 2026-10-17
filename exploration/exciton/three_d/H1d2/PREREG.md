# H1d2 — the two-point gap in R^3 as a function of α: certified upper bounds on a grid of α (pre-registration, 2026-10-17)

Directory `three_d/H1d2/`. Code: `../H1d/dual.py` **unchanged** (frozen at 4e596f0; `git log` shows no later commit touching it),
driver `run_h1d2.py` (same as `../H1d/run_h1d.py` with α as a decimal argument, exact rational in the certificate), `launch.sh`,
`evaluate.py`; frozen at this commit.

## Literature gate (2026-10-17)

CdCI arXiv:1603.09684 v6 §1 (expectation bound: a random unit-density lattice has expected Gaussian energy (π/α)^{n/2}),
§9–10 (large-α ↔ sphere packing; open problems on asymptotics in n; nothing on the α-dependence of the LP bound at fixed
low n). alphaXiv search (LP bound / Gaussian core / three dimensions / sharp / BCC) returned nothing on whether the 3D
Gaussian LP bound is sharp at some α or how its gap depends on α. H1d (CLAIM-130) established UB < min(FCC, BCC) at
α = π, 2, 4, 8 only. Question here: is the two-point bound non-sharp at every α on a grid spanning the BCC and FCC regimes,
and how does the certified gap vary with α?

## Development (non-registered α only: 0.7, 1.2, 12; `../H1d/dual.py`, grids (4,24),(5,30),(8,24),(10,30))

Relative gap 1 − UB/E_min: 2.4e-8 → 5.0e-8 (α = 0.7), 4.1e-5 → 6.5e-5 (1.2): the gap is tiny because (π/α)^{3/2} dominates
every configuration's energy at small α, and it is not converged in the grid (doubles between grids). Normalised by the
lattice's gain over a random lattice, E_Siegel − E_min: ~1e-7 (0.7), ~1e-4 (1.2); with H1d: 0.44% (2), 0.94% (π), 0.73% (4),
0.04% (8). At α = 12 the available grids give UB above the lattice (not shown) — larger s, m would be needed; not run.

## Runs (`launch.sh`, 2 processes; one record per (case, α, s, m); relaunch resumes)

- V1 (d = 1): α ∈ {0.5, 8}; grids (2, 8), (4, 32), (8, 128).
- D3 (d = 3): α ∈ {0.5, 0.7, 1, 1.2, 1.5, 2.5, 3.5, 5, 6}; grids (4, 24), (5, 30), (6, 36), (5, 40), (6, 48); plus (8, 48) for
  α ∈ {5, 6}. α ∈ {π, 2, 4, 8} are taken from `../H1d/records` (same code, same grids, CLAIM-130). ε = 1e-8, λ denominators
  ≤ 2^64, as H1d.

## Gates, reporting and prediction (`evaluate.py`)

- **V1 gate** (d = 1, where the LP bound is sharp at every α): UB* ≤ E_Z(α)(1 + 1e-6) for α = 0.5 and 8, no grid below
  E_Z(1 − 1e-12) (VOID). If a gate fails, all D3 rows are reported as gated.
- Per α in d = 3: UB* (min over certified grids of the upper ball end), E_min = min(E_FCC, E_BCC) (which lattice), verdict
  "UB* < E_min(1 − 1e-12)" or "not shown at this resolution", gap E_min − UB* (absolute; relative; normalised by
  E_Siegel − E_min with E_Siegel = (π/α)^{3/2}). Every certified gap is a rigorous **lower bound** on the true two-point gap
  E_min − LP(α) (UB ≥ LP); the α of the largest normalised gap is reported as such (a lower-bound profile; the true profile
  is pinned only where H1''' lower bounds exist: π, 2, 4, 8).
- Prediction: V1 passes at both α; UB* < E_min at all 13 α (the two-point bound is nowhere sharp on [0.5, 8]); the
  Siegel-normalised certified gap is largest at α ∈ [2, 4] and decreases towards both ends. If some small-α case comes
  out "not shown", it is read as resolution-limited (the dev gaps at 0.7 were 2–5e-8 relative, far above the 1e-12
  margin, so a "not shown" there would contradict the dev trend and be investigated as a possible bug before any claim).
- Not claimed: the location of LP(α) within [B, UB*] off the four H1''' α; anything about α > 8; sharpness in d = 2.
