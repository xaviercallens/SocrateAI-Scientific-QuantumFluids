# F1s2 — the homotopy from a0 = 0.5 (pre-registration, 2026-10-17 ~12:15, while F1s is running with 12 of 150 records written)

Directory `three_d/F1s2/`. Code frozen at this commit: `run_F1s2.py` (imports `../F1s/run_F1s.py`, frozen at d4740dd),
`analyse_F1s2.py`, `launch.sh` (starts after F1s finishes). No run before this commit.

## Question and prior knowledge

F1s's first a = 1 starts (seen in its log, not evaluated) converge at a0 = 0.25 to states with the 600-cell's energy to
~1e-14 relative but min chord 0.39–0.42 (600-cell: 0.618): at a = 0.25 the energy is nearly blind to geometry (the
Gegenbauer coefficients of e^{-0.25 d²} on S^3 fall below 4e-10 of c_0 for k ≥ 8, `F1s/moments.py`). If that is the
mechanism of F1's failure, a homotopy started where the kernel still resolves the target should work: C reached the
600-cell in 50/50 starts at a = 0.5. Once the a0 state is the 600-cell, every rung starts at a critical point and the
ladder keeps it, so the test is really whether the a0 = 0.5 stage selects the 600-cell with F1s's numerics.

## Design

50 starts (C's seeds for gauss4, starts 0–49: 1000·120 + s + 300000), a0 = 0.5 converged once per start (F1s numerics and
caps: mean-subtracted long-double energy, ftol = 0, gtol = 1e-10, 100 000 iterations), then three ladders a_k = 0.5·2^{k/4}
to a = 1, 2, 4 (rungs 4, 8, 12; 8 000 iterations per rung) from the same a0 state. Hit criterion as F1/F1s (E within 1e-8
relative of E_600(a), min chord within 1e-6 of 2 sin(π/10)).

## Gates, prediction

- a0 basin count at a = 0.5 (reported; C's 50/50 is the comparison).
- Gate F1s2: ≥ 45/50 ladder ends at the 600-cell for each target a ∈ {1, 2, 4}.
- Prediction: a0 hits ≥ 45/50 and the gate passes at all three targets. Reading if it passes: the α-homotopy is a working
  method whose only content is the basin selection at a0, and it fails from a0 = 0.25 because the softest kernel does not
  resolve the target (F1s); the "stop rule" conclusion of round 2 then concerns the a0 = 0.25 design, not the method. If it
  fails: the degeneracy explanation is incomplete.
