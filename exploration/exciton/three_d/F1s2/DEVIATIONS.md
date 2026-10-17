# F1s2 deviations from PREREG.md (f28e6fd)

1. **Analyser crash fixed before any count was read (2026-10-17 23:55).** The frozen `analyse_F1s2.py` raised
   `TypeError: Object of type int64 is not JSON serializable` in `json.dump` (the hit counts are numpy integers), the same
   bug as F1s's second analyser crash (`F1s/DEVIATIONS.md` item 2), which was fixed there on 2026-10-17 after F1s2 had
   been frozen. The `print` follows the `json.dump` on the same line, so no count was printed or read. Fix: a
   `default=` converter (numpy integer → int, else bool), as in F1s; no change to any criterion or count. Committed
   before the rerun.
2. **Log lines read before the analyser ran.** `logs/run.log` prints one line per start (a0 energy, a0 minimum chord,
   nfev, ladder-end chords). During the run I checked only the record count (12/50 at about 20:20). After the watcher
   reported completion and before running the analyser, I printed the last three and first five lines of the log (eight
   starts), which show a0 chords 0.465–0.489 and ladder-end chords 0.49–0.53. So the direction of the a0 result (not the
   600-cell) was known for 8 of 50 starts before the registered evaluator ran; the counts were not.
