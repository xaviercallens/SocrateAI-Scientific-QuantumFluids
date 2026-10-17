# F1s deviations and disclosures

1. **Analyser crash at evaluation time, fixed before any result was read (2026-10-17 18:57).** The frozen `analyse_F1s.py`
   (d4740dd) raised `ValueError: operands could not be broadcast together with shapes (120,4) (480,)` in `hessian_neg`
   (line 29): `F.normalise` returns an (N, 4) array and the function added a flat 480-vector to it. The function was never
   exercised in development (the N = 24 dev runs used `run_F1s.py` only). Fix: `.ravel()` after the three `F.normalise`
   calls — nothing else changed; `git diff d4740dd -- analyse_F1s.py` is the whole change. The crash occurred after the
   gate counters were computed in memory but before anything was printed or written (`summary.json` was not created), so
   no number was seen before the fix. The Hessian is a reported diagnostic, not a gate; gates F1s-a/F1s-b use neither
   `hessian_neg` nor `F.normalise`.
