"""F1s2 analysis (PREREG.md): a0 = 0.5 basin count (F1a criterion at a = 0.5) and ladder-end hits at a = 1, 2, 4."""
import glob, json, os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "C")); sys.path.insert(0, os.path.join(HERE, "..", "F1"))
import run_C as R
TOL_E, TOL_CHORD, CHORD600 = 1e-8, 1e-6, 2 * np.sin(np.pi / 10)
C6 = R.cell600(); E600 = {a: R.energy(C6, "g", a) for a in (0.5, 1.0, 2.0, 4.0)}
hit = lambda E, ch, a: abs(E - E600[a]) / E600[a] <= TOL_E and abs(ch - CHORD600) <= TOL_CHORD
recs = [json.load(open(p)) for p in sorted(glob.glob(os.path.join(HERE, "records", "N120_s*.json")))]
out = {"n": len(recs), "a0_hits": sum(hit(r["a0"]["E"], r["a0"]["min_chord"], 0.5) for r in recs)}
for a in ("1.0", "2.0", "4.0"):
    out[f"end_hits_a{a}"] = sum(hit(r["ladders"][a][-1]["E"], r["ladders"][a][-1]["min_chord"], float(a)) for r in recs)
out["gate_pass"] = all(out[f"end_hits_a{a}"] >= 45 for a in ("1.0", "2.0", "4.0")) if len(recs) == 50 else None
conv = lambda o: int(o) if isinstance(o, np.integer) else bool(o)
json.dump(out, open(os.path.join(HERE, "summary.json"), "w"), indent=1, default=conv); print(json.dumps(out, default=conv))
