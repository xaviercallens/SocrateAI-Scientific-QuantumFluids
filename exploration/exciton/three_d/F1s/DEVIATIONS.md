# F1s deviations and disclosures

1. **Analyser crash at evaluation time, fixed before any result was read (2026-10-17 18:57).** The frozen `analyse_F1s.py`
   (d4740dd) raised `ValueError: operands could not be broadcast together with shapes (120,4) (480,)` in `hessian_neg`
   (line 29): `F.normalise` returns an (N, 4) array and the function added a flat 480-vector to it. The function was never
   exercised in development (the N = 24 dev runs used `run_F1s.py` only). Fix: `.ravel()` after the three `F.normalise`
   calls — nothing else changed; `git diff d4740dd -- analyse_F1s.py` is the whole change. The crash occurred after the
   gate counters were computed in memory but before anything was printed or written (`summary.json` was not created), so
   no number was seen before the fix. The Hessian is a reported diagnostic, not a gate; gates F1s-a/F1s-b use neither
   `hessian_neg` nor `F.normalise`.
2. **Second crash on the rerun (bd21574, 2026-10-17 ~19:05), same handling.** `json.dump` raised `TypeError: Object of
   type int64 is not JSON serializable` (the hit counts are numpy integers, the gate flags numpy booleans). The crash is at
   the write of `summary.json`, before the table is printed; the partially written (empty) `summary.json` was deleted; no
   number was seen. Fix: a `default=` converter on `json.dump` casting numpy integers to `int` and other numpy scalars to
   `bool`. Nothing else changed. Both fixes are committed before the analysis is run to completion.
3. **"Before any result was read" was true of the analyser's output only (results review, SF-1).** `run_F1s.py` prints, for
   every start as it finishes, the a0 energy and minimum chord and the ladder-end energy and chord — the quantities both
   gates are computed from — to `logs/run.log`. Those lines were read during the run from ~12:00 (12 records written), as
   `../F1s2/PREREG.md` discloses ("seen in its log, not evaluated … min chord 0.39–0.42"), and the F1s2 registration
   (f28e6fd, 12:02) and the post-hoc `moments.py` (11:59) were built on that observation. So the outcome of F1s-a for those
   starts was known from the log seven hours before the analyser ran. The gate design was frozen at d4740dd (11:20) before
   any record existed and the analyser fixes could not change a count; the wording "no number was seen before the fix" in
   items 1–2, in the commit messages bd21574/3a79638/d7b4b2e and in the first RESULTS.md refers to the analyser's gate
   counts and Hessian, which were not seen. Also, F1s2/PREREG.md line 9 misreads the log ("~1e-14 relative"): the printed
   4444.919131730 is 1.5e-12 relative above E_600.
4. **Registered reading corrected after review (results review, B-1..B-3).** PREREG.md reading (iii) says "F1s-a fails: F1
   stands in full and the reviewer's hypothesis is refuted". The gate verdict is as registered; the inference overreaches:
   no a0 state converged (gtol never reached), and the reviewer's experiment with a floor-free objective shows the descent
   continues (RESULTS.md). The hypothesis about a converged state is untested, not refuted. RESULTS.md says so; the
   first version (d7b4b2e) did not.
5. **PREREG line 13 premise ("C reached the 600-cell in 50/50 starts at a = 0.5") is an energy-only statement.** C's gate
   C1 measured energy only and C kept no coordinates for its gauss0.5 starts; F1s2 (`../F1s2/RESULTS.md`, 2026-10-17) finds
   its own a = 0.5 energy-hits are not the 600-cell (0/50 by chord), and the F1s2 results reviewer's re-run of C's own 50
   starts with coordinates kept (`../F1s2/review/`) finds 0/50 as well. The sentence should read "reached the 600-cell's energy". RESULTS.md here was corrected accordingly;
   PREREG.md is left as frozen.
