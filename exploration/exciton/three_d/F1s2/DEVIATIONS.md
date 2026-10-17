# F1s2 deviations from PREREG.md (f28e6fd)

1. **Analyser crash fixed before any count was read (2026-10-17 23:55).** The frozen `analyse_F1s2.py` raised
   `TypeError: Object of type int64 is not JSON serializable` in `json.dump` (the hit counts are numpy integers), the same
   bug as F1s's second analyser crash (`F1s/DEVIATIONS.md` item 2), which was fixed there on 2026-10-17 after F1s2 had
   been frozen. The `print` follows the `json.dump` on the same line, so no count was printed or read. Fix: a
   `default=` converter (numpy integer → int, else bool), as in F1s; no change to any criterion or count. Committed
   before the rerun.
2. **Log lines read before the analyser ran.** `logs/run.log` prints one line per start (a0 energy, a0 minimum chord,
   nfev, ladder-end chords). During the run I checked only the record count (12/50 at about 20:20). After the watcher
   reported completion and before running the analyser, I printed the last three and first five lines of the log (seven
   starts; the first line is "evaluator check passed"), which show a0 chords 0.465–0.489 and ladder-end chords 0.49–0.53. So the direction of the a0 result (not the
   600-cell) was known for 7 of 50 starts before the registered evaluator ran; the counts were not.
3. **PREREG wording error (frozen, uncorrected there).** PREREG.md line 9 says F1s's first a0 states match E_600(0.25) "to
   ~1e-14 relative"; the log value 4444.919131730 is 1.5e-12 relative above E_600 (F1s records: 0.8–1.8e-12). Noted in
   `F1s/DEVIATIONS.md` item 3 before the F1s2 run finished; recorded here for the record of this experiment.
4. **PREREG premise corrected.** PREREG.md says "C reached the 600-cell in 50/50 starts at a = 0.5" and reasons from "once
   the a0 state is the 600-cell". C's gate C1 is an energy-only criterion (within 1e-8 relative of E_600); C recorded no
   coordinates or chords for its gauss0.5 starts at N = 120. The premise should have read "C reached the 600-cell's energy
   in 50/50 starts". F1s2's own states (different seeds) pass C1 and are not the 600-cell; the results reviewer's re-run of
   C's own 50 starts with coordinates kept (`review/`) finds 0/50 at the 600-cell (RESULTS.md). The gates and counts are
   unaffected; the registered reading of a failure ("the degeneracy explanation is incomplete") applies and is completed
   post hoc in RESULTS.md (the first version of RESULTS.md said "replaced"; corrected after the results review). Found on 2026-10-17 after the evaluation, by checking `C/analyse.py` when the a0 count came out 0/50.
